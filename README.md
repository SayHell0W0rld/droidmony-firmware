# Droidmony 固件直链

Droidmony 建容器要下载华为官方固件包（`update_full_base.zip`）。这个仓库把 HarmonyOS NEXT 的固件直链按机型整理出来，附上版本、大小和来源，方便直接复制到 Droidmony 里用。

固件文件本身不在仓库里，只存链接和元数据。每条链接只做过 HTTP Range 校验，不是完整下载验证，见[免责声明](#免责声明)。

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-blue.svg)](LICENSE)
[![links](https://img.shields.io/badge/links-66%20range--checked-brightgreen.svg)](firmware.json)
[![for Droidmony](https://img.shields.io/badge/for-Droidmony-purple.svg)](https://github.com/NarYuki/Droidmony)

## 目录

- [机型](#机型)
- [怎么用](#怎么用)
- [数据文件](#数据文件)
- [链接格式](#链接格式)
- [采集步骤](#采集步骤)
- [提交固件](#提交固件)
- [来源与致谢](#来源与致谢)
- [免责声明](#免责声明)
- [License](#license)

## 机型

<!-- DEVICES:BEGIN -->
| 机型 | 型号代码 | 版本 | 大小 | 来源 | 直链 |
|:--|:--|:--|--:|:--|:--|
| Mate 90 Pro Max | `CMM-AL00` | 7.0.0.111(SP12) | 15.4 GB | [酷安 #74628929](https://coolapk.com/feed/74628929) · [酷安 #75873479](https://coolapk.com/feed/75873479) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/HiFIVW-6TU6JZGG40o7Yhw/full/update_full_base.zip) |
| Mate X7 | `DEL-AL10` | 7.0.0.130(SP6) | 15.6 GB | [Droidmony PR #134](https://github.com/NarYuki/Droidmony/pull/134) · [hisweet #18](https://hisweet.pro/rom.php?id=18) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/45/v3/np2msPOIRNaYir9iaWJM6A/full/update_full_base.zip) |
| Mate X7 典藏版 | `DEL-AL20` | 7.0.0.111(SP12) | 15.4 GB | 酷安 | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/90/v3/revbgQvIT7eP4ZiKzRgq5Q/full/update_full_base.zip) |
| Mate X8 | `SKY-AL00` | 7.0.0.130(SP13) | 16.2 GB | [酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/6c/v3/Zuwxs4IKQxG-TD4HNe3Srw/full/update_full_base.zip) |
| Mate XT 2 非凡大师 | `LAP-AL10` | 7.0.0.130(SP10) | 17.9 GB | [酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/OkY-FlGTQJu47jxibiNASg/full/update_full_base.zip) |
| Mate XT 非凡大师 | `GRL-AL10;GRL-AL10D` | 7.0.0.111(SP12) | 7.4 GB | [酷安 #74812854](https://coolapk.com/feed/74812854) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/88/v3/LoZaJ2doSe-L0TxSNK_QEQ/full/update_full_base.zip) |
| MateBook Fold 非凡大师 | `SLM-W32` | 7.0.0.130(SP9) | 15.8 GB | [酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/51/v3/yDWD5pIHSvO3truxTsLADg/full/update_full_base.zip) |
| MatePad Air 2026 | `WKI-W10;WKI-W10G` | 7.0.0.130(SP12) | 9.8 GB | [Droidmony PR #133](https://github.com/NarYuki/Droidmony/pull/133) · [hisweet #24](https://hisweet.pro/rom.php?id=24) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/22/v3/rhUs9CwYR0GsTP1D4ryFIg/full/update_full_base.zip) |
| MatePad Pro Max | `GEM-W00` | 7.0.0.130(SP9) | 16.6 GB | [酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/1/v3/M8lxU-f9RDCTOhDvCmmVsQ/full/update_full_base.zip) |
| Nova 13 Pro | `MIS-AL00` | 7.0.0.111(SP16) | 6.7 GB | [hisweet #595](https://hisweet.pro/rom.php?id=595) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/18/v3/yCBs4eb9Qpy0rDyhcbT1_A/full/update_full_base.zip) |
| OSTA O1 Pro | `ACO-AL00` | 7.0.0.136(SP6) | 18.0 GB | 酷安 | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d6/v3/OFZCn9fAQQ-k4MamvNoATw/full/update_full_base.zip) |
| Pura 80 Pro | `LMR-AL00` | 7.0.0.130(SP25) | 14.0 GB | [hisweet #5](https://hisweet.pro/rom.php?id=5) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2/v3/QpH9fa6MRgKrmoNrMef9Tg/full/update_full_base.zip) |
| MateBook Pro | `HAD-W24` | 7.0.0.130(SP9)<br>7.0.0.111(SP7)<br>7.0.0.107(SP7)<br>7.0.0.105(SP10)<br>6.1.0.130(SP15) | 12.6 GB<br>12.4 GB<br>11.8 GB<br>12.0 GB<br>12.2 GB | [酷安 #75436055](https://coolapk.com/feed/75436055)<br>[酷安 #74628929](https://coolapk.com/feed/74628929)<br>[hu60 #107572](https://hu60.cn/q.php/bbs.topic.107572.html)<br>[Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt)<br>[hu60 #107430](https://hu60.cn/q.php/bbs.topic.107430.html) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/3e/v3/bcvgNVr4SCy6skxeUUOaYw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f3/v3/LNRLg8OxS8GSQ-vHXFRU4A/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/43/v3/7iUm9qRlQgm4LTz5ut812A/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b3/v3/1T3Rl5lJSrmu4ysms3HOZw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b9/v3/gXTGT8ZnSTaomonFYoETrA/full/update_full_base.zip) |
| MatePad Pro 11 2024 | `XYAO-W00` | 7.0.0.111(SP8)<br>6.1.0.117(SP6) | 7.0 GB<br>7.0 GB | [酷安 #74834333](https://coolapk.com/feed/74834333)<br>[酷安 #74812854](https://coolapk.com/feed/74812854) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f4/v3/Ehy6KKWOTem3nfNtevAs-Q/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/0b/v3/LZFdGS59R8206brlHm2RGg/full/update_full_base.zip) |
| Pura 90 Pro Max | `SCA-AL00` | 6.1.0.117(SP3) | 14.6 GB | [hisweet #10](https://hisweet.pro/rom.php?id=10) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/67/v3/1rN-c0EhT5iylwWhC7-wkw/full/update_full_base.zip) |
| Pura 70 Pro / Pro+ | `HBN-AL00;HBN-AL10;HBN-AL80` | 7.0.0.130(SP6)<br>7.0.0.107(SP8)<br>6.0.0.107(SP2) | 7.1 GB<br>7.1 GB<br>6.7 GB | [Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt)<br>[Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt) · [酷安 #75877568](https://coolapk.com/feed/75877568)<br>[hu60 #107054](https://hu60.cn/q.php/bbs.topic.107054.html) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/58/v3/i9vidU6KR1WWqSBqAhrgtw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/6e/v3/v8JuxUb2TBejup8P2vgrrQ/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/n1kbIStWSjqJxClvUqL6vQ/full/update_full_base.zip) |
| Pura 70 | `ADY-AL10` | 5.1.0.128(SP5) | 5.7 GB | [hmos2sweet](https://github.com/tsryzenstech/hmos2sweet/blob/main/lib/fetchfw_catalog.json) · [酷安 #66374986](https://coolapk.com/feed/66374986) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c9/v3/fm2MH0XMR0m9EpxI0L2Zww/full/update_full_base.zip) |
| Pura 80 Ultra | `LMU-AL10` | 5.1.0.238(SP11) | 12.2 GB | [hisweet #21](https://hisweet.pro/rom.php?id=21) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f3/v3/ClzQwn5UTjeI3rGOq2LNOg/full/update_full_base.zip) |
<!-- DEVICES:END -->

表里是 `full_base`，建容器用的完整包。同一机型的 `full_cust`、`full_preload` 在 [FIRMWARE_TABLE.md](FIRMWARE_TABLE.md) 对应小节里。

<!-- STATS:BEGIN -->
66 条直链 · 18 个机型 · full_base 25 / full_cust 21 / full_preload 20
<!-- STATS:END -->

## 怎么用

1. 在[机型](#机型)表里找到机型，复制 `update_full_base.zip` 的链接
2. Droidmony → 新建容器 → 固件选 **使用其他网址** → 粘贴
3. 等下载、解包

Droidmony 只接受 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com` 的地址。建容器只需要 `update_full_base.zip`，`full_cust` 和 `full_preload` 可选。

Droidmony v0.2.0 内置的「从 HUAWEI 下载」只有 Pura 70 Pro+ 和 MateBook Pro 两个机型；Mate X7、MatePad Air 的 offer 还在 main 分支上，没发版。其他机型走这里的链接。

手机能不能跑 Droidmony 看[主仓库](https://github.com/NarYuki/Droidmony)，这里只负责给固件地址。

## 数据文件

| 文件 | 内容 |
|---|---|
| [`firmware.json`](firmware.json) | 66 条，结构化 |
| [`FIRMWARE_TABLE.md`](FIRMWARE_TABLE.md) | 全量表：按机型分节，含 cust / preload |
| [`data/device_models.json`](data/device_models.json) | 79 个近期机型的代码 → 名称，采集目标清单（来自 FirmwareFetcher） |

### 数据结构

```json
{
  "brand": "huawei",
  "model": "CMM-AL00",
  "name": "Mate 90 Pro Max",
  "version": "7.0.0.111(SP12)",
  "package_type": "full_base",
  "url": "https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/HiFIVW-6TU6JZGG40o7Yhw/full/update_full_base.zip",
  "source": "coolapk.com/feed/74628929",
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
| `version` | 系统版本；cust / preload 填的是包自己的版本 |
| `package_type` | `full_base` / `full_cust` / `full_preload` |
| `url` | 官方 CDN 直链 |
| `source` | 来源，见[来源与致谢](#来源与致谢) |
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
| `HWHOTA_hota_900_9` | HarmonyOS NEXT 的固件族 |
| `{xx}` | 2 位十六进制分桶，跟机型无关 |
| `{token}` | 22 位 base64url，约 128 bit，枚举不出来 |
| `{file}` | `update_full_base.zip` / `update_full_cust_*.zip` / `update_full_preload_*.zip` |

同一目录下还有 `filelist.xml`，里面有包名、`sha256`、`size`，以及 `<vendorInfo>`、`<cloudRomInfo>`、`<osCompatibleVersion>` 这些字段。66 条链接的 `filelist.xml` 都实测存在。

更多字段见 [docs/URL_ANALYSIS.md](docs/URL_ANALYSIS.md)。

## 采集步骤

新机、新版本的直链，用你自己的华为设备抓。维护者的批量索引已经跑过，不需要再提交索引页。

需要：Windows、HiSuite（华为官网最新版）、`pip install frida-tools`、管理员 PowerShell。

1. 起 HiSuite 抓包：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\hisuite_capture.ps1
```

脚本会提权、关掉正在跑的 HiSuite，用 Frida 加载 `tools_hook_ssl.js` 再启动 HiSuite，日志写到 `capture_hisuite.log`。HiSuite 的 `httpcomponent.dll` 用的是内嵌 OpenSSL，不读系统证书库，所以系统代理看不到明文，只能在进程里 hook `SSL_read` / `SSL_write`。

2. 在 HiSuite 里点「系统更新」→「检查更新」。

3. 从日志里挑出链接：

```powershell
python scripts\parse_capture.py capture_hisuite.log
```

会打印 `update.dbankcdn.com` 的链接。要的是 `update_full_base.zip`；同版本的 `update_full_cust_*.zip`、`update_full_preload_*.zip` 也可以一起贴上。

4. 提交前可以自己先验一条：

```powershell
python scripts\verify.py --url "https://..."
```

脚本只发 HTTP Range，不下载固件：看 206、读 ZIP 尾部的 `VERSION.mbn` 和 `packageinfo.mbn`，把 `deviceModel`、`versionCode` 打出来。

详细步骤见 [docs/HISUITE_CAPTURE.md](docs/HISUITE_CAPTURE.md)。

## 提交固件

开 issue：**New issue → 提交固件直链**，按表单填：

| 字段 | 填什么 | 例子 |
|---|---|---|
| 型号代码 | 「设置 → 关于手机 → 型号」，或包里的 `deviceModel` | HBN-AL10 |
| 机型名 | 营销名 | Pura 70 Pro+ |
| 版本 | 系统版本；不确定可以不填 | 7.0.0.130(SP6) |
| 包类型 | `full_base` / `full_cust` / `full_preload` / 不确定 | full_base |
| 固件直链 | 完整 URL，一条一行 | `https://update.dbankcdn.com/...` |
| 来源 | 从哪看到的，能给链接就给 | `https://hu60.cn/q.php/bbs.topic.107703.html` |

只收 HarmonyOS NEXT（5.0 起）的包，域名要属于 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`。版本号、包类型不确定也行，贴 URL 和机型就够。

提交后 GitHub Actions 会自动跑 `scripts/verify_issue.py`，把 issue 里的链接逐条校验，结果回帖在下面。校验通过的由维护者合进 `firmware.json`。

## 来源与致谢

| 来源 | 条数 | 说明 |
|---|---:|---|
| [hisweet.pro](https://hisweet.pro) | 20 | 公开固件索引，每条带 `rom.php?id=N` 索引页 |
| [酷安](https://www.coolapk.com) | 34 | 酷安用户分享的固件帖（附帖子链接）；2 条原帖未记 |
| [NarYuki/Droidmony](https://github.com/NarYuki/Droidmony) | 5 | `Firmware.kt` 内置 offers，PR [#133](https://github.com/NarYuki/Droidmony/pull/133) / [#134](https://github.com/NarYuki/Droidmony/pull/134) |
| [tsryzenstech/hmos2sweet](https://github.com/tsryzenstech/hmos2sweet) | 1 | `lib/fetchfw_catalog.json` |
| [hu60.cn](https://hu60.cn/q.php/bbs.forum.209.html) | 12 | 虎绿林论坛用户 老虎会游泳 分享的固件帖，逐帖核对 |

一条链接可能出现在几个来源里，`source` 字段会都记上，用 `; ` 隔开（例：`NarYuki/Droidmony PR #134; hisweet.pro/rom.php?id=18`）。

## 免责声明

- 这里只整理华为 CDN 上的公开直链，不托管、不镜像、不破解固件，和华为、Droidmony 都没有官方关系。
- 每条链接只做过 HTTP Range 校验：能返回 206，能读出包里的 `VERSION.mbn` / `packageinfo.mbn`，`deviceModel` 与机型代码对得上，同目录的 `filelist.xml` 存在。没有逐条完整下载，没有逐个核对 `sha256`，也没有在真机上刷过。链接能不能下完、包能不能解、刷完能不能开机，都不保证。
- 固件版权归华为。刷机有风险，数据丢失、设备变砖、保修失效之类后果自负；刷之前先备份。

## License

数据 [CC BY 4.0](LICENSE)。固件是华为的；本仓库不托管、不镜像、不破解。跟华为、Droidmony 都没有官方关系。