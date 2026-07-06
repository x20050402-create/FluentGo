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

*最后更新：2026-06-29*
