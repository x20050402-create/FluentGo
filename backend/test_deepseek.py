"""
DeepSeek API 最小连通性测试。

用途：验证 API Key 是否有效。
运行：python backend/test_deepseek.py

前提：backend/.env 中已填写真实的 DEEPSEEK_API_KEY。
      如果 .env 不存在，复制 backend/.env.example 为 backend/.env 并填入 Key。
"""

import os
from pathlib import Path
from openai import OpenAI

# 加载 .env
env_path = Path(__file__).parent / ".env"
if not env_path.exists():
    print("[FAIL] 未找到 backend/.env")
    print("   请复制 backend/.env.example 为 backend/.env")
    print("   然后填入你的 DeepSeek API Key")
    print("   cp backend/.env.example backend/.env")
    exit(1)

# 读取 .env（简单解析，不依赖 python-dotenv）
env_vars = {}
with open(env_path, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, _, value = line.partition("=")
            env_vars[key.strip()] = value.strip()

api_key = env_vars.get("DEEPSEEK_API_KEY", "")
base_url = env_vars.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
model = env_vars.get("DEEPSEEK_MODEL", "deepseek-chat")

if not api_key or api_key in {"your_api_key_here", "sk-your-key-here"}:
    print("[FAIL] 未填写真实的 API Key")
    print("   请打开 backend/.env")
    print("   将 DEEPSEEK_API_KEY=your_api_key_here 中的 your_api_key_here")
    print("   替换为你的真实 DeepSeek API Key")
    exit(1)

print(f"测试 DeepSeek API 连接...")
print(f"  Base URL: {base_url}")
print(f"  Model: {model}")
print(f"  API Key: {api_key[:8]}...{api_key[-4:]}")
print()

client = OpenAI(api_key=api_key, base_url=base_url)

try:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are an English speaking coach. Reply in English only."},
            {"role": "user", "content": "Hello! Can you help me practice English?"},
        ],
        max_tokens=100,
    )
    reply = response.choices[0].message.content
    print("[OK] DeepSeek API 连接成功！")
    print(f"   AI 回复: {reply}")
    print()
    print("FG-001 环境检查可以标记为完成。")
except Exception as e:
    print(f"[FAIL] DeepSeek API 调用失败")
    print(f"   错误信息: {e}")
    print()
    print("请检查：")
    print("  1. backend/.env 中的 DEEPSEEK_API_KEY 是否正确")
    print("  2. 网络是否可以访问 api.deepseek.com")
    print("  3. API Key 是否还有余额")
    exit(1)
