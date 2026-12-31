# Droidmony firmware links

Droidmony needs a Huawei firmware package (`update_full_base.zip`) to create a container. This repository lists HarmonyOS NEXT firmware links by device model, with version, size and source, so you can copy one straight into Droidmony.

The firmware files are not stored here; only links and metadata. Each link was only checked with HTTP Range, not downloaded in full — see [Disclaimer](#disclaimer).

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-blue.svg)](LICENSE)
[![links](https://img.shields.io/badge/links-66%20range--checked-brightgreen.svg)](firmware.json)
[![for Droidmony](https://img.shields.io/badge/for-Droidmony-purple.svg)](https://github.com/NarYuki/Droidmony)

## Contents

- [Models](#models)
- [How to use](#how-to-use)
- [Data files](#data-files)
- [URL layout](#url-layout)
- [Collecting a link](#collecting-a-link)
- [Submitting a link](#submitting-a-link)
- [Sources and credits](#sources-and-credits)
- [Disclaimer](#disclaimer)
- [License](#license)

## Models

<!-- DEVICES:BEGIN -->
| Model | Code | Version | Size | Source | Link |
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

The table lists `full_base`, the full package a container needs. `full_cust` and `full_preload` for the same model are in the matching section of [FIRMWARE_TABLE.md](FIRMWARE_TABLE.md).

<!-- STATS:BEGIN -->
66 links · 18 models · full_base 25 / full_cust 21 / full_preload 20
<!-- STATS:END -->

## How to use

1. Find your model in the [table](#models) above and copy the `update_full_base.zip` link
2. Droidmony → new container → firmware → **Another address** → paste
3. Wait for the download and unpack

Droidmony only accepts addresses on `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`. A container only needs `update_full_base.zip`; `full_cust` and `full_preload` are optional.

Droidmony v0.2.0's built-in "Download from HUAWEI" has two models: Pura 70 Pro+ and MateBook Pro. The Mate X7 and MatePad Air offers are on main only and not in a release yet. Everything else uses the links here.

Whether a phone can run Droidmony is up to [the main repository](https://github.com/NarYuki/Droidmony). This repository only provides firmware addresses.

## Data files

| File | What |
|---|---|
| [`firmware.json`](firmware.json) | all 66 links, structured |
| [`FIRMWARE_TABLE.md`](FIRMWARE_TABLE.md) | full table: one section per model, cust / preload included |
| [`data/device_models.json`](data/device_models.json) | 79 recent models, code → name (harvest target list, from FirmwareFetcher) |

### Data structure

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

| Field | Meaning |
|---|---|
| `model` | model code; several codes are separated by `;` |
| `name` | marketing name |
| `version` | OS version; for cust / preload it is the package's own version |
| `package_type` | `full_base` / `full_cust` / `full_preload` |
| `url` | official CDN direct link |
| `source` | where it came from, see [Sources and credits](#sources-and-credits) |
| `size` / `etag` | from the CDN response |
| `verified_version` | raw `VERSION.mbn` string from inside the package |
| `captured_at` | capture date |
| `sha256` / `expires_at` | not filled yet |

## URL layout

```text
https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/{xx}/v3/{token}/full/{file}
```

| Part | Meaning |
|---|---|
| `pub_13` | release root |
| `HWHOTA_hota_900_9` | the HarmonyOS NEXT package family |
| `{xx}` | 2-digit hex bucket, unrelated to the model |
| `{token}` | 22-char base64url, about 128 bit, not enumerable |
| `{file}` | `update_full_base.zip` / `update_full_cust_*.zip` / `update_full_preload_*.zip` |

The same directory also has `filelist.xml` with file names, `sha256`, `size`, plus `<vendorInfo>`, `<cloudRomInfo>` and `<osCompatibleVersion>`. All 66 links have one; checked.

Field notes: [docs/URL_ANALYSIS.md](docs/URL_ANALYSIS.md).

## Collecting a link

New models and new versions: capture the link from your own Huawei device. The maintainer's bulk index has already been harvested; there is no need to submit index pages.

You need: Windows, HiSuite (latest from Huawei's site), `pip install frida-tools`, an administrator PowerShell.

1. Start HiSuite with the capture hook:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\hisuite_capture.ps1
```

The script elevates, stops a running HiSuite, starts it again with Frida and `tools_hook_ssl.js`, and writes the log to `capture_hisuite.log`. HiSuite's `httpcomponent.dll` ships its own OpenSSL and ignores the system certificate store, so a system proxy sees nothing; hooking `SSL_read` / `SSL_write` in the process is what works.

2. In HiSuite click 系统更新 → 检查更新.

3. Pick the links out of the log:

```powershell
python scripts\parse_capture.py capture_hisuite.log
```

It prints `update.dbankcdn.com` links. What we want is `update_full_base.zip`; the matching `update_full_cust_*.zip` and `update_full_preload_*.zip` are welcome too.

4. Check one link before submitting:

```powershell
python scripts\verify.py --url "https://..."
```

The script only sends HTTP Range requests, no firmware download: it checks for 206, reads `VERSION.mbn` and `packageinfo.mbn` from the end of the ZIP, and prints `deviceModel` and `versionCode`.

Details: [docs/HISUITE_CAPTURE.md](docs/HISUITE_CAPTURE.md).

## Submitting a link

Open an issue: **New issue → 提交固件直链**, and fill the form:

| Field | What | Example |
|---|---|---|
| Model code | Settings → About phone → Model, or `deviceModel` from the package | HBN-AL10 |
| Model name | marketing name | Pura 70 Pro+ |
| Version | OS version; optional | 7.0.0.130(SP6) |
| Package type | `full_base` / `full_cust` / `full_preload` / not sure | full_base |
| Firmware URL | full URL, one per line | `https://update.dbankcdn.com/...` |
| Source | where you saw it, link if possible | `https://hu60.cn/q.php/bbs.topic.107703.html` |

HarmonyOS NEXT (5.0+) only, and the domain must be `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`. If you don't know the version or package type, just paste the URL and the model.

After you submit, GitHub Actions runs `scripts/verify_issue.py`, checks every link in the issue and comments the result below it. Verified links get merged into `firmware.json` by the maintainer.

## Sources and credits

| Source | Links | Notes |
|---|---:|---|
| [hisweet.pro](https://hisweet.pro) | 20 | public firmware index, each link has a `rom.php?id=N` page |
| [酷安 (Coolapk)](https://www.coolapk.com) | 34 | firmware threads shared by Coolapk users (thread links in the Source column); 2 without a thread link |
| [NarYuki/Droidmony](https://github.com/NarYuki/Droidmony) | 5 | `offers` in `Firmware.kt`, PR [#133](https://github.com/NarYuki/Droidmony/pull/133) / [#134](https://github.com/NarYuki/Droidmony/pull/134) |
| [tsryzenstech/hmos2sweet](https://github.com/tsryzenstech/hmos2sweet) | 1 | `lib/fetchfw_catalog.json` |
| [hu60.cn](https://hu60.cn/q.php/bbs.forum.209.html) | 12 | firmware threads posted by 老虎会游泳 on the 虎绿林 forum, checked thread by thread |

A link can appear in more than one source; all of them are kept in `source`, separated by `; ` (e.g. `NarYuki/Droidmony PR #134; hisweet.pro/rom.php?id=18`).

## Disclaimer

- This repo only indexes public direct links on Huawei's CDN. It does not host, mirror or crack firmware, and is not affiliated with Huawei or Droidmony.
- Each link was only checked with HTTP Range: it returns 206, the package's `VERSION.mbn` / `packageinfo.mbn` can be read, `deviceModel` matches the model code, and the `filelist.xml` in the same directory exists. Nothing was downloaded in full, `sha256` was not compared for every file, and no package was flashed on a real device. Whether a link still downloads, whether a package unpacks, whether it boots — not guaranteed.
- Firmware is Huawei's. Flashing is at your own risk: data loss, bricked devices and voided warranties are on you. Back up first.

## License

Data under [CC BY 4.0](LICENSE). The firmware belongs to Huawei; this repository does not host, mirror or crack it. Not affiliated with Huawei or Droidmony.