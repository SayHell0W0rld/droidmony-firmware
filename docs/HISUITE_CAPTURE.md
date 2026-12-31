# HiSuite 抓包：从「检查更新」里拿 filelist.xml

## 要什么

- Windows + HiSuite（旧版 11.0.0.1 查不到新机，去华为官网装最新版 17.x）
- Python 3 + `pip install frida-tools`
- 管理员权限的 PowerShell

## 跑

```powershell
powershell -ExecutionPolicy Bypass -File scripts\hisuite_capture.ps1
```

脚本会自己提权重开，杀掉正在跑的 HiSuite，然后执行：

```text
frida -f "C:\Program Files (x86)\HiSuite\HiSuite.exe" -l tools_hook_ssl.js -o capture_hisuite.log
```

HiSuite 不在默认路径就加参数：`-HiSuite "D:\...\HiSuite.exe"`。

1. 在 HiSuite 里进「系统更新」→「检查更新」
2. 等日志里出现 `update.dbankcdn.com` / `filelist.xml`
3. 从日志里把链接捞出来：

```powershell
python scripts\parse_capture.py capture_hisuite.log
```

4. 按 `firmware.json` 的字段把新链接加进去，跑 `python scripts\verify.py` 和 `python scripts\build_tables.py`
5. 或者直接开 issue（New issue → 提交固件直链），CI 会自动校验

## 为什么不用系统代理

HiSuite 的 `httpcomponent.dll` 用内嵌的 OpenSSL 和自带 CA，不走系统证书库，Fiddler / mitmproxy 这类系统代理看不到 TLS 明文。所以直接在进程里 hook `SSL_read` / `SSL_write`。

`tools_hook_ssl.js` 里还 hook 了 `SSL_CTX_set_verify`，会打一行 `mode=`，用来确认它没在校验系统证书。

## 注意

- `libssl-3.dll` 是延迟加载的，脚本每 500 ms 找一次
- Frida 17 去掉了 `--no-pause`，`Module.prototype.findExportByName` 也没了；脚本对两种 API 都做了回退
- 日志默认写仓库根目录的 `capture_hisuite.log`（已在 `.gitignore` 里）
- 只收 HarmonyOS NEXT（5.0 起）的包