# Droidmony 固件直链（HarmonyOS NEXT）

华为 HarmonyOS NEXT 官方固件直链，给 Droidmony 建容器用。只收 5.0 起的 NEXT 线：12 个机型、28 条链接（14 个完整包、7 个 cust、7 个 preload），每条都过 HTTP Range 校验。固件本体不在仓库里。

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-blue.svg)](LICENSE)
[![links](https://img.shields.io/badge/links-28%20verified-brightgreen.svg)](firmware.json)
[![for Droidmony](https://img.shields.io/badge/for-Droidmony-purple.svg)](https://github.com/NarYuki/Droidmony)

## 目录

- [机型](#机型)
- [怎么用](#怎么用)
- [数据文件](#数据文件)
- [链接格式](#链接格式)
- [校验](#校验)
- [采集步骤](#采集步骤)
- [提交固件 URL](#提交固件-url)
- [来源与致谢](#来源与致谢)
- [License](#license)

## 机型

<!-- DEVICES:BEGIN -->
| 机型 | 型号代码 | 系统 | 版本 | 大小 | 来源 | 直链 |
|:--|:--|:--|:--|--:|:--|:--|
| Mate 90 Pro Max | `CMM-AL00` | HarmonyOS 7.0 | 7.0.0.111(SP12) | 15.4 GB | 酷安 | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/HiFIVW-6TU6JZGG40o7Yhw/full/update_full_base.zip) |
| Mate X7 | `DEL-AL10` | HarmonyOS 7.0 | 7.0.0.130(SP6) | 15.6 GB | [Droidmony PR #134](https://github.com/NarYuki/Droidmony/pull/134) · [hisweet #18](https://hisweet.pro/rom.php?id=18) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/45/v3/np2msPOIRNaYir9iaWJM6A/full/update_full_base.zip) |
| Mate X7 典藏版 | `DEL-AL20` | HarmonyOS 7.0 | 7.0.0.111(SP12) | 15.4 GB | 酷安 | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/90/v3/revbgQvIT7eP4ZiKzRgq5Q/full/update_full_base.zip) |
| MateBook Pro | `HAD-W24` | HarmonyOS 7.0 | 7.0.0.130(SP9) | 12.6 GB | 酷安 | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/3e/v3/bcvgNVr4SCy6skxeUUOaYw/full/update_full_base.zip) |
| MateBook Pro | `HAD-W24` | HarmonyOS 7.0 | 7.0.0.105(SP10) | 12.0 GB | [Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b3/v3/1T3Rl5lJSrmu4ysms3HOZw/full/update_full_base.zip) |
| MatePad Air 2026 | `WKI-W10;WKI-W10G` | HarmonyOS 7.0 | 7.0.0.130(SP12) | 9.8 GB | [Droidmony PR #133](https://github.com/NarYuki/Droidmony/pull/133) · [hisweet #24](https://hisweet.pro/rom.php?id=24) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/22/v3/rhUs9CwYR0GsTP1D4ryFIg/full/update_full_base.zip) |
| Nova 13 Pro | `MIS-AL00` | HarmonyOS 7.0 | 7.0.0.111(SP16) | 6.7 GB | [hisweet #595](https://hisweet.pro/rom.php?id=595) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/18/v3/yCBs4eb9Qpy0rDyhcbT1_A/full/update_full_base.zip) |
| OSTA O1 Pro | `ACO-AL00` | HarmonyOS 7.0 | 7.0.0.136(SP6) | 18.0 GB | 酷安 | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d6/v3/OFZCn9fAQQ-k4MamvNoATw/full/update_full_base.zip) |
| Pura 70 Pro / Pro+ | `HBN-AL00;HBN-AL10;HBN-AL80` | HarmonyOS 7.0 | 7.0.0.130(SP6) | 7.1 GB | [Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/58/v3/i9vidU6KR1WWqSBqAhrgtw/full/update_full_base.zip) |
| Pura 70 Pro / Pro+ | `HBN-AL00;HBN-AL10;HBN-AL80` | HarmonyOS 7.0 | 7.0.0.107(SP8) | 7.1 GB | [Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/6e/v3/v8JuxUb2TBejup8P2vgrrQ/full/update_full_base.zip) |
| Pura 80 Pro | `LMR-AL00` | HarmonyOS 7.0 | 7.0.0.130(SP25) | 14.0 GB | [hisweet #5](https://hisweet.pro/rom.php?id=5) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2/v3/QpH9fa6MRgKrmoNrMef9Tg/full/update_full_base.zip) |
| Pura 90 Pro Max | `SCA-AL00` | HarmonyOS 6.1 | 6.1.0.117(SP3) | 14.6 GB | [hisweet #10](https://hisweet.pro/rom.php?id=10) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/67/v3/1rN-c0EhT5iylwWhC7-wkw/full/update_full_base.zip) |
| Pura 70 | `ADY-AL10` | HarmonyOS 5.1 | 5.1.0.128(SP5) | 5.7 GB | [hmos2sweet](https://github.com/tsryzenstech/hmos2sweet/blob/main/lib/fetchfw_catalog.json) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c9/v3/fm2MH0XMR0m9EpxI0L2Zww/full/update_full_base.zip) |
| Pura 80 Ultra | `LMU-AL10` | HarmonyOS 5.1 | 5.1.0.238(SP11) | 12.2 GB | [hisweet #21](https://hisweet.pro/rom.php?id=21) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f3/v3/ClzQwn5UTjeI3rGOq2LNOg/full/update_full_base.zip) |
<!-- DEVICES:END -->

表里是 `full_base`，建容器用的完整包。同一机型的 `full_cust` / `full_preload` 在 [FIRMWARE_TABLE.md](FIRMWARE_TABLE.md) 对应小节里。

<!-- STATS:BEGIN -->
28 条直链 · 12 个机型 · full_base 14 / full_cust 7 / full_preload 7 · 来源：hisweet.pro 20、酷安 4、Droidmony 5、hmos2sweet 1
<!-- STATS:END -->

## 怎么用

1. 在上面的[机型](#机型)表里找到机型，复制 `update_full_base.zip` 的链接
2. Droidmony → 新建容器 → 固件选 **使用其他网址** → 粘贴
3. 等下载、解包

- Droidmony 只接受 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com` 的地址
- 建容器只要 `update_full_base.zip`；`full_cust` / `full_preload` 是可选的
- Droidmony 内置的「从 HUAWEI 下载」目前有 4 个机型：Pura 70 Pro+、Mate X7、MateBook Pro、MatePad Air（`shared/src/jvmMain/kotlin/Firmware.kt` 的 `offers`）。别的机型用这里的地址
- 这里只管固件地址。某台手机能不能跑 Droidmony 看[主仓库](https://github.com/NarYuki/Droidmony)

## 数据文件

| 文件 | 内容 |
|---|---|
| [`firmware.json`](firmware.json) | 28 条，结构化 |
| [`FIRMWARE_TABLE.md`](FIRMWARE_TABLE.md) | 全量表：按机型分节，含 cust / preload |
| [`data/device_models.json`](data/device_models.json) | 79 个近期机型的代码 → 名称，采集目标清单（来自 FirmwareFetcher） |

`firmware.json` 里一条：

```json
{
  "brand": "huawei",
  "model": "CMM-AL00",
  "name": "Mate 90 Pro Max",
  "version": "7.0.0.111(SP12)",
  "package_type": "full_base",
  "url": "https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/HiFIVW-6TU6JZGG40o7Yhw/full/update_full_base.zip",
  "source": "酷安",
  "captured_at": "2026-12-31",
  "expires_at": null,
  "size": 15397490583,
  "sha256": null,
  "etag": "\"9ff7cc39f18005f6e9771357faec8e2e-147\"",
  "verified_version": "CMM-LGRP3-CHN 207.0.0.111(SP12)"
}
```

| 字段 | 说明 |
|---|---|
| `model` | 型号代码，多个用 `;` 隔开 |
| `name` | 机型名 |
| `version` | 系统版本，如 `7.0.0.111(SP12)` |
| `package_type` | `full_base` / `full_cust` / `full_preload` |
| `url` | 官方 CDN 直链 |
| `source` | 来源，写法见[来源与致谢](#来源与致谢) |
| `size` / `etag` | CDN 返回的大小和 ETag |
| `verified_version` | 包内 `VERSION.mbn` 的原串 |
| `captured_at` | 采集日期 |
| `sha256` / `expires_at` | 还没填，留空 |

## 链接格式

```text
https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/{xx}/v3/{token}/full/{file}
```

| 段 | 说明 |
|---|---|
| `pub_13` | 发布根路径 |
| `HWHOTA_hota_900_9` | NEXT 包的固件族，目前 28 条都在这一族 |
| `{xx}` | 2 位十六进制分桶，跟机型无关 |
| `{token}` | 22 位 base64url，约 128 bit；不能枚举，也不能从一个 token 推另一个 |
| `{file}` | `update_full_base.zip` / `update_full_cust_*.zip` / `update_full_preload_*.zip` |

同目录有 `filelist.xml`（28/28 实测存在），里面有 `<files>` 的 `sha256`、`size`，还有 `<vendorInfo>`、`<cloudRomInfo>`、`<osCompatibleVersion>`。`update_package_info.zip` 只有部分包有。

拿到一条 `update_full_base.zip`，同目录的 `filelist.xml` 直接能访问，不用猜。字段细节见 [docs/URL_ANALYSIS.md](docs/URL_ANALYSIS.md)。

## 校验

`scripts/verify.py` 只发 HTTP Range，不下载固件：

```powershell
python scripts\verify.py                       # 全部 28 条
python scripts\verify.py --limit 3             # 只看前 3 条
python scripts\verify.py --url "https://..."   # 单条
```

流程：

1. `Range: bytes=0-0` → 看 206、`Content-Range`（总大小）、`ETag`、`X-CCDN-Expires`
2. `Range: bytes=-1048576` → 读 ZIP 尾部 1 MiB，找 EOCD（`PK\x05\x06`），解中央目录，找 `packageinfo.mbn`、`VERSION.mbn`
3. 按中央目录里的偏移读 local header 和压缩体，`zlib` 解压
4. `packageinfo.mbn` 里取 `deviceModel=`、`versionCode=`，跟 `model` 对一遍
5. `VERSION.mbn` 形如 `HBN-LGRP1-CHN 207.0.0.130(SP6)`

versionCode 换算：`207.0.0.136(SP6)` → HarmonyOS 7.0.0.136(SP6)，`206.1.0.117(SP3)` → 6.1.0.117(SP3)，`205.1.0.238(SP11)` → 5.1.0.238(SP11)。规则是 `20x.y.z.w` → `(x-200).y.z.w`，`10x.y.z.w` → `(x-100).y.z.w`。

`.github/workflows/verify.yml` 每天 16:00 UTC 跑一次 `verify.py`，并检查 `FIRMWARE_TABLE.md` 和 README 里的表和 `firmware.json` 是否同步。

## 采集步骤

新链接有三条来路。日常用第 1 条，新机、新版本用第 2 条。

### 1. hisweet.pro 索引（批量）

```powershell
python scripts\harvest_hisweet.py
```

脚本按顺序做这些事：

1. 抓 `https://hisweet.pro/roms.php?page=1..26`，收集页面里的 `rom.php?id=N`（每页 50 条，不足 50 就停）
2. 8 个线程抓每个 `rom.php?id=N`
3. 解析 `<div class="package">`：`<h3>` 是包类型、`<code>` 是版本串、`href` 是 dbankcdn 链接
4. 每条链接做 HTTP Range 校验：`bytes=0-0` 看 206 和大小，再读 ZIP 尾部 1 MiB 取 `VERSION.mbn`
5. 结果写到 `work/hisweet_harvest.json`
6. 没见过的 URL 并进 `firmware.json`，`source` 记 `hisweet.pro/rom.php?id=N`；只并 HarmonyOS NEXT（5.0 起）的包

采完再跑：

```powershell
python scripts\verify.py
python scripts\build_tables.py
```

### 2. HiSuite 抓包（新机、新版本）

HiSuite 的 `httpcomponent.dll` 用内嵌 OpenSSL，不走系统证书库，系统代理看不到明文。用 Frida hook `libssl-3.dll` 的 `SSL_read` / `SSL_write`：

```powershell
pip install frida-tools
powershell -ExecutionPolicy Bypass -File scripts\hisuite_capture.ps1
```

1. 脚本提权、杀掉旧 HiSuite，用 `tools_hook_ssl.js` 起 HiSuite，日志写 `capture_hisuite.log`
2. 在 HiSuite 里点「系统更新」→「检查更新」
3. 从日志里捞链接：`python scripts\parse_capture.py capture_hisuite.log`
4. 按 `firmware.json` 的字段把新链接补进去，跑 `verify.py` 和 `build_tables.py`

细节见 [docs/HISUITE_CAPTURE.md](docs/HISUITE_CAPTURE.md)。

### 3. query.hicloud.com VersionCheck

要设备证书 + key attestation，门槛高；参考 [ljlVink/FirmwareFetcher](https://github.com/ljlVink/FirmwareFetcher)。见 [docs/COLLECT.md](docs/COLLECT.md)。

### 采完检查

- 只收 HarmonyOS NEXT（5.0 起）：`version` 解析出来是 HarmonyOS 5.x / 6.x / 7.x；EMUI、HarmonyOS 4 及以下不要
- 域名是 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`
- `python scripts\verify.py` 全过再提交

## 提交固件 URL

有新的直链，直接开 issue：**New issue → 提交固件直链**（[.github/ISSUE_TEMPLATE/firmware.yml](.github/ISSUE_TEMPLATE/firmware.yml)），按表单填：

| 字段 | 填什么 | 例子 |
|---|---|---|
| 机型名 | 营销名 | Pura 70 Pro+ |
| 型号代码 | 「设置 → 关于手机」里的型号，或包里的 `deviceModel` | HBN-AL10 |
| 版本 | 系统版本 | 7.0.0.130(SP6) |
| 包类型 | `full_base`（建容器必须）/ `full_cust` / `full_preload` | full_base |
| 固件直链 | 完整 URL，一条一行 | `https://update.dbankcdn.com/...` |
| 来源 | 从哪看到的，能给链接就给 | `https://hisweet.pro/rom.php?id=18` |

- 只收 HarmonyOS NEXT（5.0 起）的包
- 链接域名要是 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`
- 版本号、包类型不确定也行，贴 URL 和机型就够，校验由 CI 做
- 想自己先验：`python scripts\verify.py --url "https://..."`

## 来源与致谢

| 来源 | 条数 | 说明 |
|---|---:|---|
| [hisweet.pro](https://hisweet.pro) | 20 | 公开固件索引，每条带 `rom.php?id=N` 索引页；`scripts/harvest_hisweet.py` 采的 |
| 酷安 | 4 | 仓库作者在酷安找到的直链 |
| [NarYuki/Droidmony](https://github.com/NarYuki/Droidmony) | 5 | `Firmware.kt` 内置 offers，PR [#133](https://github.com/NarYuki/Droidmony/pull/133) / [#134](https://github.com/NarYuki/Droidmony/pull/134) |
| [tsryzenstech/hmos2sweet](https://github.com/tsryzenstech/hmos2sweet) | 1 | `lib/fetchfw_catalog.json` |

20 + 4 + 5 + 1 = 30，其中 2 条在 hisweet 和 Droidmony PR 里都能对上，两边都记；去重后 28 条。

每条记录的 `source` 都指到具体页面。hisweet 的 20 个 `rom.php?id` 逐条回查过，URL 确实在对应页面上。

## License

数据 [CC BY 4.0](LICENSE)。固件是华为的；本仓库不托管、不镜像、不破解。跟华为、Droidmony 都没有官方关系。