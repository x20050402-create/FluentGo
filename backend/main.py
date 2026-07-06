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

import whisper
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# =============================================
# FastAPI 应用初始化
# =============================================

app = FastAPI(title="FluentGo API", version="0.1.0")

# CORS：允许前端 localhost:3000 访问后端
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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


@app.get("/")
def root():
    """根路由：健康检查。"""
    return {"status": "ok", "service": "FluentGo API"}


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
