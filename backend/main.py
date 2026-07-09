"""
FluentGo 后端 API 服务。

提供语音转文字（STT）和 AI 对话接口。

启动方式：
    cd backend
    python -m uvicorn main:app --reload --port 8000
"""

import json
import os
import re
import tempfile
from pathlib import Path
from typing import List, Literal

import whisper
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator, ValidationError
from openai import APIConnectionError, APIStatusError, APITimeoutError, OpenAI

# =============================================
# FastAPI 应用初始化
# =============================================

app = FastAPI(title="FluentGo API", version="0.1.0")

# CORS：本地开发阶段，临时开放所有来源
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =============================================
# 环境变量加载（手写解析，不引入 python-dotenv）
# =============================================

def _load_env() -> dict:
    """从 backend/.env 读取环境变量，返回字典。"""
    env_path = Path(__file__).parent / ".env"
    env_vars = {}
    if not env_path.exists():
        print("[警告] 未找到 backend/.env，AI 聊天功能将不可用")
        return env_vars

    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, _, value = line.partition("=")
                env_vars[key.strip()] = value.strip()
    return env_vars

_env = _load_env()

DEEPSEEK_API_KEY = _env.get("DEEPSEEK_API_KEY", "")
DEEPSEEK_BASE_URL = _env.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
DEEPSEEK_MODEL = _env.get("DEEPSEEK_MODEL", "deepseek-chat")

# =============================================
# DeepSeek AI Client（全局复用）
# =============================================

chat_client = None  # 如果 API Key 未配置，保持 None

if DEEPSEEK_API_KEY and DEEPSEEK_API_KEY not in {"your_api_key_here", "sk-your-key-here"}:
    chat_client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL, timeout=30.0)
    print(f"[启动] DeepSeek chat client 已创建 (model: {DEEPSEEK_MODEL})")
else:
    print("[警告] DEEPSEEK_API_KEY 未配置，/api/chat 将不可用")
    print("  请复制 backend/.env.example 为 backend/.env 并填入真实 Key")

# =============================================
# Whisper 模型（启动时加载一次）
# =============================================

whisper_model = None  # 全局变量，在 startup 事件中赋值


@app.on_event("startup")
def load_whisper_model():
    """应用启动时加载 Whisper base 模型。只执行一次。"""
    global whisper_model
    print("[启动] 正在加载 Whisper base 模型…")
    whisper_model = whisper.load_model("base")
    print("[启动] Whisper base 模型加载完成")


# =============================================
# API 路由
# =============================================


# =============================================
# Pydantic 模型
# =============================================


class ChatMessage(BaseModel):
    """对话历史中的单条消息。"""
    role: Literal["user", "assistant"]   # 只允许用户和 AI 两种角色
    content: str = Field(min_length=1)   # 消息内容不能为空

    @field_validator("content")
    @classmethod
    def content_must_not_be_blank(cls, value):
        """拒绝只有空格的历史消息。"""
        if not value.strip():
            raise ValueError("history content 不能为空")
        return value.strip()


class ChatRequest(BaseModel):
    """聊天请求体"""
    message: str = Field(min_length=1)    # 当前用户消息不能为空
    history: List[ChatMessage] = Field(default_factory=list)  # 对话历史

    @field_validator("message")
    @classmethod
    def message_must_not_be_blank(cls, value):
        """拒绝只有空格的用户消息。"""
        if not value.strip():
            raise ValueError("message 不能为空")
        return value.strip()


class ChatResponse(BaseModel):
    """聊天响应体"""
    reply: str                            # AI 回复内容


# =============================================
# FG-013：错误分析相关模型
# =============================================


class AnalyzeRequest(BaseModel):
    """错误分析请求体"""
    messages: list[str] = Field(max_length=50)  # 最多 50 条用户发言

    @field_validator("messages")
    @classmethod
    def clean_messages(cls, value):
        """去除首尾空白，过滤空字符串，校验单条长度。"""
        cleaned = [msg.strip() for msg in value]
        cleaned = [msg for msg in cleaned if msg]
        for i, msg in enumerate(cleaned):
            if len(msg) > 2000:
                raise ValueError(
                    f"第 {i+1} 条消息超过 2000 字符限制（当前 {len(msg)} 字符）"
                )
        return cleaned


class ErrorItem(BaseModel):
    """单条错误分析结果"""
    original: str = Field(min_length=1)       # 用户原句（必须来自请求 messages）
    issue: str = Field(min_length=1)           # 问题说明（中文）
    correction: str = Field(min_length=1)      # 正确说法


class AnalyzeResponse(BaseModel):
    """错误分析响应体"""
    analysis: list[ErrorItem]                  # 错误列表（无错误时为空）
    summary: str = Field(min_length=1)         # 整体评价（中文）


# =============================================
# FG-013：JSON 提取辅助函数
# =============================================


def _extract_json(text: str) -> dict | None:
    """
    尝试从 AI 回复中提取 JSON 对象。

    依次尝试：
    1. 直接解析
    2. 从 markdown 代码块中提取（```json ... ```）
    3. 从文本中匹配首个 { ... } 结构
    4. 修复常见缺陷（trailing comma）后重试所有步骤

    返回 None 表示无法提取。
    """
    text = text.strip()

    def _try_parse(json_str: str, label: str) -> dict | None:
        """尝试解析 JSON，失败时记录详细错误。"""
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e:
            print(f"[JSON提取] {label} 失败: {e}")
            # 打印出错位置附近的内容，方便定位
            pos = e.pos
            snippet = json_str[max(0, pos-40):pos+40]
            print(f"[JSON提取] 出错位置附近: ...{snippet}...")
            return None

    def _repair_trailing_commas(json_str: str) -> str:
        """
        修复常见的 AI 生成 JSON 缺陷：多余的尾随逗号。

        例如 {"a":1,} → {"a":1}
             [{"a":1},] → [{"a":1}]
        """
        # 去除 }, 后面紧跟 ] 或 } 的情况
        repaired = re.sub(r',\s*}', '}', json_str)
        repaired = re.sub(r',\s*]', ']', repaired)
        return repaired

    # 1. 直接解析
    result = _try_parse(text, "直接解析")
    if result is not None:
        return result

    # 2. 尝试 markdown 代码块
    markdown_match = re.search(r'```(?:json)?\s*([\s\S]*?)```', text)
    if markdown_match:
        result = _try_parse(markdown_match.group(1).strip(), "markdown代码块")
        if result is not None:
            return result

    # 3. 尝试匹配首个 { ... } JSON 对象
    object_match = re.search(r'\{[\s\S]*\}', text)
    if object_match:
        result = _try_parse(object_match.group(0), "正则提取{...}")
        if result is not None:
            return result

    # 4. 修复 trailing comma 后重试所有步骤
    print("[JSON提取] 前3步均失败，尝试修复 trailing comma 后重试...")

    # 4a. 修复后直接解析
    repaired_text = _repair_trailing_commas(text)
    if repaired_text != text:
        result = _try_parse(repaired_text, "修复trailing comma+直接解析")
        if result is not None:
            return result

    # 4b. 修复 markdown 代码块
    if markdown_match:
        repaired_block = _repair_trailing_commas(markdown_match.group(1).strip())
        result = _try_parse(repaired_block, "修复trailing comma+markdown代码块")
        if result is not None:
            return result

    # 4c. 修复正则提取的 {...} 块
    object_match = re.search(r'\{[\s\S]*\}', text)
    if object_match:
        repaired_block = _repair_trailing_commas(object_match.group(0))
        result = _try_parse(repaired_block, "修复trailing comma+正则提取")
        if result is not None:
            return result

    return None


def _normalize_text(text: str) -> str:
    """
    标准化文本用于比对 AI 返回的 original 是否来自用户原句。

    处理规则：
    - lowercase
    - 去标点
    - 去多余空格
    """
    text = text.lower()
    text = re.sub(r"[^\w\s]|_", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# =============================================
# API 路由
# =============================================


@app.get("/")
def root():
    """根路由：返回前端页面。"""
    frontend_index = Path(__file__).parent.parent / "frontend" / "index.html"
    return FileResponse(frontend_index)


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    AI 英语陪练聊天接口。

    接收用户消息和对话历史，调用 DeepSeek API 返回 AI 英语回复。

    参数：
        message: 当前用户消息（英文）
        history: 可选，对话历史列表

    返回：
        {"reply": "AI's English response"}

    错误：
        503: AI 服务未配置（API Key 缺失）
        500: DeepSeek API 调用失败
    """
    # ---- 1. 检查 AI 服务可用性 ----
    if chat_client is None:
        raise HTTPException(
            status_code=503,
            detail="AI 聊天服务未配置。请在 backend/.env 中设置 DEEPSEEK_API_KEY。"
        )

    # ---- 2. 构建 messages ----
    system_prompt = (
        "You are an encouraging English speaking coach. "
        "Your role is to help the user practice spoken English through natural conversation. "
        "Rules:\n"
        "- Always reply in English only.\n"
        "- Keep your responses concise (2-4 sentences).\n"
        "- Ask follow-up questions to keep the conversation going.\n"
        "- Gently correct any grammar or pronunciation mistakes the user makes.\n"
        "- Use natural, everyday English (not textbook language).\n"
        "- Match the user's English level — don't use overly complex vocabulary."
    )

    messages = [{"role": "system", "content": system_prompt}]

    # 添加对话历史（如果有）
    for entry in request.history:
        messages.append(entry.model_dump())

    # 添加当前用户消息
    messages.append({"role": "user", "content": request.message})

    print(f"[聊天] 收到消息: {request.message[:80]}...")
    if request.history:
        print(f"[聊天] 对话历史: {len(request.history)} 条")

    # ---- 3. 调用 DeepSeek API ----
    try:
        response = chat_client.chat.completions.create(
            model=DEEPSEEK_MODEL,
            messages=messages,
            max_tokens=500,
            temperature=0.8,  # 略微随机，让对话更自然
        )
        choice = response.choices[0]
        reply = choice.message.content
        finish_reason = getattr(choice, "finish_reason", None)
        usage = getattr(response, "usage", None)

        print(
            f"[聊天调试] finish_reason={finish_reason} "
            f"reply_length={len(reply)} usage={usage}",
            flush=True,
        )
        print(f"[聊天] AI 回复: {reply[:80]}...")

        return ChatResponse(reply=reply)

    except (APIConnectionError, APITimeoutError) as e:
        print(f"[聊天] 无法连接 DeepSeek API: {e}")
        raise HTTPException(
            status_code=503,
            detail="无法连接 DeepSeek API。请检查网络连接，或确认当前运行环境允许访问外网。"
        )

    except APIStatusError as e:
        print(f"[聊天] DeepSeek API 返回错误: HTTP {e.status_code}")
        raise HTTPException(
            status_code=502,
            detail=f"DeepSeek API 返回错误（HTTP {e.status_code}）。请稍后重试。"
        )

    except Exception as e:
        print(f"[聊天] DeepSeek API 调用失败: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"AI 服务暂时不可用: {str(e)}"
        )


@app.post("/api/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest):
    """
    错误分析接口（FG-013）。

    接收用户的所有发言，调用 DeepSeek API 逐条分析语法和用词错误。

    参数：
        messages: 用户发言列表（最多 50 条，每条最多 2000 字符）

    返回：
        {"analysis": [{"original":"...","issue":"...","correction":"..."}], "summary":"..."}

    错误：
        422: messages 超过 50 条 / 单条超过 2000 字符
        502: AI 返回格式异常
        503: AI 服务未配置 / 无法连接
        500: 其他异常
    """
    # ---- 1. 空消息检查（过滤后为空时直接返回） ----
    if not request.messages:
        return AnalyzeResponse(
            analysis=[],
            summary="本次会话没有记录到用户发言，无需分析。"
        )

    # ---- 2. 检查 AI 服务可用性 ----
    if chat_client is None:
        raise HTTPException(
            status_code=503,
            detail="AI 分析服务未配置。请在 backend/.env 中设置 DEEPSEEK_API_KEY。"
        )

    # ---- 3. 构建 Prompt ----
    messages_text = "\n".join(
        f"{i+1}. {msg}" for i, msg in enumerate(request.messages)
    )

    system_prompt = (
        "You are an English language tutor. A Chinese-speaking student has just finished "
        "an English conversation practice session. Below are all the sentences they spoke (in order).\n\n"
        "Your task:\n"
        "1. Analyze each sentence for grammar mistakes and word choice issues.\n"
        "2. Only flag sentences that actually have problems — skip sentences that are correct.\n"
        "3. For each problem, explain the issue in Chinese (the student speaks Chinese).\n"
        "4. Provide the corrected English version.\n\n"
        "Return ONLY a valid JSON object (no other text) with this structure:\n"
        '{"analysis": [{"original": "...", "issue": "...", "correction": "..."}], "summary": "..."}\n\n'
        "Rules:\n"
        "- If a sentence is already correct, do NOT include it in the analysis array.\n"
        "- If all sentences are correct, return an empty analysis array and a positive summary.\n"
        "- 'issue' must be in Chinese. 'summary' must be in Chinese.\n"
        "- The 'original' field must be an EXACT copy of one of the student's sentences — do NOT modify or rephrase it.\n"
        "- Keep each issue and summary concise so the JSON stays complete.\n"
        "- Only return the JSON object, no markdown code blocks, no extra text."
    )

    user_prompt = f"Here are the student's sentences:\n\n{messages_text}"

    print(f"[分析] 收到 {len(request.messages)} 条用户发言")

    # ---- 4. 调用 DeepSeek API ----
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    try:
        # 尝试使用 json_object 格式约束
        try:
            response = chat_client.chat.completions.create(
                model=DEEPSEEK_MODEL,
                messages=messages,
                response_format={"type": "json_object"},
                max_tokens=4000,
                temperature=0.1,
            )
        except APIStatusError as e:
            # 如果模型不支持 response_format 参数，回退到无格式模式
            if e.status_code == 400 and "response_format" in str(e).lower():
                print("[分析] response_format 不被当前模型支持，回退到无格式模式")
                response = chat_client.chat.completions.create(
                    model=DEEPSEEK_MODEL,
                    messages=messages,
                    max_tokens=4000,
                    temperature=0.1,
                )
            else:
                raise

        reply = response.choices[0].message.content
        print(f"[分析] AI 原始回复前 200 字符: {reply[:200]}...")

    except (APIConnectionError, APITimeoutError) as e:
        print(f"[分析] 无法连接 DeepSeek API: {e}")
        raise HTTPException(
            status_code=503,
            detail="无法连接 AI 分析服务。请检查网络连接。"
        )
    except APIStatusError as e:
        print(f"[分析] DeepSeek API 返回错误: HTTP {e.status_code}")
        raise HTTPException(
            status_code=502,
            detail=f"AI 分析服务返回错误（HTTP {e.status_code}）。请稍后重试。"
        )
    except Exception as e:
        print(f"[分析] AI 分析调用失败: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"AI 分析服务暂时不可用: {str(e)}"
        )

    # ---- 5. 解析 JSON ----
    data = _extract_json(reply)
    if data is None:
        print(f"[分析] AI 返回无法解析的 JSON（前 1000 字符）: {reply[:1000]}")
        raise HTTPException(
            status_code=502,
            detail="AI 分析结果格式异常，请稍后重试"
        )

    # ---- 6. 校验数据结构 ----
    try:
        result = AnalyzeResponse(**data)
    except ValidationError as e:
        print(f"[分析] AI 返回结构与 AnalyzeResponse 不匹配: {e}")
        print(f"[分析] 已解析的 data: {json.dumps(data, ensure_ascii=False)[:500]}")
        raise HTTPException(
            status_code=502,
            detail="AI 分析结果格式异常，请稍后重试"
        )

    # ---- 7. 校验 original 来自本次请求的真实消息 ----
    # 使用标准化文本比对，允许模型提取用户长句中的连续子句，
    # 但仍然拒绝模型编造请求中不存在的原句。
    request_originals = [_normalize_text(message) for message in request.messages]
    for item in result.analysis:
        normalized_original = _normalize_text(item.original)
        original_exists = any(
            normalized_original and normalized_original in request_original
            for request_original in request_originals
        )

        if not original_exists:
            print(f"[分析] 模型生成了未在请求中的原句: '{item.original}'")
            print(f"[分析] 标准化后: '{normalized_original}'")
            print(f"[分析] 请求中的消息: {request.messages}")
            raise HTTPException(
                status_code=502,
                detail="AI 分析结果格式异常，请稍后重试"
            )

    print(f"[分析] 完成: 共分析 {len(request.messages)} 条发言，发现 {len(result.analysis)} 处需改进")

    return result


@app.post("/api/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    """
    语音转文字接口。

    接收音频文件（webm/wav/mp3 等），使用 Whisper 转录为英文文字。

    参数：
        file: 上传的音频文件（multipart/form-data）

    返回：
        {"text": "transcribed text here"}

    错误：
        400: 未上传文件
        500: Whisper 转录失败
    """
    # ---- 1. 验证文件存在 ----
    if not file:
        raise HTTPException(status_code=400, detail="未上传音频文件。请使用 'file' 字段上传音频。")

    # ---- 2. 保存为临时文件 ----
    # 保留原始后缀，帮助 Whisper/ffmpeg 识别格式
    suffix = Path(file.filename).suffix if file.filename else ".webm"
    tmp_path = None

    try:
        # 读取上传内容
        audio_bytes = await file.read()

        if not audio_bytes or len(audio_bytes) == 0:
            raise HTTPException(status_code=400, detail="上传的文件为空，请重新录音后上传。")

        # ---- 调试日志：不要写入 backend/，避免 uvicorn --reload 因文件变化重启 ----
        print(f"[调试] 上传文件名: {file.filename}")
        print(f"[调试] Content-Type: {file.content_type}")
        print(f"[调试] 文件大小: {len(audio_bytes)} bytes ({len(audio_bytes)/1024:.1f} KB)")

        # 写入临时文件
        tmp_fd, tmp_path = tempfile.mkstemp(suffix=suffix)
        with open(tmp_fd, "wb") as f:
            f.write(audio_bytes)

        print(f"[转录] 收到音频: {file.filename}, 大小: {len(audio_bytes)} bytes")

        # ---- 3. Whisper 转录 ----
        # language="en" 指定英文，提高准确率
        result = whisper_model.transcribe(
            tmp_path,
            language="en",
            fp16=False,  # CPU 上使用 fp32，避免精度问题
        )

        text = result["text"].strip()
        print(f"[转录] 结果: {text}")

        # ---- 4. 返回结果 ----
        return {"text": text}

    except HTTPException:
        # FastAPI 的 HTTPException 直接向上抛，不在这里处理
        raise

    except Exception as e:
        print(f"[转录] 失败: {e}")
        raise HTTPException(
            status_code=500, detail=f"语音转录失败: {str(e)}"
        )

    finally:
        # ---- 5. 清理临时文件 ----
        # 无论成功或失败，都删除临时文件
        if tmp_path and os.path.exists(tmp_path):
            os.unlink(tmp_path)
            print(f"[转录] 临时文件已清理: {tmp_path}")
