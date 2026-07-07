# PROJECT_STATUS.md

## 项目信息

- 项目名称：FluentGo
- 项目目标：浏览器里的 AI 英语口语陪练
- 当前版本：v0.7.0（多轮连续对话：说→听→回→读→再听→记忆）
- 最近一次更新：2026-07-07

---

当前阶段：核心对话闭环已完成

已完成：
- FG-001 环境检查
- FG-002 前端页面骨架
- FG-003 前端录音
- FG-004 后端转写
- FG-005 语音转文字闭环
- FG-006 AI 聊天接口
- FG-007 前端接入 AI 回复
- FG-008 AI 回复自动朗读
- FG-009 AI 回复重复播放
- FG-010 多轮对话历史

当前可用能力：
用户可以通过浏览器进行连续英文口语对话，AI 能回复、朗读，并保留上下文。

下一步：
进入 FG-011。

---

## 已完成功能

- [x] 需求文档（REQUIREMENTS.md）
- [x] 项目文档初始化
- [x] 技术决策 7 项
- [x] 任务拆分 17 项
- [x] FG-001：环境检查与确认 — 全部通过
- [x] FG-002：前端页面骨架 — 静态页面已创建
- [x] FG-003：浏览器录音功能 — MediaRecorder 录音 + Blob 暂存
- [x] FG-004：后端 Whisper STT 接口 — POST /api/transcribe 端点已创建
- [x] FG-005：前端录音 + 上传 + 显示 — 录音后自动上传并显示转录文字
- [x] FG-006：后端聊天接口 — POST /api/chat 端点已创建，代理 DeepSeek API
- [x] FG-007：前端接入聊天 — 转录文字自动发送到 AI，显示 AI 回复气泡
- [x] FG-008：浏览器朗读 AI 回复 — Speech Synthesis API 自动朗读 AI 回复
- [x] FG-009：「再听一遍」按钮 — 每条 AI 回复可点击 🔊 重新朗读
- [x] FG-010：对话历史管理 — 前端维护对话上下文，AI 记住之前聊过什么

---

## 正在进行的任务

无。

---

## 环境状态

| 检查项 | 版本 | 状态 |
|--------|------|------|
| Python | 3.14.5 | ✅ |
| Whisper | 20250625 | ✅ |
| FastAPI | 0.137.2 | ✅ |
| Uvicorn | — | ✅ |
| openai SDK | 2.44.0 | ✅ |
| DeepSeek API | deepseek-v4-flash | ✅ 测试通过 |

---

## 已创建的基础文件

| 文件 | 作用 |
|------|------|
| `.gitignore` | 排除 .env、__pycache__、临时音频 |
| `backend/.env.example` | 环境变量模板 |
| `backend/.env` | 真实环境变量（用户已填写，不提交） |
| `backend/test_deepseek.py` | API 连通性测试 |
| `backend/main.py` | FastAPI 应用（/api/transcribe + /api/chat） |
| `frontend/index.html` | 前端页面（录音+上传+显示+AI回复+朗读+再听） |

---

## 下一步

FG-011：对话体验优化（自动滚动底部、防止重复请求、状态管理完善）

---

*最后更新：2026-07-07*
