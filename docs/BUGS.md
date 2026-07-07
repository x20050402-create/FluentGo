# BUGS.md

> 记录尚未解决的问题。

---

## 当前 Bug

### BUG-001：Windows 终端 GBK 编码导致输出乱码

- **Bug 编号：** BUG-001
- **发现日期：** 2026-06-29
- **发现任务：** FG-001
- **严重程度：** 低（不影响功能，仅影响日志可读性）

**报错内容：**

```
UnicodeEncodeError: 'gbk' codec can't encode character '✅' in position 0: illegal multibyte sequence
```

**出现场景：**

Windows 中文终端运行 Python 脚本，print 语句包含 emoji 或某些中文字符时触发。

**复现步骤：**

1. 打开 Windows 终端（默认 GBK 编码）
2. 运行 `python backend/test_deepseek.py`
3. 脚本中 print 的 emoji 和中文字符触发编码错误

**当前状态：** 已缓解，未根治

**临时解决方法：**

- 将 test_deepseek.py 中的 emoji（✅/❌）替换为 ASCII 字符（`[OK]` / `[FAIL]`）
- 脚本可正常运行，核心功能不受影响

**最终解决方法：** 待定。可选方案：
- 在所有脚本开头设置 `sys.stdout` 编码为 UTF-8
- 使用英文日志替代中文日志
- 在终端中执行 `chcp 65001` 切换到 UTF-8

---

## 已修复

*暂无。*

---

## BUG：录音上传成功但转录为空

**现象：**

前端录音成功，Blob 有大小，后端 `/api/transcribe` 返回 200，但转录文本为空。

**排查过程：**

- CORS 曾导致请求失败，后端补充 CORSMiddleware。
- Live Server 5500 调 8000 出现 canceled，改为 FastAPI 托管前端页面。
- 后端保存 `debug_upload.webm` 后发现播放无声。
- Console 显示音频轨道为 `麦克风 (ToDesk Virtual Audio)`。

**原因：**

浏览器选中了 ToDesk Virtual Audio 虚拟麦克风，而不是真实麦克风。

**解决：**

在 Windows 声音设置/浏览器麦克风权限中切换为真实麦克风后恢复正常。

**验证：**

已成功完成：

录音 → 转文字 → AI 回复 → 语音播放。

---

*最后更新：2026-06-29*
