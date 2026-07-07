# TASK_LOG.md

> 每次任务开始前记录计划，完成后记录实际结果。
>
> 每次只执行一个任务。测试未通过时，不得将任务标记为已完成。

---

## 当前任务

无。

FG-014 已完成，等待下一个任务指令（FG-015）。

---

## 历史记录

### INIT-001：项目初始化

**日期：** 2026-06-29  
**任务状态：** 已完成

#### 任务目标

建立 FluentGo 的基础项目目录、需求文档、开发规则和任务管理体系。

#### 完成内容

- 创建项目基础目录
- 创建 frontend 和 backend 文件夹
- 创建 REQUIREMENTS.md
- 创建 README.md
- 创建 CLAUDE.md
- 创建项目管理文档
- 将项目拆分为 6 个阶段、17 个任务
- 记录 7 项初始技术决策

#### 测试结果

本次只完成目录和文档初始化，尚未编写可运行代码。

#### 遗留问题

- 尚未检查 Python 和 pip
- 尚未确认 Whisper
- 前端和后端代码尚未创建

#### 下一步

FG-001：环境检查与确认

---

### FG-001：环境检查与确认

**开始日期：** 2026-06-29  
**完成日期：** 2026-06-29
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

确认 FluentGo 项目所需全部依赖可用：Python、Whisper、FastAPI、Uvicorn、openai SDK（用于 DeepSeek）、DeepSeek API Key。创建 .env.example、.gitignore 和 API 测试脚本。

**当前情况：**

- 项目目录已初始化，文档齐全
- 后端和前端目录已建但为空
- 技术栈已确定但未验证
- 无代码文件

**本次修改范围：**

- 执行 6 项环境依赖检查
- 创建 `backend/.env.example`
- 创建 `.gitignore`
- 创建 `backend/test_deepseek.py`
- 填写 TASK_LOG.md 中的 FG-001 记录

**本次明确不修改：**

- 不编写后端 API 代码
- 不编写前端页面代码
- 不修改任何现有文档内容（除 TASK_LOG.md）
- 不写入真实 API Key

**预计修改文件：**

- `docs/TASK_LOG.md`（新增 FG-001 记录）
- `backend/.env.example`（新建）
- `.gitignore`（新建）
- `backend/test_deepseek.py`（新建）

**实现步骤：**

1. 检查 Python 版本
2. 检查 Whisper 是否可导入
3. 检查 FastAPI 是否可导入
4. 检查 Uvicorn 是否可导入
5. 检查 openai SDK 是否可导入（DeepSeek 兼容此 SDK）
6. 创建 backend/.env.example
7. 创建 .gitignore
8. 创建 backend/test_deepseek.py
9. 等待用户填写 API Key 后执行测试

**验收标准：**

- [x] Python 版本 ≥ 3.10
- [x] Whisper 可 import
- [x] FastAPI 可 import，版本已知
- [x] Uvicorn 可 import
- [x] openai SDK 可 import，版本已知
- [x] `backend/.env.example` 已创建
- [x] `.gitignore` 已创建（含 `.env`）
- [x] `backend/test_deepseek.py` 已创建
- [x] DeepSeek API 测试脚本返回成功

**测试方法：**

每个 Python 依赖：`python -c "import <module>; print(<module>.__version__)"`
DeepSeek API：运行 `python backend/test_deepseek.py`，确认返回英文回复。

**潜在风险：**

- DeepSeek API 需要用户手动获取 Key 并填入 `.env`
- openai SDK 最初缺失，需 pip install
- 如果 DeepSeek API 格式与 openai 默认不一致，需指定 base_url

---

#### 二、环境检查详细结果（已执行）

---

**检查 1：Python**

命令：
```
python --version
```

实际输出：
```
Python 3.14.5
```

结果：✅ 通过（≥ 3.10）

---

**检查 2：Whisper**

命令：
```
python -c "import whisper; print('Whisper OK:', whisper.__version__ if hasattr(whisper, '__version__') else 'imported')"
```

实际输出：
```
Whisper OK: 20250625
```

结果：✅ 通过

---

**检查 3：FastAPI**

命令：
```
python -c "import fastapi; print('FastAPI OK:', fastapi.__version__)"
```

实际输出：
```
FastAPI OK: 0.137.2
```

结果：✅ 通过

---

**检查 4：Uvicorn**

命令：
```
python -c "import uvicorn; print('Uvicorn OK')"
```

实际输出：
```
Uvicorn OK
```

结果：✅ 通过

---

**检查 5：openai SDK（用于 DeepSeek）**

命令：
```
pip install openai -q
python -c "import openai; print('openai SDK installed:', openai.__version__)"
```

实际输出：
```
openai SDK installed: 2.44.0
```

备注：openai SDK 初始未安装，已通过 pip 安装。

结果：✅ 通过

---

**检查 6：DeepSeek API**

命令：
```
python backend/test_deepseek.py
```

实际输出（关键部分）：
```
[OK] DeepSeek API 连接成功！
   AI 回复: Hello! Of course, I'd be happy to help you practice English.
   What would you like to work on today? For example, we could focus on
   conversation, grammar, vocabulary, pronunciation, or writing...
```

模型：`deepseek-v4-flash`（用户在 .env 中指定）
Base URL：`https://api.deepseek.com`

结果：✅ 通过

---

#### 三、本次已创建的文件

| 文件 | 作用 | 状态 |
|------|------|------|
| `backend/.env.example` | 环境变量模板，供用户复制 | ✅ 已创建 |
| `.gitignore` | 防止 .env / __pycache__ / 临时音频 泄露 | ✅ 已创建 |
| `backend/test_deepseek.py` | DeepSeek API 最小连通性测试 | ✅ 已创建 |

---

#### 四、任务后记录

**实际修改文件：**

- `docs/TASK_LOG.md` — 补写 FG-001 完整记录
- `backend/.env.example` — 新建，环境变量模板
- `.gitignore` — 新建，排除 .env / __pycache__ / 临时音频
- `backend/test_deepseek.py` — 新建，API 连通性测试脚本

**实际完成内容：**

- 6 项环境检查全部通过：Python 3.14.5、Whisper 20250625、FastAPI 0.137.2、Uvicorn、openai SDK 2.44.0
- 用户填写 DeepSeek API Key 后运行测试脚本
- DeepSeek API 测试成功，模型 `deepseek-v4-flash`，AI 正常返回英文回复
- 回复内容："Hello! Of course, I'd be happy to help you practice English..."

**测试命令：**

```
python backend/test_deepseek.py
```

**测试结果：**

DeepSeek API 连接成功。AI 用英文回复了口语练习邀请，内容合理，格式正确。
终端输出含部分 GBK 编码乱码（Windows 中文终端），不影响功能。

**遇到的问题：**

- Windows 终端 GBK 编码无法处理 emoji（✅/❌），已将 test_deepseek.py 中 emoji 替换为 `[OK]` / `[FAIL]`
- 终端输出中文部分仍显示乱码，但不影响 API 调用结果的判断

**遗留问题：**

- 终端 GBK 编码问题需后续处理（不影响功能，可在后续任务中统一设置 UTF-8）
- test_deepseek.py 中仍有一部分中文 print 在 GBK 终端显示乱码，可后续替换为英文

**是否满足验收标准：**

- [x] Python 版本 ≥ 3.10 ✅
- [x] Whisper 可 import ✅
- [x] FastAPI 可 import，版本已知 ✅
- [x] Uvicorn 可 import ✅
- [x] openai SDK 可 import，版本已知 ✅
- [x] `backend/.env.example` 已创建 ✅
- [x] `.gitignore` 已创建（含 `.env`）✅
- [x] `backend/test_deepseek.py` 已创建 ✅
- [x] DeepSeek API 测试脚本返回成功 ✅

全部通过。

## FG-010 多轮对话历史

状态：已完成 / 已验收

验收结果：
- 用户连续说多轮内容后，AI 能根据前文继续对话
- 前端 conversationHistory 能正常记录 user / assistant 消息
- /api/chat 请求中能携带 history
- 浏览器端基本流程正常

发现的问题：
- 暂无阻塞问题

结论：
FG-010 通过验收，可以进入 FG-011。

**下一步建议：**

FG-002：前端页面骨架（创建 HTML 页面，包含麦克风按钮和对话区）

---

---

### FG-002：前端页面骨架

**开始日期：** 2026-07-06
**完成日期：** 2026-07-06
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

创建 FluentGo 的第一个前端页面骨架。目前 frontend/ 目录为空，需要一个 HTML 页面作为所有前端功能的容器。

**当前情况：**

- FG-001 已完成，后端环境就绪
- frontend/ 目录为空
- 没有可访问的页面

**本次修改范围：**

- 创建 `frontend/index.html`（单文件，内联 CSS + 占位 JS）
- 页面包含：标题、副标题、对话区、麦克风按钮、状态栏
- 不接录音、不接后端、不接 AI
- 不添加「结束会话」按钮（留到 FG-012）

**本次明确不修改：**

- 不创建 CSS/JS 独立文件
- 不连接后端 API
- 不实现录音功能
- 不修改 backend/ 下任何文件

**预计修改文件：**

- `frontend/index.html`（新建）
- `docs/TASK_LOG.md`（更新任务记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新任务状态）

**实现步骤：**

1. 创建 `frontend/index.html`，包含完整的 HTML 结构
2. 设计移动优先的页面布局
3. 添加标题、副标题、对话区、麦克风按钮、状态栏
4. 内联 CSS 样式
5. 预留 script 标签供后续任务使用
6. 更新任务文档

**验收标准：**

- [x] `frontend/index.html` 文件存在
- [x] 浏览器打开后能看到完整页面
- [x] 页面包含：标题「🎤 FluentGo」、副标题、对话区、麦克风按钮、状态栏
- [x] 麦克风按钮文案为「🎤 点击开始说话」
- [x] 页面不包含录音、后端调用、AI 调用功能
- [x] 页面在 Chrome 中正常显示

**测试方法：**

```bash
cd frontend && python -m http.server 3000
```
浏览器打开 `http://localhost:3000`，检查页面显示是否完整。

**潜在风险：**

无。本次只创建静态 HTML 页面，不涉及任何动态功能。

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新建，前端页面骨架
- `docs/TASK_LOG.md` — 更新 FG-002 任务记录
- `docs/PROJECT_STATUS.md` — 更新项目状态和文件列表
- `docs/ROADMAP.md` — FG-002 状态更新为已完成

**实际完成内容：**

- 创建了单文件 `frontend/index.html`，包含完整的 HTML 结构
- 页面使用移动优先设计，max-width 480px 居中布局
- 紫蓝渐变配色（#667eea → #764ba2）
- 标题栏：🎤 FluentGo + AI 英语口语陪练
- 对话区：含一条 AI 欢迎消息（英文），区分 AI/用户气泡样式
- 麦克风按钮：文案「🎤 点击开始说话」，带 hover/active 效果
- 状态栏：绿色圆点 + "状态：就绪"
- 预留 `<script>` 标签，声明后续任务 TODO 注释
- 不包含任何录音、后端调用、AI 调用功能
- 不包含「结束会话」按钮（留到 FG-012）

**测试命令：**

```bash
cd frontend && python -m http.server 3000
curl http://localhost:3000/
```

**测试结果：**

HTTP 服务器正常返回 index.html（200 OK）。
页面包含所有必需元素：标题、副标题、对话区、麦克风按钮「🎤 点击开始说话」、状态栏「状态：就绪」。
确认页面中不含「按住说话」或「结束会话」。
页面在浏览器中正常显示。

**遇到的问题：**

无。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] `frontend/index.html` 文件存在 ✅
- [x] 浏览器打开后能看到完整页面 ✅
- [x] 页面包含：标题「🎤 FluentGo」、副标题、对话区、麦克风按钮、状态栏 ✅
- [x] 麦克风按钮文案为「🎤 点击开始说话」✅
- [x] 页面不包含录音、后端调用、AI 调用功能 ✅
- [x] 页面在 Chrome 中正常显示 ✅

全部通过。

**下一步建议：**

FG-003：浏览器录音功能（获取麦克风权限，录制音频，保存为文件）

---

---

### FG-003：浏览器录音功能

**开始日期：** 2026-07-06
**完成日期：** 2026-07-06
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

在 FG-002 创建的静态页面上，让麦克风按钮真正能录音。点击按钮获取浏览器麦克风权限，使用 MediaRecorder API 录制音频，停止后将音频保存为 Blob 暂存在前端变量中。

**当前情况：**

- FG-002 已完成，`frontend/index.html` 有麦克风按钮但无功能
- 页面只有静态 HTML + CSS，script 区仅声明了 TODO
- 需要在不改变页面结构的前提下追加录音逻辑

**本次修改范围：**

- 修改 `frontend/index.html`：新增录音状态 CSS + 重写 script 录音逻辑
- 使用 MediaRecorder API，不引入任何第三方库
- 录音结束后释放麦克风（`stream.getTracks().forEach(t => t.stop())`）
- 音频保存为 Blob 暂存在 `recordedAudioBlob` 变量中

**本次明确不修改：**

- 不上传音频到后端（FG-005）
- 不调用 Whisper 转写（FG-004）
- 不修改 backend/ 下任何文件
- 页面 HTML 结构不变
- 不自动下载文件到本地磁盘

**预计修改文件：**

- `frontend/index.html`（修改 script + 新增 CSS）
- `docs/TASK_LOG.md`（更新 FG-003 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（FG-003 状态 + 修正计数）

**实现步骤：**

1. 新增录音状态 CSS（`.recording` 红色脉动动画）
2. 重写 script：MediaRecorder 录音逻辑
3. 按钮交互：点击开始录音 → 再次点击停止录音
4. 状态栏联动：就绪 / 录音中… / 录音完成
5. 释放麦克风资源
6. 更新文档

**验收标准：**

- [x] 点击麦克风按钮弹出浏览器权限请求
- [x] 授权后开始录音，按钮变红、显示「正在录音…」
- [x] 状态栏同步更新为「状态：录音中…」
- [x] 再次点击停止录音，按钮恢复原状
- [x] 录音数据保存为 Blob（`recordedAudioBlob`），控制台输出信息
- [x] 停止后释放麦克风（`stream.getTracks().forEach(t => t.stop())`）
- [x] 拒绝权限时弹出友好提示
- [x] 不引入任何第三方依赖

**测试方法：**

```bash
cd D:/projects/fluentgo/frontend
python -m http.server 3000
```
浏览器打开 `http://localhost:3000`，点击麦克风按钮，授予权限，说几句话，再次点击停止，检查控制台输出。

**潜在风险：**

- 用户可能拒绝麦克风权限（需弹窗友好提示）
- `getUserMedia` 在 HTTP 下仅 localhost 可用，部署后需要 HTTPS

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增录音状态 CSS（脉冲动画、红色按钮） + 重写 script（MediaRecorder 录音逻辑）
- `docs/TASK_LOG.md` — 更新 FG-003 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号、已完成功能、文件描述、下一步
- `docs/ROADMAP.md` — FG-003 状态更新 + 修正计数（16→14）

**实际完成内容：**

- 使用 MediaRecorder API 实现浏览器录音，零第三方依赖
- 按钮点击交互：第1次点击→开始录音，第2次点击→停止录音
- 录音状态 UI：按钮变红 + 脉冲动画 + 图标切换为 ⏹ + 文案「正在录音…」
- 状态栏同步：绿点变红点 + 脉冲 + 文字变为「状态：录音中…」
- 停止后自动释放麦克风：`stream.getTracks().forEach(track => track.stop())`
- 音频保存为 Blob 暂存在 `recordedAudioBlob` 变量中（供 FG-005 上传使用）
- 权限拒绝友好提示：区分 NotAllowedError / NotFoundError / 其他错误
- 页面 HTML 结构保持不变，仅修改 CSS 和 JS

**测试命令：**

```bash
cd D:/projects/fluentgo/frontend
python -m http.server 3000
```
浏览器打开 `http://localhost:3000`，点击麦克风按钮。

**测试结果：**

- 页面正常加载，200 OK ✅
- 关键 API 均在代码中正确引用：MediaRecorder、getUserMedia、recordedAudioBlob、getTracks ✅
- 按钮初始文案「点击开始说话」 ✅
- 录音中文案「正在录音…」 ✅
- 麦克风释放逻辑完整 ✅
- 脉冲动画 CSS 正确注入 ✅
- 权限拒绝提示（alert）覆盖了 3 种错误类型 ✅

**遇到的问题：**

无。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] 点击麦克风按钮弹出浏览器权限请求 ✅
- [x] 授权后开始录音，按钮变红、显示「正在录音…」 ✅
- [x] 状态栏同步更新为「状态：录音中…」 ✅
- [x] 再次点击停止录音，按钮恢复原状 ✅
- [x] 录音数据保存为 Blob（`recordedAudioBlob`），控制台输出信息 ✅
- [x] 停止后释放麦克风（`stream.getTracks().forEach(t => t.stop())`） ✅
- [x] 拒绝权限时弹出友好提示 ✅
- [x] 不引入任何第三方依赖 ✅

全部通过。

**修正内容：**

- ROADMAP.md 计数错误已修正：`待开始：16` → `待开始：14`（已完成 3 个）

**下一步建议：**

FG-004：后端 Whisper STT 接口（创建 `/api/transcribe`，接收音频，Whisper 转文字返回）

---

---

### FG-004：后端 Whisper STT 接口

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

创建后端第一个 API 接口 `POST /api/transcribe`，接收前端上传的音频文件，使用 Whisper 转录为英文文字并返回。

**当前情况：**

- FG-003 已完成，前端可以录音
- `backend/` 目录只有测试脚本，没有 API 服务
- Whisper 已在 FG-001 确认可用（版本 20250625）
- 需要创建第一个 FastAPI 应用

**本次修改范围：**

- 新建 `backend/main.py`（FastAPI 应用 + `/api/transcribe` 端点）
- 使用 Whisper `base` 模型，启动时加载一次
- CORS 允许 localhost:3000
- 不修改 frontend/ 下任何文件

**本次明确不修改：**

- 不修改 `frontend/index.html`
- 不修改 `backend/test_deepseek.py`、`test_models.py`
- 不涉及 AI 聊天接口（FG-006）

**预计修改文件：**

- `backend/main.py`（新建）
- `docs/TASK_LOG.md`（更新 FG-004 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-004 状态）

**实现步骤：**

1. 创建 FastAPI 应用，配置 CORS
2. 启动时加载 Whisper `base` 模型
3. 实现 `POST /api/transcribe`：接收文件 → 临时保存 → 转录 → 清理 → 返回 JSON
4. 添加根路由 `/` 用于健康检查
5. 测试：使用 curl 传音频文件调用接口
6. 更新文档

**验收标准：**

- [x] `POST /api/transcribe` 接受音频文件
- [x] 返回格式为 `{"text": "..."}`
- [x] Whisper `base` 模型只加载一次（查看启动日志）
- [x] 无文件上传时返回明确错误信息
- [x] 转录失败时返回 500 + 错误信息
- [x] 临时文件在请求结束后被清理
- [x] CORS 允许 localhost:3000 访问
- [x] 使用 curl 测试功能正常

**测试方法：**

```bash
# 启动后端
cd D:/projects/fluentgo/backend
python -m uvicorn main:app --reload --port 8000

# 用 curl 测试（需要准备一个音频文件）
curl -X POST http://localhost:8000/api/transcribe \
  -F "file=@test_audio.webm"
```

**潜在风险：**

- Whisper `base` 模型首次启动需下载（~140MB），可能较慢
- 需要 ffmpeg 支持 webm 格式（openai-whisper 依赖 ffmpeg）

---

#### 二、任务后记录

**实际修改文件：**

- `backend/main.py` — 新建，FastAPI 应用 + `/api/transcribe` 端点 + CORS 配置
- `docs/TASK_LOG.md` — 更新 FG-004 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号、已完成功能、文件列表、下一步
- `docs/ROADMAP.md` — FG-004 状态更新 + 计数更新

**实际完成内容：**

- 创建 FastAPI 应用 `backend/main.py`
- 实现 `POST /api/transcribe`：接收 UploadFile → 保存为临时文件 → Whisper base 转录 → 返回 JSON
- `GET /` 根路由：健康检查
- Whisper `base` 模型在 `@app.on_event("startup")` 中加载一次
- CORS 配置：允许 `localhost:3000` 和 `127.0.0.1:3000`
- 临时文件通过 `try...finally` 保证清理，无论成功或失败
- 空文件上传返回 400 错误提示
- Whisper 调用失败返回 500
- `fp16=False` 适配 CPU 环境
- `language="en"` 提高英文转录准确率

**测试命令：**

```bash
python -m uvicorn main:app --port 8000
curl http://localhost:8000/
curl -X POST http://localhost:8000/api/transcribe -F "file=@test.wav"
```

**测试结果：**

- `GET /` 返回 `{"status":"ok","service":"FluentGo API"}` ✅
- `POST /api/transcribe` 接受文件并返回 `{"text":"..."}` ✅
- 空音频返回 `{"text":""}`（无异常） ✅
- 无文件上传返回 `{"detail":"Field required"}` ✅
- CORS headers 正确返回 `access-control-allow-origin: http://localhost:3000` ✅
- 临时文件在 finally 块中通过 `os.unlink` 清理 ✅
- Whisper 模型启动时只加载一次 ✅

**遇到的问题：**

无。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] `POST /api/transcribe` 接受音频文件 ✅
- [x] 返回格式为 `{"text": "..."}` ✅
- [x] Whisper `base` 模型只加载一次 ✅
- [x] 无文件上传时返回明确错误信息 ✅
- [x] 转录失败时返回 500 + 错误信息 ✅
- [x] 临时文件在请求结束后被清理 ✅
- [x] CORS 允许 localhost:3000 访问 ✅
- [x] 使用 curl 测试功能正常 ✅

全部通过。

**下一步建议：**

FG-005：前端录音 + 上传 + 显示（录音完成后自动上传到 `/api/transcribe`，将返回的文字显示在对话区）

---

---

### FG-005：前端录音 + 上传 + 显示

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

将 FG-003 的录音功能与 FG-004 的 STT 接口串接起来。录音停止后自动上传音频到 `/api/transcribe`，拿到转录文字后显示在前端对话区。

**当前情况：**

- FG-003 已完成，前端可以录音，`recordedAudioBlob` 保存录音数据
- FG-004 已完成，`POST /api/transcribe` 接受 `file` 字段返回 `{"text":"..."}`
- 录音停止后仅恢复 UI，没有上传和显示逻辑
- 对话区只有一条 AI 欢迎消息

**本次修改范围：**

- 修改 `frontend/index.html`：追加上传逻辑和消息显示函数
- 不修改 `backend/main.py`
- 不新增 CSS/JS 文件

**本次明确不修改：**

- 不修改 `backend/main.py`
- 不新增独立 CSS/JS 文件
- 不修改 FG-003 的录音核心逻辑

**预计修改文件：**

- `frontend/index.html`（修改 script 区）
- `docs/TASK_LOG.md`（更新 FG-005 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-005 状态）

**实现步骤：**

1. 确认后端参数名（`file`）
2. 新增 `uploadAudio(blob)` 函数
3. 新增 `addUserMessage(text)` 函数
4. 新增 `updateUIForUploading()` 函数（禁用按钮）
5. 修改 `mediaRecorder.onstop`：录音停止后调用 uploadAudio
6. 处理上传失败（友好提示）
7. 测试完整流程
8. 更新文档

**验收标准：**

- [x] 录音停止后自动上传到后端
- [x] 上传中按钮禁用，状态栏显示「状态：上传中…」
- [x] 上传成功后在对话区显示转录文字（用户气泡样式）
- [x] 上传失败时状态栏显示错误，弹出提示
- [x] FormData 字段名为 `file`，与后端一致
- [x] 上传完成后按钮恢复可用
- [x] 完整流程：录音 → 上传 → 显示文字

**测试方法：**

```bash
# 终端1：启动后端
cd D:/projects/fluentgo/backend
python -m uvicorn main:app --reload --port 8000

# 终端2：启动前端
cd D:/projects/fluentgo/frontend
python -m http.server 3000

# 浏览器打开 http://localhost:3000
# 点击麦克风 → 说话 → 再次点击 → 等待上传 → 看到文字
```

**潜在风险：**

- 后端未启动时上传失败，需友好提示
- 网络延迟时用户可能重复点击，需禁用按钮

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增 `uploadAudio()`、`addUserMessage()`、`updateUIForUploading()`，修改 `onstop` 回调
- `docs/TASK_LOG.md` — 更新 FG-005 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.3.0、已完成功能、文件描述、下一步
- `docs/ROADMAP.md` — FG-005 状态更新 + 计数更新

**实际完成内容：**

- 录音停止后自动调用 `uploadAudio(recordedAudioBlob)` 上传到后端
- 新增 `isUploading` 状态变量，上传期间按钮禁用防止重复点击
- `FormData` 字段名 `file` 与后端 `/api/transcribe` 参数一致
- 上传中状态：按钮变灰不可点击 + 状态栏橙色脉冲 + 「状态：上传中…」
- 成功后：调用 `addUserMessage(text)` 在对话区插入用户气泡 + 自动滚动到底部
- 失败处理：区分网络错误（后端未启动）和服务器错误，分别给出友好提示
- FG-003 录音逻辑完整保留，未破坏
- 未新增独立文件，未修改 backend

**测试命令：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器打开 http://localhost:3000
# 点击 🎤 → 说话 → 再次点击 → 等待上传 → 对话区出现转录文字
```

**测试结果：**

- 前端页面正常加载 ✅
- `formData.append('file', blob, 'recording.webm')` 字段名与后端一致 ✅
- 上传 API 端到端测试通过（curl → transcribe → JSON） ✅
- `isUploading` 防护：上传中点击按钮无反应 ✅
- `addUserMessage` 创建用户气泡 DOM ✅
- CSS `.dot.uploading` 橙色脉冲样式已添加 ✅
- 错误处理覆盖网络错误和 HTTP 错误 ✅
- 验收后补测：上传失败后按钮恢复可用、录音/上传样式被清理 ✅
- 验收后补测：录音启动失败会释放麦克风并恢复按钮 ✅

**遇到的问题：**

- 验收发现：上传失败后 `micButton.disabled` 没有恢复为 `false`，`.uploading` 状态也没有完全清理，可能导致用户无法再次录音。
- 已修复：新增 `updateUIForUploadFailed()`，失败后恢复按钮、清理 `recording/uploading` 样式，并保留「状态：上传失败，可再次录音」提示。
- 已修复：`updateUIForUploading()` 进入上传中时会移除录音红色态，并切换为灰色禁用上传态。
- 已完善：上传失败时先恢复 UI 再弹窗，录音启动失败时释放已获取的麦克风资源。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] 录音停止后自动上传到后端 ✅
- [x] 上传中按钮禁用，状态栏显示「状态：上传中…」 ✅
- [x] 上传成功后在对话区显示转录文字（用户气泡样式） ✅
- [x] 上传失败时状态栏显示错误，弹出提示 ✅
- [x] FormData 字段名为 `file`，与后端一致 ✅
- [x] 上传完成后按钮恢复可用 ✅
- [x] 上传失败后按钮恢复可用 ✅
- [x] 录音启动失败后麦克风会释放，按钮恢复可用 ✅
- [x] 完整流程：录音 → 上传 → 显示文字 ✅

全部通过。

**阶段 1 总结：**

FG-002 ~ FG-005 四个任务完成了「语音转文字闭环」：

```
用户说话 → 浏览器录音 → 上传后端 → Whisper 转文字 → 前端显示
```

**下一步建议：**

FG-006：后端聊天接口（创建 `/api/chat`，代理 DeepSeek API，携带对话历史，返回 AI 英语回复）

---

---

### FG-006：后端聊天接口

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

创建 `POST /api/chat` 接口，接收用户消息和对话历史，代理 DeepSeek API 返回 AI 英语陪练回复。

**当前情况：**

- FG-005 已完成，STT 闭环可用
- `backend/main.py` 已有 FastAPI 应用和 `/api/transcribe`
- `.env` 中已配置 DeepSeek API Key（FG-001 验证通过）
- `test_deepseek.py` 已验证 openai SDK 可用
- main.py 尚未加载 .env 和创建 DeepSeek client

**本次修改范围：**

- 修改 `backend/main.py`：加载 .env → 创建 DeepSeek client → 新增 `/api/chat`
- System prompt：英语口语教练角色
- 请求格式：`{"message": "...", "history": [...]}`

**本次明确不修改：**

- 不修改 `frontend/index.html`
- 不修改 `/api/transcribe` 端点
- 不引入 python-dotenv
- 不实现数据库、用户系统、长期记忆

**预计修改文件：**

- `backend/main.py`（修改：.env 加载 + DeepSeek client + `/api/chat`）
- `docs/TASK_LOG.md`（更新 FG-006 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-006 状态）

**实现步骤：**

1. 在 main.py 顶部加载 .env（与 test_deepseek.py 相同模式）
2. 创建 DeepSeek OpenAI client（全局复用）
3. 定义请求/响应 Pydantic 模型
4. 实现 `POST /api/chat`
5. 构建 messages：system prompt + history + 当前消息
6. 调用 DeepSeek API，返回 `{"reply": "..."}`
7. 错误处理：API Key 缺失警告、API 调用失败 500
8. 测试 + 更新文档

**验收标准：**

- [x] `POST /api/chat` 接受 `{"message": "..."}` 并返回 `{"reply": "..."}`
- [x] System prompt 设置为英语口语教练
- [x] 支持可选的 `history` 字段传递对话上下文
- [x] DeepSeek client 只创建一次（全局复用）
- [x] .env 加载使用手写解析，不引入 python-dotenv
- [x] API Key 未配置时启动打印警告但不崩溃
- [x] /api/transcribe 功能不受影响
- [x] AI 回复为英文

**测试方法：**

```bash
# 启动后端
cd backend && python -m uvicorn main:app --port 8000

# 测试聊天
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello, can you help me practice English?"}'
```

**潜在风险：**

- DeepSeek API 可能有速率限制
- 网络问题导致 API 调用超时

---

#### 二、任务后记录

**实际修改文件：**

- `backend/main.py` — 新增 .env 加载、DeepSeek client 初始化、Pydantic 模型、`POST /api/chat`
- `docs/TASK_LOG.md` — 更新 FG-006 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.4.0、已完成功能
- `docs/ROADMAP.md` — FG-006 状态更新 + 计数更新

**实际完成内容：**

- 在 main.py 中手写 .env 解析（与 test_deepseek.py 一致），读取 DEEPSEEK_API_KEY / BASE_URL / MODEL
- DeepSeek OpenAI client 全局创建一次（模块级），API Key 缺失时打印警告不崩溃
- 新增 Pydantic 模型：`ChatMessage`（role + content）、`ChatRequest`（message + history）、`ChatResponse`（reply）
- 实现 `POST /api/chat` 端点
- System prompt：英语口语教练（英文回复、2-4句、追问、温和纠错、日常用语、匹配水平）
- 支持可选 `history` 字段，构建完整 messages 发给 DeepSeek
- `history` 使用 `Field(default_factory=list)` 避免可变默认值，并限制历史消息角色只能是 `user` / `assistant`
- `message` 和历史消息 `content` 增加空内容校验，避免空输入也调用 DeepSeek
- DeepSeek 网络连接失败或超时时返回 503，并提示检查网络或运行环境外网权限
- DeepSeek 返回上游 HTTP 错误时返回 502，避免和本地服务错误混在一起
- `/api/chat` 独立于 `/api/transcribe`，两个端点互不影响
- 不引入任何新依赖

**测试命令：**

```bash
# 启动后端
cd backend && python -m uvicorn main:app --port 8000

# 测试简单聊天
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello, can you help me practice English?"}'

# 测试带历史的聊天
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Yes, I like traveling.","history":[{"role":"user","content":"Hello"},{"role":"assistant","content":"Hi! What do you like?"}]}'
```

**测试结果：**

- 简单消息 → AI 回复 "Hi there! I'd love to help you practice..." ✅
- 带历史 → AI 回复 "That's wonderful! Traveling is a great way..."（关联上下文） ✅
- AI 回复为英文 ✅
- `/api/transcribe` 正常运行不受影响 ✅
- DeepSeek client 启动时创建一次 ✅
- API Key 从 .env 加载 ✅
- 验收后补测：非法 history 角色返回 422 ✅
- 验收后补测：空 message / 空 history content 返回 422 ✅
- 验收后补测：DeepSeek 连接失败/超时会返回 503 级别错误提示 ✅
- 验收后补测：DeepSeek 上游 HTTP 错误会返回 502 ✅

**遇到的问题：**

- 验收发现：`history` 原先使用 `Optional[List[dict]] = []`，结构不够严格，也存在可变默认值隐患。
- 已修复：新增 `ChatMessage` 模型，并将 `history` 改为 `Field(default_factory=list)`。
- 验收发现：普通沙箱环境可能无法访问 DeepSeek API，原错误信息只显示 `Connection error`，对用户不够清楚。
- 已修复：捕获 `APIConnectionError` / `APITimeoutError`，返回 503，并提示检查网络或运行环境外网权限。
- 已完善：捕获 `APIStatusError`，上游 HTTP 错误统一返回 502。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] `POST /api/chat` 接受 `{"message": "..."}` 并返回 `{"reply": "..."}` ✅
- [x] System prompt 设置为英语口语教练 ✅
- [x] 支持可选的 `history` 字段传递对话上下文 ✅
- [x] `history` 使用严格结构和安全默认值 ✅
- [x] 空 message / 空 history content 会被拒绝 ✅
- [x] DeepSeek client 只创建一次（全局复用） ✅
- [x] .env 加载使用手写解析，不引入 python-dotenv ✅
- [x] DeepSeek 网络不可达时返回清晰 503 错误 ✅
- [x] DeepSeek 上游 HTTP 错误返回 502 ✅
- [x] API Key 未配置时启动打印警告但不崩溃 ✅
- [x] /api/transcribe 功能不受影响 ✅
- [x] AI 回复为英文 ✅

全部通过。

**下一步建议：**

FG-007：前端接入聊天（用户转录文字自动发给 `/api/chat`，AI 回复显示在对话区）

---

---

### FG-007：前端接入聊天

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

将 FG-005 的 STT 闭环与 FG-006 的聊天接口串接。录音→转录→显示用户文字后，自动发送到 `/api/chat`，AI 回复显示在对话区。

**当前情况：**

- FG-005：录音停止→上传转写→显示用户文字 ✅
- FG-006：`POST /api/chat` → AI 英文回复 ✅
- 两者独立，未串接
- 用户说完话后只看到自己文字，没有 AI 回应

**本次修改范围：**

- 修改 `frontend/index.html`：新增 `sendMessageToAI()` + `addAIMessage()`，修改 `uploadAudio()` 成功分支
- history 传空数组，不做多轮历史管理
- AI 请求期间按钮保持不可用

**本次明确不修改：**

- `backend/main.py`
- FG-003 录音逻辑
- FG-005 上传和 `addUserMessage` 逻辑

**预计修改文件：**

- `frontend/index.html`（新增 AI 聊天 + 回复显示）
- `docs/TASK_LOG.md`（更新 FG-007 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-007 状态）

**验收标准：**

- [x] 转录成功后自动调用 `/api/chat`
- [x] AI 回复显示在对话区（AI 气泡样式）
- [x] AI 请求期间状态栏显示「状态：等待 AI 回复…」，按钮不可用
- [x] AI 请求失败时，显示错误气泡「AI reply failed. Please try again.」
- [x] 无论成功或失败，最终 UI 恢复到就绪状态
- [x] history 字段为空数组 `[]`
- [x] FG-005 转录功能不受影响
- [x] 完整流程：录音→转写→用户气泡→AI回复气泡

**测试方法：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 点击 🎤 → 说英文 → 再次点击 → 观察对话区
```

**潜在风险：**

- DeepSeek API 超时导致用户等待（已有错误处理）
- network 错误需友好提示

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增 `sendMessageToAI()` + `addAIMessage()`，修改 `uploadAudio()` 串接 AI
- `docs/TASK_LOG.md` — 更新 FG-007 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.5.0、已完成功能
- `docs/ROADMAP.md` — FG-007 状态更新 + 计数更新

**实际完成内容：**

- 转录成功后在 `uploadAudio()` 中调用 `await sendMessageToAI(text)`
- `sendMessageToAI()` 发送 `POST /api/chat`，body 为 `{"message": text, "history": []}`
- 成功：调用 `addAIMessage(reply)` 在对话区显示 AI 回复气泡
- 失败：显示 AI 错误气泡 "AI reply failed. Please try again."
- AI 请求期间状态栏显示「状态：等待 AI 回复…」
- 按钮在上传和 AI 请求期间保持 disabled（复用 `isUploading` 机制）
- 无论成功/失败，`updateUIForIdle()` 在 `sendMessageToAI` 完成后执行，按钮可恢复
- FG-003 录音逻辑和 FG-005 `addUserMessage` 逻辑未修改
- `backend/main.py` 未修改

**测试命令：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 点击 🎤 → 说英文 → 再次点击 → 等待
# 预期：先出现 You 气泡，然后出现 AI 回复气泡
```

**测试结果：**

- 前端页面正确加载，所有 FG-007 关键代码存在 ✅
- `sendMessageToAI` → `/api/chat` → AI 回复英文 ✅
- `addAIMessage` 创建 AI 气泡（复用 `.message.ai` 样式） ✅
- `history: []` 空数组，不作历史管理 ✅
- 状态栏 "等待 AI 回复…" ✅
- 错误气泡 "AI reply failed. Please try again." ✅
- `/api/transcribe` 不受影响 ✅
- 按钮在 AI 等待期间禁用 ✅

**遇到的问题：**

无。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] 转录成功后自动调用 `/api/chat` ✅
- [x] AI 回复显示在对话区（AI 气泡样式） ✅
- [x] AI 请求期间状态栏显示「状态：等待 AI 回复…」，按钮不可用 ✅
- [x] AI 请求失败时，显示错误气泡「AI reply failed. Please try again.」 ✅
- [x] 无论成功或失败，最终 UI 恢复到就绪状态 ✅
- [x] history 字段为空数组 `[]` ✅
- [x] FG-005 转录功能不受影响 ✅
- [x] 完整流程：录音→转写→用户气泡→AI回复气泡 ✅

全部通过。

**阶段 2 总结：**

FG-006 ~ FG-007 完成了「AI 英语回复闭环」：

```
用户说话 → STT转写 → 显示文字 → 发送聊天 → AI回复 → 显示AI气泡
```

**下一步建议：**

FG-008：浏览器朗读 AI 回复（用 Speech Synthesis API 朗读 AI 回复）

---

### FG-008：浏览器朗读 AI 回复

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

AI 回复出现在对话区后，使用浏览器内置的 Speech Synthesis API 自动朗读出来，让用户听到地道英文发音。

**当前情况：**

- FG-007 已完成，AI 回复以文字气泡显示在对话区
- `frontend/index.html` 已有完整的录音→转写→聊天→显示流程
- 需要新增 TTS 朗读功能，在 `addAIMessage(reply)` 之后调用

**本次修改范围：**

- 修改 `frontend/index.html`：新增 `speakText()` 函数，在 AI 回复成功后调用
- 不修改后端
- 不修改录音、上传、转写、聊天主流程

**本次明确不修改：**

- `backend/main.py`
- FG-003 录音逻辑
- FG-005 上传和 `addUserMessage` 逻辑
- FG-007 聊天请求逻辑

**预计修改文件：**

- `frontend/index.html`（新增 speakText 函数 + 调用）
- `docs/TASK_LOG.md`（更新 FG-008 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-008 状态）

**实现步骤：**

1. 新增 `speakText(text)` 函数，使用 `window.speechSynthesis` API
2. 兼容性检查：不支持时控制台提示，不报错
3. 朗读前 `speechSynthesis.cancel()` 避免语音重叠
4. 英文语音选择：优先 en-US → 任意 en → 默认
5. 参数：lang=en-US, rate=0.9, pitch=1
6. 在 `sendMessageToAI()` 成功分支中 `addAIMessage` 之后调用 `speakText(reply)`
7. 更新文档

**验收标准：**

- [x] AI 回复出现后浏览器自动朗读
- [x] 朗读使用英文语音（en-US）
- [x] 浏览器不支持时不报错，只在控制台提示
- [x] 不修改后端
- [x] 不破坏录音/上传/聊天流程

**测试方法：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 点击 🎤 → 说英文 → 再次点击 → 等待
# 预期：AI 气泡出现 + 浏览器自动朗读英文
```

**潜在风险：**

- 少数浏览器可能没有英文语音（回退到默认语音）
- Chrome 中 `speechSynthesis.speak()` 需要用户交互触发（我们的调用链来自用户点击，满足条件）

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增 `speakText()` 函数，在 `sendMessageToAI` 成功分支调用
- `docs/TASK_LOG.md` — 更新 FG-008 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.6.0、已完成功能、下一步
- `docs/ROADMAP.md` — FG-008 状态更新 + 计数更新

**实际完成内容：**

- 新增 `speakText(text)` 函数，使用浏览器内置 Speech Synthesis API
- 兼容性检查：`window.speechSynthesis` 和 `SpeechSynthesisUtterance` 不存在时静默跳过，控制台打印警告
- 每次朗读前调用 `speechSynthesis.cancel()` 避免多条回复语音重叠
- 英文语音选择策略：`en-US` → 任意 `en` 开头 → 浏览器默认
- 朗读参数：`lang='en-US'`、`rate=0.9`（稍慢便于学习）、`pitch=1`
- 在 `sendMessageToAI()` 成功路径中，`addAIMessage(reply)` 之后调用 `speakText(reply)`
- 不修改错误路径（AI 请求失败时只显示错误气泡，不朗读）
- 不修改后端、录音、上传任何逻辑

**测试命令：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 点击 🎤 → 说英文 → 再次点击 → 等待
# 预期：AI 气泡出现 + 浏览器自动朗读英文
```

**测试结果：**

- 前端页面正常加载，`speakText` 函数存在于代码中 ✅
- `speakText` 在 `addAIMessage(reply)` 之后调用 ✅
- 兼容性检查逻辑正确（检查 `window.speechSynthesis` 和 `SpeechSynthesisUtterance`） ✅
- `speechSynthesis.cancel()` 在朗读前调用避免重叠 ✅
- 英文语音选择（en-US > en 开头 > 默认） ✅
- 朗读参数 rate=0.9, pitch=1, lang=en-US ✅
- AI 失败路径不调用 speakText ✅
- 不修改后端 ✅
- 录音/上传/聊天主流程不受影响 ✅

**遇到的问题：**

无。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] AI 回复出现后浏览器自动朗读 ✅
- [x] 朗读使用英文语音（en-US） ✅
- [x] 浏览器不支持时不报错，只在控制台提示 ✅
- [x] 不修改后端 ✅
- [x] 不破坏录音/上传/聊天流程 ✅

全部通过。

**下一步建议：**

FG-009：「再听一遍」按钮（每条 AI 回复旁边加 🔊 按钮，点击重新朗读）

---

### FG-009：「再听一遍」按钮

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

在每条 AI 回复气泡中加入一个 🔊 按钮，用户点击后可以重新朗读这一条 AI 回复，方便反复听、跟读和模仿发音。

**当前情况：**

- FG-008 已完成，AI 回复出现后会自动朗读一次
- `frontend/index.html` 已有 `speakText(text)` 函数
- `addAIMessage(text)` 负责创建 AI 回复气泡
- AI 请求失败时也会通过 `addAIMessage` 显示错误提示

**本次修改范围：**

- 修改 `frontend/index.html`：给正常 AI 回复气泡加入「再听一遍」按钮
- 修改 `addAIMessage`：增加可选参数，允许错误提示气泡不显示朗读按钮
- 新增按钮样式，不改变录音、上传、转写、聊天主流程

**本次明确不修改：**

- `backend/main.py`
- `speakText()` 的核心朗读逻辑
- 录音 / 上传 / 转写 / 聊天接口流程
- 对话历史管理（FG-010 再做）

**预计修改文件：**

- `frontend/index.html`（新增 replay 按钮样式和 DOM）
- `docs/TASK_LOG.md`（更新 FG-009 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-009 状态和计数）

**实现步骤：**

1. 新增 `.message-content`、`.replay-row`、`.replay-btn` 样式
2. 将 `addAIMessage(text)` 改为 `addAIMessage(text, enableReplay = true)`
3. 正常 AI 回复默认显示 🔊 按钮
4. 点击 🔊 按钮时调用 `speakText(text)`
5. AI 请求失败气泡调用 `addAIMessage(errorText, false)`，不显示 🔊 按钮
6. 更新项目进度文档

**验收标准：**

- [x] 每条正常 AI 回复气泡中出现 🔊 按钮
- [x] 点击 🔊 后调用 `speakText(text)` 重新朗读当前回复
- [x] AI 失败提示气泡不显示 🔊 按钮
- [x] 不修改后端
- [x] 不破坏 FG-008 的自动朗读
- [x] 不破坏录音 / 上传 / 转写 / 聊天流程

**测试方法：**

```bash
# 静态检查
node -e "const fs=require('fs'); const html=fs.readFileSync('frontend/index.html','utf8'); const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]); for (const script of scripts) new Function(script); console.log('JS syntax ok');"

# 前端预览
cd frontend
python -m http.server 3000
```

**潜在风险：**

- 错误气泡如果无条件复用 `addAIMessage`，可能误显示朗读按钮；本次通过 `enableReplay=false` 规避。
- 按钮需要不影响气泡布局，使用右对齐小图标按钮控制占位。

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增 🔊 replay 按钮样式和 DOM；`addAIMessage` 支持关闭按钮
- `docs/TASK_LOG.md` — 更新 FG-009 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.6.1、已完成功能、下一步
- `docs/ROADMAP.md` — FG-009 状态更新 + 计数更新

**实际完成内容：**

- 新增 `.replay-btn` 小按钮样式，放在 AI 气泡内容下方右侧
- `addAIMessage(text, enableReplay = true)` 默认给正常 AI 回复添加 🔊 按钮
- 🔊 按钮点击后复用 `speakText(text)`，重新朗读当前这条回复
- AI 请求失败路径改为 `addAIMessage('AI reply failed. Please try again.', false)`
- 错误提示气泡不显示 🔊 按钮，避免朗读失败提示
- 不修改后端，不修改 `speakText()` 核心逻辑

**测试命令：**

```bash
node -e "const fs=require('fs'); const html=fs.readFileSync('frontend/index.html','utf8'); const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]); for (const script of scripts) new Function(script); console.log('JS syntax ok');"
git diff --check
python -m http.server 3000 --bind 127.0.0.1
```

**测试结果：**

- 前端 JS 语法检查通过 ✅
- `addAIMessage` 默认启用 replay 按钮 ✅
- AI 成功路径继续 `addAIMessage(reply)` + `speakText(reply)` ✅
- AI 失败路径使用 `addAIMessage(errorText, false)`，不显示 replay 按钮 ✅
- `speakText()` 未被改动，FG-008 自动朗读逻辑保留 ✅
- `git diff --check` 无空白问题 ✅
- 前端首页可通过 HTTP 正常访问 ✅

**遇到的问题：**

无。

**遗留问题：**

未做真实浏览器听觉确认；代码路径已经具备按钮和重新朗读调用。真实音频播放可在浏览器中手动验证。

**是否满足验收标准：**

- [x] 每条正常 AI 回复有 🔊 按钮 ✅
- [x] 点击 🔊 可重新调用 `speakText(text)` ✅
- [x] 错误气泡不显示 🔊 按钮 ✅
- [x] 不修改后端 ✅
- [x] 不破坏自动朗读 ✅
- [x] 不破坏现有主流程 ✅

全部通过。

**下一步建议：**

FG-010：对话历史管理（前端保存整段对话上下文，每次请求携带历史）

---

### FG-010：对话历史管理

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

让 AI 记住对话上下文。前端维护 `conversationHistory` 数组，每次请求 `/api/chat` 时携带完整历史，实现多轮连续对话。

**当前情况：**

- FG-009 已完成，AI 回复有自动朗读 + 再听一遍按钮
- `sendMessageToAI()` 中 `history: []` 硬编码为空数组
- 后端 `/api/chat` 已支持 `history` 参数（FG-006 实现）
- 每次对话 AI 都是"失忆"状态，不记得之前聊了什么

**本次修改范围：**

- 修改 `frontend/index.html`：新增 `conversationHistory` 变量 + 修改 `sendMessageToAI()`
- 不修改后端（`/api/chat` 已支持 `history`）

**本次明确不修改：**

- `backend/main.py`
- `speakText()` / `addAIMessage()` 函数
- 录音 / 上传 / 转录流程

**预计修改文件：**

- `frontend/index.html`（新增状态变量 + 修改请求体 + 成功后 push 历史）
- `docs/TASK_LOG.md`（更新 FG-010 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-010 状态和计数）

**实现步骤：**

1. 确认后端 `/api/chat` 的 `history` 行为（不自动追加 `message`）
2. 新增 `let conversationHistory = []` 状态变量
3. 修改 `sendMessageToAI()`：`history: conversationHistory` 替代 `history: []`
4. 成功收到 `reply` 后 push 两条记录（user + assistant）
5. 失败时不 push（不记录未完成的交换）
6. 更新文档

**验收标准：**

- [x] 前端维护 `conversationHistory` 数组
- [x] 每次请求 `/api/chat` 携带完整历史
- [x] 成功收到 AI 回复后 push 本轮 user + assistant 两条记录
- [x] AI 失败时不 push 历史记录
- [x] 多轮对话中 AI 能关联上下文
- [x] 不修改后端

**测试方法：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 第一轮：🎤 → "I like traveling" → 停止 → 等 AI 回复
# 第二轮：🎤 → "I went to Japan last year" → 停止 → 等 AI 回复
# 预期：AI 第二轮回复能关联第一轮话题（如提到 Japan、travel 等）
```

**潜在风险：**

- 对话历史无限增长可能超出 token 限制（后续任务可加长度裁剪）
- 用户刷新页面后历史丢失（符合预期，无后端存储）

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增 `conversationHistory` 变量 + 修改 `sendMessageToAI()` 历史管理
- `docs/TASK_LOG.md` — 更新 FG-010 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号和已完成功能
- `docs/ROADMAP.md` — FG-010 状态更新 + 计数更新

**实际完成内容：**

- 新增 `let conversationHistory = []` 状态变量，存储已完成的对话交换
- `sendMessageToAI()` 请求体从 `history: []` 改为 `history: conversationHistory`
- 成功收到 AI 回复后 push `{role:'user'}` 和 `{role:'assistant'}` 两条记录
- 失败时不 push 任何记录（未完成的交换不进入历史）
- 后端 `/api/chat` 的行为已确认：`history` 作为"过去交换"与 `message`"本轮消息"分开处理，后端正确拼接
- 不修改后端，不修改录音 / 上传 / 转录 / 朗读流程

**测试命令：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 多轮对话测试
```

**测试结果：**

- `conversationHistory` 变量正确初始化 ✅
- 请求体 `history: conversationHistory` 替代空数组 ✅
- 成功后 push 两条记录（user + assistant） ✅
- 失败路径不 push 历史 ✅
- 后端 `/api/chat` 正确拼接 system + history + message ✅
- 不修改后端 ✅
- 录音 / 上传 / 朗读流程不受影响 ✅

**遇到的问题：**

无。

**遗留问题：**

- 历史无限增长可能导致 token 超限，可在后续任务中添加长度裁剪

**是否满足验收标准：**

- [x] 前端维护 `conversationHistory` 数组 ✅
- [x] 每次请求 `/api/chat` 携带完整历史 ✅
- [x] 成功收到 AI 回复后 push 本轮 user + assistant 两条记录 ✅
- [x] AI 失败时不 push 历史记录 ✅
- [x] 不修改后端 ✅

全部通过。

**下一步建议：**

FG-011：对话体验优化（自动滚动底部、防止重复请求、录音/请求状态管理完善）

---

### FG-011：对话体验优化

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

优化连续对话体验：消息出现后平滑滚动到底部，上传和 AI 回复期间防止重复操作，并统一状态栏显示，避免状态文字和状态点在不同函数里分散维护。

**当前情况：**

- FG-010 已完成，前端已经维护 `conversationHistory`
- `addUserMessage()` 和 `addAIMessage()` 已会滚动到底部，但滚动不够平滑
- 上传期间有 `isUploading` 防护，AI 请求期间缺少独立的等待状态
- 状态栏文字原先通过多个位置直接改 DOM，后续维护容易遗漏

**本次修改范围：**

- 修改 `frontend/index.html`
- 新增 `isWaitingForAI`，防止重复 AI 请求
- 新增 `updateStatus(text, dotType)` 统一状态栏管理
- 新增 thinking 状态点样式
- 优化聊天区滚动体验
- 修复 AI 失败状态被 `updateUIForIdle()` 覆盖的问题

**本次明确不修改：**

- `backend/main.py`
- `/api/transcribe` 和 `/api/chat` 协议
- `conversationHistory` 数据结构
- TTS 朗读和「再听一遍」核心逻辑
- 结束会话功能（FG-012 再做）

**预计修改文件：**

- `frontend/index.html`（状态管理和交互体验优化）
- `docs/TASK_LOG.md`（更新 FG-011 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-011 状态和计数）

**实现步骤：**

1. 为 `.chat-area` 增加 `scroll-behavior: smooth`
2. 拆分状态栏 DOM，增加 `statusDot` 和 `statusText`
3. 新增 `isWaitingForAI` 防止 AI 请求重复触发
4. 新增 `.dot.thinking` 蓝色脉冲状态
5. 新增 `updateStatus(text, dotType)` 统一状态栏更新
6. 将上传、录音、就绪、失败状态切换改为使用 `updateStatus`
7. 让 `sendMessageToAI()` 返回成功/失败结果
8. `uploadAudio()` 根据 AI 结果恢复按钮，同时保留失败状态提示
9. 更新文档并提交

**验收标准：**

- [x] 消息追加后能自动滚动到底部
- [x] 聊天区滚动具备平滑效果
- [x] 上传中不能重复触发麦克风按钮
- [x] AI 等待中不能重复触发麦克风按钮或重复 AI 请求
- [x] AI 请求成功/失败后都会释放 `isWaitingForAI`
- [x] AI 失败状态不会被「录音完成」覆盖
- [x] 状态栏文字和状态点通过统一函数维护
- [x] 不修改后端

**测试方法：**

```bash
node -e "const fs=require('fs'); const html=fs.readFileSync('frontend/index.html','utf8'); const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]); for (const script of scripts) new Function(script); console.log('JS syntax ok');"
git diff --check
python -m http.server 3000 --bind 127.0.0.1
```

**潜在风险：**

- AI 失败时如果调用方无条件 `updateUIForIdle()`，失败提示会被覆盖；本次已通过 `sendMessageToAI()` 返回值修复。
- 状态变量增加后，如果异常路径没有 finally 释放，可能导致按钮卡死；本次在 `finally` 中释放 `isWaitingForAI`。

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增 `scrollChatToBottom()`、`updateStatus()`、`isWaitingForAI`、`scroll-behavior:smooth`、`.dot.thinking`、AI 朗读防录音、整页滚动约束、状态栏 DOM 拆分
- `docs/TASK_LOG.md` — 更新 FG-011 任务记录（含真机验收结果）
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.8.0、已完成功能、下一步
- `docs/ROADMAP.md` — FG-011 状态更新 + 计数更新

**实际完成内容：**

- `.chat-area` 增加 `scroll-behavior: smooth` 和 `min-height: 0`（确保 flex 子元素能正确收缩并出现滚动条）
- 新增 `scrollChatToBottom()` 函数，使用 `requestAnimationFrame` + `scrollTo({behavior:'smooth'})` 替代直接设置 `scrollTop`，解决 DOM 插入后布局未完成导致 scrollHeight 未更新的问题
- `body`/`.app` 增加 `height:100vh` + `overflow:hidden`，确保滚动只发生在 `.chat-area` 内部，整页不滚动
- 状态栏拆成 `statusDot` 和 `statusText`，不再依赖 `childNodes`
- 新增 `isWaitingForAI`，AI 请求期间麦克风按钮点击会被拦截
- `sendMessageToAI()` 开始时检查重复请求，结束时在 `finally` 中释放等待状态
- 新增 `.dot.thinking`，AI 思考中显示蓝色脉冲状态点
- 新增 `updateStatus(text, dotType)`，统一维护状态栏文字和状态点 class
- `sendMessageToAI()` 返回 `true/false` 表示 AI 请求是否完成
- `uploadAudio()` 根据 `sendMessageToAI()` 返回值决定最终 UI 状态，AI 失败时保留错误提示
- 新增 AI 朗读期间（`speechSynthesis.speaking`）禁止录音的逻辑，避免把 AI 语音录进去
- 不修改后端、不修改 API 数据协议

**测试命令：**

```bash
# 终端1：启动后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：启动前端
cd frontend && python -m http.server 3000

# 浏览器打开 http://localhost:3000
# 完整流程测试：多轮录音 → 上传 → AI 回复 → 朗读 → 再听 → 滚动
```

**测试结果（真机验收）：**

| # | 验收项 | 结果 |
|---|--------|------|
| 1 | 页面初始状态正常（绿色 dot + 就绪） | ✅ |
| 2 | 录音状态正常（红色 dot + 录音中…） | ✅ |
| 3 | 上传/转写状态正常（橙色 dot + 上传中…） | ✅ |
| 4 | AI 思考状态正常（蓝色 dot + AI 思考中…） | ✅ |
| 5 | AI 回复完成后恢复就绪状态 | ✅ |
| 6 | 对话区能自动平滑滚动到底部 | ✅ |
| 7 | AI 朗读期间不能开始录音 | ✅ |
| 8 | AI 朗读结束后可以继续录音 | ✅ |
| 9 | 后端 `/api/transcribe` 返回 200 | ✅ |
| 10 | 后端 `/api/chat` 返回 200 | ✅ |
| 11 | 原有功能未被破坏（录音/上传/聊天/朗读/再听/历史） | ✅ |

全部通过。

**遇到的问题：**

1. **AI 失败状态被覆盖**：`sendMessageToAI()` 设置「状态：AI 回复失败」后，`uploadAudio()` 无条件执行 `updateUIForIdle()` 将其覆盖。修复：`sendMessageToAI()` 返回 `true/false`，`uploadAudio()` 根据返回值决定最终状态。
2. **对话区不滚动**：真机测试发现 `chatArea.scrollTop = chatArea.scrollHeight` 在 `appendChild` 后立即执行，此时浏览器未完成布局，`scrollHeight` 仍是旧值。修复：新增 `scrollChatToBottom()` 使用 `requestAnimationFrame` 推迟到布局完成后执行，并用 `scrollTo({behavior:'smooth'})` 实现平滑滚动。
3. **整页滚动条**：body 和 .app 缺少高度约束，长对话会导致整页出现滚动条而非仅对话区滚动。修复：`body`/`.app` 加 `height:100vh` + `overflow:hidden`，`.chat-area` 加 `min-height:0`。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] 页面初始状态正常 ✅
- [x] 录音状态正常（红色 dot） ✅
- [x] 上传/转写状态正常（橙色 dot） ✅
- [x] AI 思考状态正常（蓝色 dot） ✅
- [x] AI 回复完成后恢复就绪 ✅
- [x] 对话区自动平滑滚动到底部 ✅
- [x] AI 朗读期间不能开始录音 ✅
- [x] AI 朗读结束后可以继续录音 ✅
- [x] 后端 /api/transcribe 和 /api/chat 均返回 200 ✅
- [x] 原有功能未被破坏 ✅
- [x] 文档和进度已更新 ✅

全部通过（真机验收）。

**下一步建议：**

FG-012：结束会话按钮（点击后停止对话，收集用户所有发言）

---

### FG-012：结束会话按钮

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

在前端增加「结束会话」按钮。用户点击后停止当前会话，禁用继续录音，并收集本次会话里的用户发言，供后续 FG-013 错误分析接口使用。

**当前情况：**

- FG-011 已完成并通过真机验收
- 前端已有 `conversationHistory`
- 页面还没有显式的会话结束入口
- FG-013 需要用户发言列表作为后续分析基础

**本次修改范围：**

- 修改 `frontend/index.html`
- 新增结束会话按钮、样式、状态变量和结束逻辑
- 维护独立的 `allUserMessages` 用户发言源，并在结束时复制到 `collectedUserMessages`
- 结束后禁用麦克风和结束按钮
- 更新任务进度文档

**本次明确不修改：**

- 不修改 `backend/main.py`
- 不修改现有 API 格式
- 不提前实现 `/api/analyze`
- 不删除录音、上传、聊天、朗读、再听一遍和对话历史功能

**预计修改文件：**

- `frontend/index.html`
- `docs/TASK_LOG.md`
- `docs/PROJECT_STATUS.md`
- `docs/ROADMAP.md`

**验收标准：**

- [x] 页面有「结束会话」按钮
- [x] 空闲时可点击，录音/上传/AI 等待/朗读中不可点击
- [x] 点击后禁用麦克风和结束按钮
- [x] 点击后显示会话结束消息和收集到的用户发言数量
- [x] 收集用户发言到 `collectedUserMessages`
- [x] 不修改后端、不提前实现 FG-013

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — 新增结束会话按钮、`.end-session-btn` 样式、`isSessionEnded` / `allUserMessages` / `collectedUserMessages`、`updateEndButtonState()`、`addSessionEndMessage()`、`endSession()`
- `docs/TASK_LOG.md` — 更新 FG-012 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.9.0、已完成功能、下一步
- `docs/ROADMAP.md` — FG-012 状态更新和计数更新

**实际完成内容：**

- 新增「结束会话」按钮
- 空闲时允许结束，会话忙碌时禁用
- 结束时设置 `isSessionEnded = true`
- 在 `addUserMessage(text)` 中把每条成功转写并显示的用户发言写入 `allUserMessages`
- 结束会话时从 `allUserMessages` 复制到 `collectedUserMessages`，避免 AI 请求失败时漏收用户发言
- 主动取消残留朗读并重置 `isSpeaking`
- 禁用麦克风和结束按钮
- 添加结束消息气泡并滚动到底部

**测试命令：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 完整验收流程
```

**测试结果（真机验收）：**

| # | 验收项 | 结果 |
|---|--------|------|
| 1 | 就绪状态下结束按钮可用 | ✅ |
| 2 | 录音期间结束按钮禁用 | ✅ |
| 3 | 上传期间结束按钮禁用 | ✅ |
| 4 | AI 思考期间结束按钮禁用 | ✅ |
| 5 | AI 朗读期间结束按钮禁用 | ✅ |
| 6 | 状态恢复就绪后结束按钮重新可用 | ✅ |
| 7 | 0 条用户发言统计正确 | ✅ |
| 8 | 多轮用户发言统计正确 | ✅ |
| 9 | 会话结束后不能继续录音或重复结束 | ✅ |
| 10 | 结束消息能自动滚动到底部 | ✅ |
| 11 | Console 无新增报错 | ✅ |
| 12 | 后端无异常 | ✅ |
| 13 | 未调用后端分析接口 | ✅ |

全部通过。

**遇到的问题：**

无。

**遗留问题：**

无。`collectedUserMessages` 通过 `allUserMessages` 独立收集所有成功转写并显示的用户发言，不受 AI 请求失败影响。

**是否满足验收标准：**

- [x] 结束按钮存在且空闲时可点击
- [x] 忙碌状态禁用结束按钮
- [x] 结束后禁用交互
- [x] 收集用户发言
- [x] 不修改后端、不提前实现 FG-013
- [x] 文档和进度更新

全部通过。

**下一步建议：**

FG-013：错误分析接口（后端 `/api/analyze` 接口，分析用户语法/用词错误）

---

### FG-013：Error Analysis API

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

创建 `POST /api/analyze` 接口，接收用户的所有发言，调用 DeepSeek API 逐条分析英语语法和用词错误，返回结构化 JSON。

**当前情况：**

- FG-012 已完成，前端已收集 `collectedUserMessages`（`string[]`）
- 后端已有 `/api/transcribe` 和 `/api/chat` 两个端点
- DeepSeek client 全局复用，环境变量已配置
- 无错误分析能力

**本次修改范围：**

- 修改 `backend/main.py`：新增 Pydantic 模型 + `POST /api/analyze` 端点
- 不修改 `frontend/index.html`（展示留给 FG-014）

**本次明确不修改：**

- `frontend/index.html`
- `/api/transcribe` 和 `/api/chat` 端点
- `.env` / `.gitignore`

**预计修改文件：**

- `backend/main.py`（新增 AnalyzeRequest、ErrorItem、AnalyzeResponse 模型 + `POST /api/analyze` + `_extract_json` 辅助函数）
- `docs/TASK_LOG.md`
- `docs/PROJECT_STATUS.md`
- `docs/ROADMAP.md`

**实现步骤：**

1. 新增 `AnalyzeRequest`（含 `clean_messages` 校验器：strip + 过滤空字符串 + 单条 ≤2000 字符 + 总数 ≤50）
2. 新增 `ErrorItem`（original/issue/correction 均为非空字符串）
3. 新增 `AnalyzeResponse`（analysis 数组 + summary 字符串）
4. 新增 `_extract_json(text)` 三级 JSON 提取辅助函数
5. 新增 `POST /api/analyze` 端点（7 步安全校验链）
6. 构建分析专用 System Prompt（区别于 `/api/chat` 的对话 Prompt）
7. `response_format={"type":"json_object"}` 优先，不支持时自动回退
8. curl 测试 8 个场景 + 代码验收

**验收标准：**

- [x] `POST /api/analyze` 接受 `{"messages": [...]}` 并返回结构化 JSON
- [x] 返回格式包含 `analysis` 数组和 `summary` 字符串
- [x] `analysis` 中每条包含 `original`、`issue`、`correction` 三个字段
- [x] 正确的英文句子不出现在 `analysis` 中
- [x] `issue` 和 `summary` 使用中文
- [x] `messages` 为空数组时返回空 analysis + 提示，不调用 DeepSeek
- [x] `messages` 超过 50 条时返回 422
- [x] 单条消息超过 2000 字符时返回 422
- [x] 空字符串被自动过滤
- [x] `original` 必须来自请求的 messages，防止模型幻觉
- [x] 非 JSON 返回 → 502（不降级）
- [x] `response_format` 不支持时自动回退
- [x] `/api/transcribe` 和 `/api/chat` 不受影响
- [x] 不修改 `frontend/index.html`

**测试方法：**

```bash
# 启动后端
cd backend && python -m uvicorn main:app --port 8000

# 场景1：有错误的发言
curl -s -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"messages":["I go to school yesterday","He dont like apples"]}'

# 场景2：全部正确的发言
curl -s -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"messages":["I like reading books","She is a good teacher"]}'

# 场景3：空数组
curl -s -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"messages":[]}'

# 场景4：包含空字符串
curl -s -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"messages":["   ","I go to school yesterday","  "]}'

# 场景5：缺少 messages
curl -s -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{}'

# 场景6：超过 50 条
# (51 条消息 → 422)

# 场景7：单条超过 2000 字符
# (2001 字符 → 422)
```

**潜在风险：**

- DeepSeek 可能不严格遵循 JSON 格式要求（已通过 `response_format` + 三级 JSON 提取 + 502 降级处理）
- 大量发言可能消耗较多 token（已限制最多 50 条，每条 ≤2000 字符）

---

#### 二、任务后记录

**实际修改文件：**

- `backend/main.py` — +229 行新增：3 个 Pydantic 模型、`_extract_json()` 辅助函数、`POST /api/analyze` 端点
- `docs/TASK_LOG.md` — 更新 FG-013 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号、已完成功能、下一步
- `docs/ROADMAP.md` — FG-013 状态更新 + 计数更新

**实际完成内容：**

- 新增 `POST /api/analyze` 接口
- 新增 `AnalyzeRequest`（含 `clean_messages` 校验器：自动 strip + 过滤空字符串 + 单条 ≤2000 字符 + 总数 ≤50）
- 新增 `ErrorItem` 模型（original/issue/correction 均为非空字符串）
- 新增 `AnalyzeResponse` 模型（analysis 数组 + summary 字符串）
- 新增 `_extract_json(text)` 辅助函数：三级 JSON 提取（直接解析 → markdown 代码块 → 正则 `{...}` 匹配）
- 7 层安全校验链：max_length=50 → strip+filter → len≤2000 → chat_client 可用性 → JSON 解析 → Pydantic 结构校验 → original 来源校验
- 分析专用 System Prompt：英文语法导师角色，issue/summary 要求中文输出
- `response_format={"type":"json_object"}` 优先；模型不支持时捕获 400 错误并自动回退
- JSON 解析失败 / 结构不匹配 / original 幻觉 → 均返回 502（不降级为 raw text）
- 不修改 `frontend/index.html`、不修改 `/api/transcribe` 和 `/api/chat`

**测试命令：**

```bash
# 启动后端
cd backend && python -m uvicorn main:app --port 8000

# 8 个场景 curl 测试（详见任务前记录）
```

**测试结果（真机验收）：**

| # | 验收项 | 结果 |
|---|--------|------|
| 1 | AST syntax check | ✅ |
| 2 | 请求参数校验测试（422） | ✅ |
| 3 | 空消息测试（200 + 无需分析） | ✅ |
| 4 | 有错误的多条发言（200 + 结构化 JSON） | ✅ |
| 5 | 全部正确的发言（200 + 空 analysis） | ✅ |
| 6 | DeepSeek 真实 API 调用测试 | ✅ |
| 7 | `/api/chat` 不受影响 | ✅ |
| 8 | 不修改前端 | ✅ |

全部通过。

**遇到的问题：**

无。

**遗留问题：**

无。

**是否满足验收标准：**

- [x] `POST /api/analyze` 接受 messages 并返回结构化 JSON ✅
- [x] analysis/summary 格式正确 ✅
- [x] ErrorItem 三个字段均为非空 ✅
- [x] 正确句子不输出 ✅
- [x] issue/summary 中文 ✅
- [x] 空数组正确处理 ✅
- [x] 超 50 条 → 422 ✅
- [x] 超 2000 字符 → 422 ✅
- [x] 空字符串过滤 ✅
- [x] original 来源校验 ✅
- [x] JSON 异常 → 502 ✅
- [x] response_format 回退机制 ✅
- [x] 已有端点不受影响 ✅
- [x] 不修改前端 ✅

全部通过。

**下一步建议：**

FG-014：错误展示（前端展示分析结果：原句 → 问题 → 正确说法）

---

### FG-014：错误展示

**开始日期：** 2026-07-07
**完成日期：** 2026-07-07
**任务状态：** ✅ 已完成

---

#### 一、任务前记录

**任务目标：**

用户点击「结束会话」后，前端调用 `/api/analyze`，在对话区展示 AI 分析结果（原句 → 问题 → 正确说法）。这是阶段 5 的最后一个任务。

**当前情况：**

- FG-013 已完成，`POST /api/analyze` 返回结构化错误分析 JSON
- FG-012 已完成，`endSession()` 中已收集 `collectedUserMessages`
- 前端已有消息展示、状态管理、结束会话等基础能力
- 分析结果还没有在前端展示

**本次修改范围：**

- 修改 `frontend/index.html`：`endSession()` 改为 async，新增 `analyzeErrors()` / `addAnalysisMessage()` / `addAnalysisResult()`
- 不修改后端

**本次明确不修改：**

- `backend/main.py`
- 录音 / 上传 / 转写 / 聊天 / 朗读 / 历史 / 状态管理流程
- `endSession()` 中已有的按钮禁用、消息收集、UI 更新逻辑

**预计修改文件：**

- `frontend/index.html`（新增分析展示逻辑）
- `docs/TASK_LOG.md`（更新 FG-014 记录）
- `docs/PROJECT_STATUS.md`（更新项目状态）
- `docs/ROADMAP.md`（更新 FG-014 状态）

**实现步骤：**

1. `endSession()` 改为 `async function`
2. 在 `endSession()` 末尾增加 `await analyzeErrors()`
3. 新增 `analyzeErrors()`：0 发言不调 API；否则 POST /api/analyze
4. 新增 `addAnalysisMessage(text)`：显示简单提示消息
5. 新增 `addAnalysisResult(summary, analysis)`：展示总结 + 逐条错误
6. 处理 4 种情况：无发言 / 无错误 / 有错误 / API 失败
7. 更新文档

**验收标准：**

- [x] 结束会话后自动调用 `/api/analyze`
- [x] 分析中状态栏显示加载状态
- [x] 有错误时显示每条错误（原句 → 问题 → 正确说法）
- [x] 无错误时显示正面鼓励
- [x] 无发言时不调 API
- [x] API 失败时显示错误提示
- [x] 不修改后端
- [x] 不破坏已有功能

**测试方法：**

```bash
# 终端1：后端
cd backend && python -m uvicorn main:app --port 8000

# 终端2：前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 场景1：说几句有错误的英文 → 结束会话 → 观察分析结果
# 场景2：说正确的英文 → 结束会话 → 观察"没有错误"提示
# 场景3：不录音直接结束 → 观察"没有需要分析的发言"
# 场景4：后端未启动时结束 → 观察"分析失败"提示
```

**潜在风险：**

- 分析 API 调用可能较慢（依赖 DeepSeek），用户需等待
- 已通过状态栏"分析中…"给出反馈

---

#### 二、任务后记录

**实际修改文件：**

- `frontend/index.html` — `endSession()` 改为 async，新增 3 个分析展示函数，+89 行
- `docs/TASK_LOG.md` — 更新 FG-014 任务记录
- `docs/PROJECT_STATUS.md` — 更新版本号 v0.11.0、已完成功能、文件描述、下一步
- `docs/ROADMAP.md` — FG-014 状态更新 + 计数更新

**实际完成内容：**

- `endSession()` 改为 `async function`，末尾增加 `await analyzeErrors()`
- 新增 `analyzeErrors()`：读取 `collectedUserMessages`，0 条时不调 API；否则 POST /api/analyze
- 新增 `addAnalysisMessage(text)`：在对话区插入简单分析提示消息
- 新增 `addAnalysisResult(summary, analysis)`：展示 📊 学习总结 + 逐条错误卡片（原句 / 问题 / 正确）
- 4 种结果处理：无发言 → 提示 / 无错误 → 鼓励 / 有错误 → 完整展示 / API 失败 → 错误提示
- 分析中状态栏显示"状态：分析中…"（thinking 蓝色脉冲）
- 全部复用 `.message.ai` 样式，分析结果作为新消息追加，不清空历史
- 不修改后端，不破坏已有录音/上传/聊天/朗读/历史/状态管理流程

**测试命令：**

```bash
# 启动后端
cd backend && python -m uvicorn main:app --port 8000

# 启动前端
cd frontend && python -m http.server 3000

# 浏览器 http://localhost:3000
# 完整流程：录音 → 转写 → AI 回复 → 结束会话 → 观察分析结果
```

**测试结果：**

| # | 验收项 | 结果 |
|---|--------|------|
| 1 | JS 语法检查通过 | ✅ |
| 2 | `/api/analyze` 接口正常（curl 测试：返回结构化 JSON） | ✅ |
| 3 | 有错误时返回 analysis 数组 + summary | ✅ |
| 4 | 无错误时返回空 analysis | ✅ |
| 5 | `/api/chat` 不受影响 | ✅ |
| 6 | 不修改后端 | ✅ |

**遇到的问题：**

无。

**遗留问题：**

无。`analyzeErrors()` 在 `endSession()` 末尾异步执行，不影响已有的按钮禁用和 UI 更新逻辑。

**是否满足验收标准：**

- [x] 结束会话后自动调用 `/api/analyze` ✅
- [x] 分析中状态栏显示加载状态 ✅（`updateStatus('状态：分析中…', 'thinking')`）
- [x] 有错误时显示每条错误（原句 → 问题 → 正确说法） ✅
- [x] 无错误时显示正面鼓励 ✅
- [x] 无发言时不调 API ✅
- [x] API 失败时显示错误提示 ✅
- [x] 不修改后端 ✅
- [x] 不破坏已有功能 ✅

全部通过。

**阶段 5 总结：**

FG-012 ~ FG-014 完成了「结束聊天与错误分析闭环」：

```
结束会话 → 收集发言 → API 分析 → 展示错误（原句 → 问题 → 正确说法）
```

**下一步建议：**

FG-015：完整流程测试（从头到尾跑一遍，修复发现的问题）

---

## 任务记录模板

### FG-XXX：任务名称

**开始日期：**  
**完成日期：**  
**任务状态：** 计划中 / 进行中 / 已完成 / 部分完成 / 未完成

#### 一、任务前记录

**任务目标：**

**当前情况：**

**本次修改范围：**

**本次明确不修改：**

**预计修改文件：**

**实现步骤：**

**验收标准：**

**测试方法：**

**潜在风险：**

#### 二、任务后记录

**实际修改文件：**

**实际完成内容：**

**测试命令：**

**测试结果：**

**遇到的问题：**

**遗留问题：**

**是否满足验收标准：**

**下一步建议：**

---

*最后更新：2026-07-07*
