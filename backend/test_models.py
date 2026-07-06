"""
DeepSeek 模型列表检查脚本。

用途：确认 API Key 可以访问 DeepSeek 的模型列表接口。
运行：python backend/test_models.py

说明：这是 FG-001 的辅助检查脚本，不参与正式后端服务。
"""

import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def load_env(env_path: Path) -> dict[str, str]:
    """读取 backend/.env 中的简单 KEY=VALUE 配置。"""
    env_vars = {}
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, _, value = line.partition("=")
                env_vars[key.strip()] = value.strip()
    return env_vars


env_path = Path(__file__).parent / ".env"
if not env_path.exists():
    print("[FAIL] 未找到 backend/.env")
    print("   请复制 backend/.env.example 为 backend/.env，并填入 DeepSeek API Key")
    raise SystemExit(1)

env_vars = load_env(env_path)
api_key = env_vars.get("DEEPSEEK_API_KEY", "")
base_url = env_vars.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/")

if not api_key or api_key in {"your_api_key_here", "sk-your-key-here"}:
    print("[FAIL] 未填写真实的 API Key")
    print("   请打开 backend/.env，填入真实 DeepSeek API Key")
    raise SystemExit(1)

request = Request(
    f"{base_url}/models",
    headers={"Authorization": f"Bearer {api_key}"},
    method="GET",
)

try:
    with urlopen(request, timeout=20) as response:
        body = response.read().decode("utf-8")
        data = json.loads(body)
except HTTPError as e:
    print(f"[FAIL] DeepSeek models 接口返回错误：HTTP {e.code}")
    print(e.read().decode("utf-8", errors="replace"))
    raise SystemExit(1)
except URLError as e:
    print("[FAIL] 无法连接 DeepSeek models 接口")
    print(f"   错误信息: {e}")
    raise SystemExit(1)

print("[OK] DeepSeek models 接口连接成功")
print(json.dumps(data, ensure_ascii=False, indent=2))
