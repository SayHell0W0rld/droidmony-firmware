# 采集步骤

只收 HarmonyOS NEXT（5.0 起）的包。每条新链接最后都要过 `scripts/verify.py`。

## 0. 环境

- Python 3.9+，只用标准库
- HiSuite 抓包另需：Windows、HiSuite、`pip install frida-tools`

## 1. hisweet.pro 索引（批量）

```powershell
python scripts\harvest_hisweet.py
```

脚本的执行顺序：

1. 抓 `https://hisweet.pro/roms.php?page=1..26`，收集 `rom.php?id=N`。每页 50 条，抓到不足 50 条为止（目前 1274 个 id）
2. 8 个线程抓每个 `rom.php?id=N`
3. 解析 `<div class="package">`：`<h3>` 包类型（Base / Cust / Preload）、`<code>` 版本串、`href` 里的 `dbankcdn` 链接；没有 package 块的页面退回读 `"downloadUrl":"..."`
4. 每条链接做 HTTP Range 校验：`Range: bytes=0-0` 看 206 和总大小，再 `Range: bytes=-1048576` 读 ZIP 尾部 1 MiB，取 `packageinfo.mbn` 和 `VERSION.mbn`
5. 校验通过的包写 `work/hisweet_harvest.json`
6. 合并进 `firmware.json`：只加没见过的 URL，只加 HarmonyOS NEXT（`version` 解析出来是 HarmonyOS 5.x / 6.x / 7.x），`source` 记 `hisweet.pro/rom.php?id=N`

采完再跑：

```powershell
python scripts\verify.py
python scripts\build_tables.py
```

## 2. HiSuite 抓包（新机、新版本）

HiSuite 的 `httpcomponent.dll` 用内嵌 OpenSSL 和自带 CA，不读系统证书库：系统代理抓不到，装根证书也没用。所以直接在进程里 hook `libssl-3.dll` 的 `SSL_read` / `SSL_write`（`_ex` 版本也 hook），把明文写进日志。

- hook：`tools_hook_ssl.js`
- 启动：`scripts/hisuite_capture.ps1`（自己提权，杀旧进程，起 Frida）
- 步骤：[HISUITE_CAPTURE.md](HISUITE_CAPTURE.md)

日志里筛 `update.dbankcdn.com` 和 `filelist.xml`，目录形如：

```text
https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/<xx>/v3/<token>/full/filelist.xml
```

`filelist.xml` 的 `<files>` 里有 `<spath>`（文件名）、`<size>`、`<sha256>`；完整 URL = filelist 所在目录 + `/` + `<spath>`。

## 3. query.hicloud.com VersionCheck

参考 [ljlVink/FirmwareFetcher](https://github.com/ljlVink/FirmwareFetcher)：

- 端点 `https://query.hicloud.com/BL/v1/VersionCheck`
- 要 `HUAWEI_DEVICE_ID`、`HUAWEI_DEV_CERT`、`HUAWEI_KEY_ATT`（Honor 另有一套）
- 提交 `dev`、`base`、`cust`、`preload`、`vendorCountry`、`updateAction`（upgrade / recovery / rollback），从返回里取包 URL
- FirmwareFetcher 每天 16:00 UTC 刷一遍，用 HTTP Range 读 `VERSION.mbn` 校验

这些凭据不是公开通用凭据，得自己从真机上拿。

## 4. Firm Finder v2 的 firmwards.hash

`scripts/decode_firmwards.py`：`firmwards.hash` 是 3 个字符一组、6 bit 一个码的 LZW，解出来能搜到 `http(s)://...dbankcdn...` 链接。没接进主库，留作工具。

## 链接会过期

CDN 响应头 `X-CCDN-Expires` 是剩余秒数，实测约 50–60 天。`scripts/verify.py` 会把每条链接的 `Expires=` 打出来；过期了就重新采。