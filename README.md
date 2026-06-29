# FluentGo

> AI 英语口语陪练 —— 打开浏览器，对着麦克风说英语，AI 用英语回你。

---

## 这是什么

FluentGo 是一个浏览器里的英语口语练习工具。
目标用户：正在学英语、不敢开口、需要一个人陪练口语的人。
第一个用户：我自己（大二学生，正在学英语，目标是海外工作）。

## 怎么用

1. 打开浏览器页面
2. 点麦克风按钮，开始说英语
3. AI 用英语回复你（文字 + 朗读）
4. 聊完了点「结束会话」，AI 列出你的语法错误

## 技术栈

| 层 | 技术 | 理由 |
|------|------|------|
| 前端 | 原生 HTML + CSS + JavaScript | 最简单，零依赖 |
| 语音识别 | Whisper（后端） | 已安装，准确率高，不绑浏览器 |
| 语音合成 | 浏览器 Speech Synthesis | 免费，自动选英文语音 |
| AI 对话 | DeepSeek API（通过后端代理） | 兼容 OpenAI SDK，成本低 |
| 后端 | Python FastAPI | Whisper STT + DeepSeek 代理 + 错误分析 |

## 项目结构

```
fluentgo/
├── REQUIREMENTS.md       ← 需求文档（先读这个）
├── README.md             ← 本文件
├── CLAUDE.md             ← 开发规则
├── docs/
│   ├── PROJECT_STATUS.md ← 项目状态
│   ├── ROADMAP.md        ← 任务拆分
│   ├── TASK_LOG.md       ← 任务日志
│   ├── DECISIONS.md      ← 技术决策
│   └── BUGS.md           ← Bug 记录
├── backend/              ← Python 后端
└── frontend/             ← 前端页面
```

## 快速开始

> 项目还在开发中。当前阶段：**文档初始化**。

---

*相关笔记：[🎯 Projects/FluentGo/README](obsidian://open/?vault=Life-OS&file=%F0%9F%8E%AF%20Projects%2FFluentGo%2FREADME)*
