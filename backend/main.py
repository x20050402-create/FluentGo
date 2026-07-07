"""
FluentGo 后端 API 服务。

提供语音转文字（STT）和 AI 对话接口。

启动方式：
    cd backend
    python -m uvicorn main:app --reload --port 8000
"""

import os
import tempfile
from pathlib import Path
from typing import List, Literal

import whisper
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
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
            max_tokens=200,
            temperature=0.8,  # 略微随机，让对话更自然
        )
        reply = response.choices[0].message.content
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

        # ---- 调试：保存原始上传音频 ----
        debug_path = Path(__file__).parent / "debug_upload.webm"
        with open(debug_path, "wb") as f:
            f.write(audio_bytes)
        print(f"[调试] 上传文件名: {file.filename}")
        print(f"[调试] Content-Type: {file.content_type}")
        print(f"[调试] 文件大小: {len(audio_bytes)} bytes ({len(audio_bytes)/1024:.1f} KB)")
        print(f"[调试] 已保存到: {debug_path}")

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
