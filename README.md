# log-trim

日志大到编辑器打开就要等。这个脚本只留最后几千行，原来的整份改名留在旁边，不直接删。

```powershell
python trim_log.py app.log
python trim_log.py app.log --lines 2000 --apply
```

不加 `--apply` 只告诉你有多少行、会改成什么名字。旁边如果已经有 `app.log.full`，会停下，避免盖住上一份完整日志。

行数没超过上限时什么都不做。

## 许可

MIT
