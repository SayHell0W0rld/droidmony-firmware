# Droidmony firmware links (HarmonyOS NEXT)

Official Huawei HarmonyOS NEXT firmware links for Droidmony containers. NEXT line only (5.0 and later): 12 models, 28 links (14 full packages, 7 cust, 7 preload), each checked with HTTP Range. No firmware is stored in this repository.

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-blue.svg)](LICENSE)
[![links](https://img.shields.io/badge/links-28%20verified-brightgreen.svg)](firmware.json)
[![for Droidmony](https://img.shields.io/badge/for-Droidmony-purple.svg)](https://github.com/NarYuki/Droidmony)

## Contents

- [Models](#models)
- [How to use](#how-to-use)
- [Data files](#data-files)
- [URL layout](#url-layout)
- [Verify](#verify)
- [Collecting links](#collecting-links)
- [Submitting a firmware URL](#submitting-a-firmware-url)
- [Sources and credits](#sources-and-credits)
- [License](#license)

## Models

<!-- DEVICES:BEGIN -->
| Model | Code | OS | Version | Size | Source | Link |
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

The table lists `full_base`, the full package a container needs. `full_cust` / `full_preload` for the same model are in the matching section of [FIRMWARE_TABLE.md](FIRMWARE_TABLE.md).

<!-- STATS:BEGIN -->
28 links · 12 models · full_base 14 / full_cust 7 / full_preload 7 · sources: hisweet.pro 20, Coolapk 4, Droidmony 5, hmos2sweet 1
<!-- STATS:END -->

## How to use

1. Find your model in the [table](#models) above and copy the `update_full_base.zip` link
2. Droidmony → new container → firmware → **Another address** → paste
3. Wait for the download and unpack

- Droidmony only accepts addresses on `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`
- A container only needs `update_full_base.zip`; `full_cust` / `full_preload` are optional
- Droidmony's built-in "Download from HUAWEI" has 4 models: Pura 70 Pro+, Mate X7, MateBook Pro, MatePad Air (`offers` in `shared/src/jvmMain/kotlin/Firmware.kt`). Other models use the links here
- This repository only provides firmware addresses. Whether a phone can run Droidmony is up to [the main repository](https://github.com/NarYuki/Droidmony)

## Data files

| File | What |
|---|---|
| [`firmware.json`](firmware.json) | all 28 links, structured |
| [`FIRMWARE_TABLE.md`](FIRMWARE_TABLE.md) | full table: one section per model, cust / preload included |
| [`data/device_models.json`](data/device_models.json) | 79 recent models, code → name (harvest target list, from FirmwareFetcher) |

One record in `firmware.json`:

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

| Field | Meaning |
|---|---|
| `model` | model code; several codes are separated by `;` |
| `name` | marketing name |
| `version` | OS version, e.g. `7.0.0.111(SP12)` |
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
| `HWHOTA_hota_900_9` | the NEXT package family; all 28 links are in it |
| `{xx}` | 2-digit hex bucket, unrelated to the model |
| `{token}` | 22-char base64url, about 128 bit; not enumerable, and one token does not lead to another |
| `{file}` | `update_full_base.zip` / `update_full_cust_*.zip` / `update_full_preload_*.zip` |

Every directory also has `filelist.xml` (28/28 checked) with `<files>` `sha256` and `size`, plus `<vendorInfo>`, `<cloudRomInfo>` and `<osCompatibleVersion>`. `update_package_info.zip` exists only for some packages.

Given any `update_full_base.zip`, the `filelist.xml` next to it is reachable without guessing. Field notes: [docs/URL_ANALYSIS.md](docs/URL_ANALYSIS.md).

## Verify

`scripts/verify.py` only sends HTTP Range requests, no firmware download:

```powershell
python scripts\verify.py                       # all 28 links
python scripts\verify.py --limit 3             # first 3 only
python scripts\verify.py --url "https://..."   # a single link
```

What it does:

1. `Range: bytes=0-0` → 206, `Content-Range` (total size), `ETag`, `X-CCDN-Expires`
2. `Range: bytes=-1048576` → read the last 1 MiB of the ZIP, find the EOCD (`PK\x05\x06`), parse the central directory, look for `packageinfo.mbn` and `VERSION.mbn`
3. Range-read the local header and the compressed body at the offset from the central directory, decompress with `zlib`
4. Read `deviceModel=` and `versionCode=` from `packageinfo.mbn` and compare with `model`
5. `VERSION.mbn` looks like `HBN-LGRP1-CHN 207.0.0.130(SP6)`

versionCode to HarmonyOS version: `207.0.0.136(SP6)` → HarmonyOS 7.0.0.136(SP6), `206.1.0.117(SP3)` → 6.1.0.117(SP3), `205.1.0.238(SP11)` → 5.1.0.238(SP11). Rule: `20x.y.z.w` → `(x-200).y.z.w`, `10x.y.z.w` → `(x-100).y.z.w`.

`.github/workflows/verify.yml` runs `verify.py` daily at 16:00 UTC and checks that `FIRMWARE_TABLE.md` and the README tables are in sync with `firmware.json`.

## Collecting links

Three ways in. Day to day, use 1. For new models or new versions, use 2.

### 1. hisweet.pro index (bulk)

```powershell
python scripts\harvest_hisweet.py
```

The script, in order:

1. Fetches `https://hisweet.pro/roms.php?page=1..26` and collects `rom.php?id=N` (50 per page, stops on a short page)
2. Fetches each `rom.php?id=N` with 8 threads
3. Parses `<div class="package">`: `<h3>` package type, `<code>` version string, `href` dbankcdn link
4. HTTP Range check per link: `bytes=0-0` for status and size, then the last 1 MiB of the ZIP for `VERSION.mbn`
5. Writes `work/hisweet_harvest.json`
6. Adds unseen URLs to `firmware.json` with `source` = `hisweet.pro/rom.php?id=N`; HarmonyOS NEXT (5.0+) packages only

Then:

```powershell
python scripts\verify.py
python scripts\build_tables.py
```

### 2. HiSuite capture (new models, new versions)

HiSuite's `httpcomponent.dll` ships its own OpenSSL and ignores the system certificate store, so a system proxy sees nothing. Hook `SSL_read` / `SSL_write` in `libssl-3.dll` with Frida:

```powershell
pip install frida-tools
powershell -ExecutionPolicy Bypass -File scripts\hisuite_capture.ps1
```

1. The script elevates, kills a running HiSuite, starts it with `tools_hook_ssl.js`, log goes to `capture_hisuite.log`
2. In HiSuite click 系统更新 → 检查更新
3. Pull links out of the log: `python scripts\parse_capture.py capture_hisuite.log`
4. Add the new links to `firmware.json`, run `verify.py` and `build_tables.py`

Details: [docs/HISUITE_CAPTURE.md](docs/HISUITE_CAPTURE.md).

### 3. query.hicloud.com VersionCheck

Needs a device certificate and key attestation; see [ljlVink/FirmwareFetcher](https://github.com/ljlVink/FirmwareFetcher) and [docs/COLLECT.md](docs/COLLECT.md).

### Before you submit

- HarmonyOS NEXT only (5.0+): `version` must parse to HarmonyOS 5.x / 6.x / 7.x; no EMUI, no HarmonyOS 4 or older
- Domain must be `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`
- `python scripts\verify.py` must pass

## Submitting a firmware URL

Open an issue: **New issue → 提交固件直链** ([.github/ISSUE_TEMPLATE/firmware.yml](.github/ISSUE_TEMPLATE/firmware.yml)) and fill the form:

| Field | What | Example |
|---|---|---|
| Model name | marketing name | Pura 70 Pro+ |
| Model code | from Settings → About phone, or `deviceModel` in the package | HBN-AL10 |
| Version | OS version | 7.0.0.130(SP6) |
| Package type | `full_base` (needed for a container) / `full_cust` / `full_preload` | full_base |
| Firmware URL | full URL, one per line | `https://update.dbankcdn.com/...` |
| Source | where you saw it, link if possible | `https://hisweet.pro/rom.php?id=18` |

- HarmonyOS NEXT (5.0+) only
- Domain must be `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`
- Not sure about the version or package type? Just paste the URL and the model; CI does the check
- Check it yourself first: `python scripts\verify.py --url "https://..."`

## Sources and credits

| Source | Links | Notes |
|---|---:|---|
| [hisweet.pro](https://hisweet.pro) | 20 | public firmware index, each link has a `rom.php?id=N` page; collected by `scripts/harvest_hisweet.py` |
| 酷安 (Coolapk) | 4 | direct links found on Coolapk by the repo author |
| [NarYuki/Droidmony](https://github.com/NarYuki/Droidmony) | 5 | `offers` in `Firmware.kt`, PR [#133](https://github.com/NarYuki/Droidmony/pull/133) / [#134](https://github.com/NarYuki/Droidmony/pull/134) |
| [tsryzenstech/hmos2sweet](https://github.com/tsryzenstech/hmos2sweet) | 1 | `lib/fetchfw_catalog.json` |

20 + 4 + 5 + 1 = 30; two links appear both on hisweet and in a Droidmony PR, so both are recorded. 28 after deduplication.

Every `source` points at a specific page. All 20 hisweet `rom.php?id` pages were re-checked: the URL is on the page.

## License

Data under [CC BY 4.0](LICENSE). The firmware belongs to Huawei; this repository does not host, mirror or crack it. Not affiliated with Huawei or Droidmony.