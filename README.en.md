# Droidmony firmware links

Droidmony needs a Huawei firmware package (`update_full_base.zip`) to create a container. This repository lists HarmonyOS NEXT firmware links by device model, with version, size and source, so you can copy one straight into Droidmony.

The firmware files are not stored here; only links and metadata. Each link was only checked with HTTP Range, not downloaded in full — see [Disclaimer](#disclaimer).

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-blue.svg)](LICENSE)
[![links](https://img.shields.io/badge/links-434%20range--checked-brightgreen.svg)](firmware.json)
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
| ADE-AL10 | `ADE-AL10` | 7.0.0.130(SP6) | 6.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/58/v3/3aO4z1H7RYmDO1fi6otHXg/full/update_full_base.zip) |
| ADL-AL00 | `ADL-AL00` | 7.0.0.130(SP6) | 6.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/cb/v3/UTe7v-KGSYK95FKAHQUK4A/full/update_full_base.zip) |
| ASTN-W10 | `ASTN-W10` | 7.0.0.130(SP16) | 9.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/55/v3/0tzUANeAQcSGs_pZayGABA/full/update_full_base.zip) |
| BKYM-W00 | `BKYM-W10;BKYM-W00` | 7.0.0.111(SP16) | 6.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d4/v3/zuYzmIWzSEy7oJqj3ekx1g/full/update_full_base.zip) |
| BKYM-W20 | `BKYM-W20;BKYM-W21` | 7.0.0.111(SP16) | 6.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/22/v3/Tg9LrR5_T22gPclfeHkb_w/full/update_full_base.zip) |
| JDY-AL50 | `JDY-AL50;JDY-AL60;JDY-TL70;JDY-AL10;JDY-AL20;JDY-TL30;JDY-AL40` | 7.0.0.130(SP6) | 7.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ff/v3/_xDgSMYiT3qOUlSJmyJA6A/full/update_full_base.zip) |
| JDY-AL80 | `JDY-AL80` | 7.0.0.130(SP6) | 7.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ba/v3/Ne_sw9zTTxKIQO1E-tFwJQ/full/update_full_base.zip) |
| Mate 60 | `BRA-AL00` | 7.0.0.130(SP6) | 6.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/bb/v3/QOixWb_6S2GZDwBgZrEa3A/full/update_full_base.zip) |
| Mate 60 Pro | `ALN-AL00;ALN-AL80;ALN-AL10;ALN-AL10P` | 7.0.0.130(SP6) | 6.8 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d5/v3/QY_D0WXLSpiSel1-Efo88Q/full/update_full_base.zip) |
| Mate 70 | `CLS-AL00;CLS-AL30` | 7.0.0.130(SP6) | 7.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/18/v3/FP7BcNKIShuqpq-PiV61Zw/full/update_full_base.zip) |
| Mate 70 Air | `SUP-AL90`<br>`SUP-AL90A` | 7.0.0.130(SP6)<br>7.0.0.130(SP6) | 12.5 GB<br>12.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/83/v3/o1Moxc0cRU6xoif-TDErCA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/dd/v3/37cwpIzRQEmCr2D-XuqVhg/full/update_full_base.zip) |
| Mate 70 Pro | `PLR-AL50;PLR-AL80`<br>`PLR-AL00;PLR-AL30` | 7.0.0.130(SP6)<br>7.0.0.130(SP6) | 11.9 GB<br>11.9 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b4/v3/mynmKizKTyaoqMafC4yCFQ/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d6/v3/9B91rl4cSTuxTuhJLilT7w/full/update_full_base.zip) |
| Mate 70 Pro+ | `PLA-AL10;PLA-AL10U` | 7.0.0.130(SP6) | 11.9 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/83/v3/PJ5TF-K7QtyBukRPUbtNwg/full/update_full_base.zip) |
| Mate 70 RS 非凡大师 | `PLU-AL10` | 7.0.0.130(SP6) | 11.9 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/40/v3/9AMMcgeSRnCVshsdmYDa9A/full/update_full_base.zip) |
| Mate 80 | `VYG-AL00;VYG-AL30` | 7.0.0.130(SP8) | 13.0 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ca/v3/LOJZ_V8cRVeX8oV15JPS3g/full/update_full_base.zip) |
| Mate 80 Pro | `SGT-AL50`<br>`SGT-AL00B` | 7.0.0.130(SP6)<br>7.0.0.130(SP6) | 14.2 GB<br>14.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/23/v3/Edfjl_HOSw6Wdkc4IU6Rvw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/fd/v3/K0YV5mETRh2Uma_EF5vz9g/full/update_full_base.zip) |
| Mate 80 Pro Max | `SGT-AL10;SGT-AL10Q` | 7.0.0.130(SP6) | 14.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/a9/v3/zVpsnRohROehF3Cu3jJ3sA/full/update_full_base.zip) |
| Mate 80 RS 非凡大师 | `SGU-AL10` | 7.0.0.130(SP6) | 14.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/14/v3/aL0ex_PiTF6XNqq8dB71sQ/full/update_full_base.zip) |
| Mate 90 | `HLS-AL00;HLS-AL20` | 7.0.0.136(SP7) | 14.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2c/v3/_9b7fVFXQqW6VDkQwyt8oQ/full/update_full_base.zip) |
| Mate 90 Pro | `CMS-AL20` | 7.0.0.136(SP7) | 14.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/bb/v3/vC2q1UaCSXaVwtzvqSDzig/full/update_full_base.zip) |
| Mate 90 Pro Max | `CMM-AL00`<br>`CMM-AL00` | 7.0.0.136(SP7)<br>7.0.0.111(SP12) | 14.5 GB<br>14.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #74628929](https://coolapk.com/feed/74628929) · [酷安 #75873479](https://coolapk.com/feed/75873479) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/50/v3/zHNEw0hoQyqbW2ZZ4gXWRw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/HiFIVW-6TU6JZGG40o7Yhw/full/update_full_base.zip) |
| Mate 90 Pro Max / Mate 90 Pro Max 典藏版 | `CMM-AL10;CMM-AL10P` | 7.0.0.136(SP7) | 14.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/29/v3/ytQuQ82GSvuNQC33oqmJVw/full/update_full_base.zip) |
| Mate 90 RS 非凡大师 | `CMU-AL10` | 7.0.0.136(SP7) | 15.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/36/v3/4IW_uv6_SIKssIIKGwn4Tw/full/update_full_base.zip) |
| Mate X5 | `ALT-AL10;ALT-AL10E` | 7.0.0.130(SP6) | 6.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/71/v3/lA7CEi9TR4eT0Fx1Qj18fw/full/update_full_base.zip) |
| Mate X6 | `ICL-AL10;ICL-AL20;ICL-AL30` | 7.0.0.130(SP6) | 12.0 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ba/v3/CqtpK5eESTe7p2HGfrV0EQ/full/update_full_base.zip) |
| Mate X7 | `DEL-AL10` | 7.0.0.130(SP6) | 14.5 GB | [Droidmony PR #134](https://github.com/NarYuki/Droidmony/pull/134) · [hisweet #18](https://hisweet.pro/rom.php?id=18) · [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/45/v3/np2msPOIRNaYir9iaWJM6A/full/update_full_base.zip) |
| Mate X7 典藏版 | `DEL-AL20`<br>`DEL-AL20` | 7.0.0.130(SP6)<br>7.0.0.111(SP12) | 14.5 GB<br>14.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>酷安 | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ce/v3/BTXbl0y7Qim08p8UfBtP_g/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/90/v3/revbgQvIT7eP4ZiKzRgq5Q/full/update_full_base.zip) |
| Mate X8 | `SKY-AL00`<br>`SKY-AL00` | 7.0.0.136(SP15)<br>7.0.0.130(SP13) | 15.2 GB<br>15.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/22/v3/QomAp4kITJWcHjTGLBtaMA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/6c/v3/Zuwxs4IKQxG-TD4HNe3Srw/full/update_full_base.zip) |
| Mate XT 2 非凡大师 | `LAP-AL00;LAP-AL10;LAP-AL10E`<br>`LAP-AL00;LAP-AL10;LAP-AL10E` | 7.0.0.136(SP9)<br>7.0.0.130(SP10) | 16.8 GB<br>16.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b3/v3/hIRKuz8kR22v4KL6d2BCZg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/OkY-FlGTQJu47jxibiNASg/full/update_full_base.zip) |
| Mate XT 非凡大师 | `GRL-AL10;GRL-AL10D`<br>`GRL-AL10;GRL-AL10D` | 7.0.0.130(SP6)<br>7.0.0.111(SP12) | 6.9 GB<br>6.9 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #74812854](https://coolapk.com/feed/74812854) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/e3/v3/FcLyNsg_RB62ZV2hoTZ9mg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/88/v3/LoZaJ2doSe-L0TxSNK_QEQ/full/update_full_base.zip) |
| Mate XTs 非凡大师 | `GRL-AL20` | 7.0.0.130(SP6) | 12.9 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/0f/v3/jyqw6tqYRP-Bkoa3hTS-Bg/full/update_full_base.zip) |
| MateBook Fold S | `SPN-W52` | 7.0.0.136(SP7) | 14.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/8c/v3/Y3l-lkGlQMW_NYRM6HnYQw/full/update_full_base.zip) |
| MateBook Fold 非凡大师 | `SLM-W32`<br>`HPR-W72`<br>`SLM-W32` | 7.0.0.136(SP7)<br>7.0.0.136(SP7)<br>7.0.0.130(SP9) | 14.5 GB<br>12.6 GB<br>14.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/60/v3/3rzjdKBySIqd2BNM1Fu0fQ/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d7/v3/IHgYJeBpQN6NiGvkTQvjCg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/51/v3/yDWD5pIHSvO3truxTsLADg/full/update_full_base.zip) |
| MateBook Pro | `HAD-W24`<br>`HAD-W24`<br>`HAD-W24`<br>`HAD-W24`<br>`HAD-W24`<br>`HAD-W24` | 7.0.0.136(SP7)<br>7.0.0.130(SP9)<br>7.0.0.111(SP7)<br>7.0.0.107(SP7)<br>7.0.0.105(SP10)<br>6.1.0.130(SP15) | 11.8 GB<br>11.8 GB<br>11.6 GB<br>11.0 GB<br>11.1 GB<br>11.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #75436055](https://coolapk.com/feed/75436055)<br>[酷安 #74628929](https://coolapk.com/feed/74628929)<br>[hu60 #107572](https://hu60.cn/q.php/bbs.topic.107572.html)<br>[Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt)<br>[hu60 #107430](https://hu60.cn/q.php/bbs.topic.107430.html) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/18/v3/8sPVdEJkSGWc9d0gKpGnzA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/3e/v3/bcvgNVr4SCy6skxeUUOaYw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f3/v3/LNRLg8OxS8GSQ-vHXFRU4A/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/43/v3/7iUm9qRlQgm4LTz5ut812A/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b3/v3/1T3Rl5lJSrmu4ysms3HOZw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b9/v3/gXTGT8ZnSTaomonFYoETrA/full/update_full_base.zip) |
| MateBook Pro S | `MOR-W52` | 7.0.0.136(SP7) | 15.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/92/v3/eGHai6rDQTCVGUBUUvtG4A/full/update_full_base.zip) |
| MatePad 11.5 | `TXZ-W10`<br>`TXZ-AL10` | 7.0.0.130(SP12)<br>7.0.0.130(SP12) | 7.8 GB<br>7.9 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c8/v3/JPb_EScVSPuNH8Y2q5Rh6A/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d9/v3/3z8wu9YGSKGb6XSrtDt8XQ/full/update_full_base.zip) |
| MatePad 11.5 S | `TGR-W00;TGR-W00G`<br>`TGR-W10G`<br>`TGR-W20` | 7.0.0.111(SP18)<br>7.0.0.111(SP18)<br>7.0.0.111(SP18) | 6.1 GB<br>6.1 GB<br>6.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2e/v3/j_konKQfThy3NVc67TyfQA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/82/v3/Aos--hL_Sj616gdA995IIA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/90/v3/r5ypkP97TDWSs7jQccP2Mg/full/update_full_base.zip) |
| MatePad 11.5 S 2025 | `SLG-W10;SLG-W60`<br>`SLG-W30` | 7.0.0.130(SP12)<br>7.0.0.130(SP12) | 7.9 GB<br>7.9 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/18/v3/Hz7mQRDDTIycN7GO4gqISg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/27/v3/zhQUNjIXRUSTttXnSBsJgQ/full/update_full_base.zip) |
| MatePad Air | `LRT-W30`<br>`LRT-W00;LRT-W20`<br>`WKI-W00`<br>`BKY-W00`<br>`BKY-W20N` | 7.0.0.130(SP12)<br>7.0.0.130(SP12)<br>7.0.0.130(SP12)<br>7.0.0.111(SP16)<br>7.0.0.111(SP16) | 8.5 GB<br>7.8 GB<br>9.2 GB<br>6.2 GB<br>6.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/28/v3/h2_gps1NTgW-prQ1dwckAQ/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/37/v3/bsVOi1HzRo2G46yEstlTwA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/a2/v3/fpLDmHheTaSKBli9jMHaJw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/4f/v3/GiE9M2hCQOqx4nZbgijbiA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c3/v3/ywF1nl7dT9qs1j3HV5FAaA/full/update_full_base.zip) |
| MatePad Air 2026 | `WKI-W10;WKI-W10G` | 7.0.0.130(SP12) | 9.2 GB | [Droidmony PR #133](https://github.com/NarYuki/Droidmony/pull/133) · [hisweet #24](https://hisweet.pro/rom.php?id=24) · [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/22/v3/rhUs9CwYR0GsTP1D4ryFIg/full/update_full_base.zip) |
| MatePad Air Z | `AST-W00;AST-W30` | 7.0.0.130(SP16) | 9.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/34/v3/6bni3AGWQoy-nOC9ikJf_g/full/update_full_base.zip) |
| MatePad Edge | `QXS-W00;QXS-W10P`<br>`QXS-W10A;QXS-W20;QXS-W22` | 7.0.0.130(SP12)<br>7.0.0.130(SP12) | 12.0 GB<br>12.0 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/41/v3/gdyYu6EmR5KQt2jCT2qZSg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/74/v3/cGm7BgXWRmmE-vrWQFhLYA/full/update_full_base.zip) |
| MatePad Mini | `MLR-AL00`<br>`MLR-AL10` | 7.0.0.130(SP12)<br>7.0.0.130(SP12) | 8.5 GB<br>8.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c1/v3/6n8L7qltQ06JNK3yeirHDg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/cf/v3/4OL9Tgx0SUaUogKTCS062A/full/update_full_base.zip) |
| MatePad Pro 11 2024 | `XYAO-W00`<br>`XYAO-W00`<br>`XYAO-W00` | 7.0.0.111(SP16)<br>7.0.0.111(SP8)<br>6.1.0.117(SP6) | 6.5 GB<br>6.5 GB<br>6.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #74834333](https://coolapk.com/feed/74834333)<br>[酷安 #74812854](https://coolapk.com/feed/74812854) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/12/v3/1TcnHIpyRUmHLmXy2XGpLw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f4/v3/Ehy6KKWOTem3nfNtevAs-Q/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/0b/v3/LZFdGS59R8206brlHm2RGg/full/update_full_base.zip) |
| MatePad Pro 12 英寸 | `DAL-W20` | 7.0.0.130(SP12) | 14.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/22/v3/xVbJN1hkSzWpbTtwFUt2Sg/full/update_full_base.zip) |
| MatePad Pro 12.2 英寸 | `MRO-W00;MRO-W10`<br>`MRO-AL10` | 7.0.0.111(SP16)<br>7.0.0.111(SP16) | 6.7 GB<br>6.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2d/v3/4BmrL8CeT-WNR4i9rPb9Rg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/76/v3/Jq2sH72lTuiBW8QjuwSsbQ/full/update_full_base.zip) |
| MatePad Pro 13.2 英寸 | `WEB-AL00;WEB-AL10`<br>`PCE-AL30;PCE-AL40`<br>`PCE-W20;PCE-W30;PCE-W40` | 7.0.0.130(SP6)<br>7.0.0.111(SP16)<br>7.0.0.111(SP16) | 10.6 GB<br>6.7 GB<br>6.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/cf/v3/-VLKMc0eSfmH76qf_L_wLA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/aa/v3/Md81g5rSTjGpMez-hIRhmw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/bb/v3/wQoEHDvxR6-xWaiJnRRjPg/full/update_full_base.zip) |
| MatePad Pro 13.2 英寸 / 擎云 C9 | `WEB-W00;WEB-W10` | 7.0.0.130(SP6) | 10.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/64/v3/sZJU9fbkScGbDuJdmYciCw/full/update_full_base.zip) |
| MatePad Pro Max | `GEM-W00`<br>`GEM-W00` | 7.0.0.130(SP12)<br>7.0.0.130(SP9) | 15.5 GB<br>15.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[酷安 #75436055](https://coolapk.com/feed/75436055) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ef/v3/nrIhXT-jSGi_5gmGLakxLg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/1/v3/M8lxU-f9RDCTOhDvCmmVsQ/full/update_full_base.zip) |
| nova 12 | `BLK-AL00;BLK-TL00` | 7.0.0.130(SP6) | 6.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/0d/v3/7FAJSJywQWGW3_2dovVc9Q/full/update_full_base.zip) |
| nova 12 Pro | `ADA-AL00` | 7.0.0.130(SP6) | 6.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2a/v3/96Qu6SrKRMijkbun_GtTHg/full/update_full_base.zip) |
| nova 13 | `BLK-AL80` | 7.0.0.130(SP6) | 6.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/35/v3/UcbqTi64SCWvpQiqke0F4Q/full/update_full_base.zip) |
| nova 13 Pro | `MIS-AL00`<br>`MIS-AL00` | 7.0.0.130(SP6)<br>7.0.0.111(SP16) | 6.3 GB<br>6.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[hisweet #595](https://hisweet.pro/rom.php?id=595) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/e5/v3/r_IPztgfRxKBTPAJncw4mQ/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/18/v3/yCBs4eb9Qpy0rDyhcbT1_A/full/update_full_base.zip) |
| nova 14 | `TLR-AL00;TLR-TL00` | 7.0.0.130(SP6) | 7.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ae/v3/H_JNF-PCQfyfsBDQtsbZ-Q/full/update_full_base.zip) |
| nova 14 Pro | `MIA-AL00` | 7.0.0.130(SP6) | 10.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/e2/v3/zXIIEfMcQduzSzz8p9-bew/full/update_full_base.zip) |
| nova 14 Ultra | `MRT-AL00;MRT-AL10` | 7.0.0.130(SP6) | 10.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/4c/v3/-0J-zaYIThSE-dq1tSNSyg/full/update_full_base.zip) |
| nova 14 活力版 | `TYR-AL00` | 7.0.0.130(SP6) | 7.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/26/v3/eMWDo9UnSIizYt_fVuTkrA/full/update_full_base.zip) |
| nova 15 | `PSN-AL00` | 7.0.0.130(SP6) | 10.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/05/v3/D-7B_dXVQcaG_c6EfShYLQ/full/update_full_base.zip) |
| nova 15 Pro | `KLE-AL00` | 7.0.0.130(SP6) | 10.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/7a/v3/CZY8fAiAT5-EezjRwLqcSg/full/update_full_base.zip) |
| nova 15 Ultra | `SLY-AL00` | 7.0.0.130(SP6) | 10.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2f/v3/1G2juah2SvC-EkAYPmGZGw/full/update_full_base.zip) |
| nova 16 | `EMA-AL00;EMA-AL10` | 7.0.0.130(SP6) | 11.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/29/v3/4CLVQY2pSICHU-N-HvI5CA/full/update_full_base.zip) |
| nova 16 Pro | `CRS-AL00` | 7.0.0.130(SP6) | 11.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/3f/v3/uqQjeuWGQy2BMJqXfzQ-CA/full/update_full_base.zip) |
| nova 16 SE | `CAS-AL50` | 7.0.0.130(SP6) | 8.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ba/v3/G1-7aG4pT7SFd0FbqKdzAw/full/update_full_base.zip) |
| nova 16 Ultra | `HIP-AL00` | 7.0.0.130(SP6) | 11.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/94/v3/2PyKiijCSsW7pfWl2B1qAQ/full/update_full_base.zip) |
| nova Flip | `PSD-AL00` | 7.0.0.130(SP6) | 6.7 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/47/v3/mKicmrhwQl-Sm38BsGL-LA/full/update_full_base.zip) |
| nova Flip S | `PSD-AL80` | 7.0.0.130(SP16) | 7.8 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/48/v3/U5nYcLB2Qzmhuy8Cbe0z-Q/full/update_full_base.zip) |
| OSTA O1 Pro | `ACO-AL00` | 7.0.0.136(SP6) | 16.8 GB | 酷安 · [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/d6/v3/OFZCn9fAQQ-k4MamvNoATw/full/update_full_base.zip) |
| Pocket 2 | `LEM-AL00;LEM-AL10;LEM-AL60;LEM-AL00A`<br>`LEM-AL50;LEM-AL50A` | 7.0.0.130(SP6)<br>7.0.0.130(SP6) | 6.7 GB<br>7.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/8f/v3/jdc_RVg1TTq-Y7z8h_BgPg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/dc/v3/wPPTD6UWQAyd4X76KF9LHg/full/update_full_base.zip) |
| Pura 70 | `ADY-AL00`<br>`ADY-AL10`<br>`ADY-AL10` | 7.0.0.130(SP6)<br>7.0.0.130(SP6)<br>5.1.0.128(SP5) | 6.6 GB<br>6.6 GB<br>5.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[hmos2sweet](https://github.com/tsryzenstech/hmos2sweet/blob/main/lib/fetchfw_catalog.json) · [酷安 #66374986](https://coolapk.com/feed/66374986) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/3f/v3/jtK0i-_GSv27ULtogKwAuQ/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c3/v3/IrJl9gH_TBypZ4kvMXOC7A/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c9/v3/fm2MH0XMR0m9EpxI0L2Zww/full/update_full_base.zip) |
| Pura 70 Pro / Pro+ | `HBN-AL00;HBN-AL10;HBN-AL80`<br>`HBN-AL00;HBN-AL10;HBN-AL80`<br>`HBN-AL00;HBN-AL10;HBN-AL80`<br>`HBN-AL00;HBN-AL10;HBN-AL80` | 7.0.0.130(SP6)<br>7.0.0.130(SP6)<br>7.0.0.107(SP8)<br>6.0.0.107(SP2) | 6.7 GB<br>6.6 GB<br>6.6 GB<br>6.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt)<br>[Droidmony Firmware.kt](https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt) · [酷安 #75877568](https://coolapk.com/feed/75877568)<br>[hu60 #107054](https://hu60.cn/q.php/bbs.topic.107054.html) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/1e/v3/aO2ruKz0SD6ZX5GXhU7okg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/58/v3/i9vidU6KR1WWqSBqAhrgtw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/6e/v3/v8JuxUb2TBejup8P2vgrrQ/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ad/v3/n1kbIStWSjqJxClvUqL6vQ/full/update_full_base.zip) |
| Pura 70 Ultra | `HBP-AL00` | 7.0.0.130(SP6) | 6.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/18/v3/brX63hQRTfCSFVSeF8X1Rw/full/update_full_base.zip) |
| Pura 80 | `HED-AL00` | 7.0.0.130(SP6) | 10.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/09/v3/99ep34ZLR3aUkD4HHw-f0Q/full/update_full_base.zip) |
| Pura 80 Pro | `LMR-AL00`<br>`LMR-AL00;LMR-AL10` | 7.0.0.130(SP25)<br>7.0.0.130(SP6) | 13.0 GB<br>12.8 GB | [hisweet #5](https://hisweet.pro/rom.php?id=5)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/2/v3/QpH9fa6MRgKrmoNrMef9Tg/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/04/v3/-1xYAK5TTMOWN3GwgGtjgQ/full/update_full_base.zip) |
| Pura 80 Ultra | `LMU-AL10`<br>`LMU-AL10` | 7.0.0.130(SP16)<br>5.1.0.238(SP11) | 12.7 GB<br>11.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[hisweet #21](https://hisweet.pro/rom.php?id=21) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/22/v3/uENCYmmMQj2qhLU0Rd5oQw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f3/v3/ClzQwn5UTjeI3rGOq2LNOg/full/update_full_base.zip) |
| Pura 90 | `KEE-AL00` | 7.0.0.130(SP6) | 11.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/e7/v3/tpjGraxXRteAFuVt9tEUnw/full/update_full_base.zip) |
| Pura 90 Plus | `LCI-AL00` | 7.0.0.136(SP7) | 13.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/44/v3/EuojOJeESSe7Wp5Zqq8WbQ/full/update_full_base.zip) |
| Pura 90 Pro | `MLN-AL00` | 7.0.0.130(SP6) | 14.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/af/v3/zzGQ08LZTFuOTru2bGXH4g/full/update_full_base.zip) |
| Pura 90 Pro Max | `SCA-AL00`<br>`SCA-AL00` | 7.0.0.130(SP6)<br>6.1.0.117(SP3) | 14.2 GB<br>13.6 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[hisweet #10](https://hisweet.pro/rom.php?id=10) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/5e/v3/EpY19CFQQx6LF_rCqzh_BA/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/67/v3/1rN-c0EhT5iylwWhC7-wkw/full/update_full_base.zip) |
| Pura X | `VDE-AL10;VDE-AL10A;VDE-AL00` | 7.0.0.130(SP6) | 12.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/93/v3/9wWcI2yNSkaE2sbxCRxdJg/full/update_full_base.zip) |
| Pura X Max | `HOP-AL00`<br>`HOP-AL10` | 7.0.0.130(SP6)<br>7.0.0.130(SP6) | 15.1 GB<br>15.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b7/v3/IVaco8iZQwW2LBRilbfPWw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/c1/v3/otHDjud8T4SBQTm8XKn8zA/full/update_full_base.zip) |
| Pura X View | `VOL-AL00` | 7.0.0.136(SP8) | 14.3 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/24/v3/lS3mhJTRQNebqOGjZ8ogug/full/update_full_base.zip) |
| SUPN-AL91 | `SUPN-AL91` | 7.0.0.136(SP9) | 12.4 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/94/v3/1HqlmbIsTQ-73YYmz_PwQg/full/update_full_base.zip) |
| TGRM-W30DM | `TGRM-W30;TGRM-W30DM` | 7.0.0.111(SP18) | 6.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/f6/v3/OdAUDyYmRjqkd2tbVFiogg/full/update_full_base.zip) |
| TGRM-W40 | `TGRM-W40` | 7.0.0.111(SP18) | 6.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ab/v3/KcIU4R8uTr-J7QWyrcRmHQ/full/update_full_base.zip) |
| 畅享 100 / 畅享 100m | `JAL-AL90;JAL-AL66;JAL-TL76` | 7.0.0.136(SP6) | 7.5 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/3c/v3/eHtIW59DT9qL5vkcJLi20g/full/update_full_base.zip) |
| 畅享 100 Pro | `CHZ-AL60` | 7.0.0.136(SP6) | 8.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/63/v3/YkYtf33yTPODpK_P581k8A/full/update_full_base.zip) |
| 畅享 100 Pro Max | `YEW-AL80` | 7.0.0.136(SP6) | 8.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/b5/v3/pByktL3aRhWDMcaIzQ4rLA/full/update_full_base.zip) |
| 畅享 100 Pro Max / 麦芒 50 | `YEW-AL90;YEW-AL90C` | 7.0.0.111(SP20) | 8.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/95/v3/P9VHJvLAQC6e4jV8pf76Lw/full/update_full_base.zip) |
| 畅享 70X | `BRE-AL80A`<br>`BRE-AL80` | 7.0.0.130(SP6)<br>7.0.0.130(SP6) | 7.1 GB<br>7.1 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top)<br>[FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/08/v3/s6XJCnXuRcKSMTZTd1AZLw/full/update_full_base.zip)<br>[update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/ba/v3/zcm1Alu6S3WXsC3zveb8Cg/full/update_full_base.zip) |
| 畅享 90 Pro Max | `CHZ-AL00;CHZ-AL80` | 7.0.0.130(SP6) | 7.2 GB | [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | [update_full_base.zip](https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/80/v3/Dl4pybRRQfyy4BMKaE9C3w/full/update_full_base.zip) |
<!-- DEVICES:END -->

The table lists `full_base`, the full package a container needs. `full_cust` and `full_preload` for the same model are in the matching section of [FIRMWARE_TABLE.md](FIRMWARE_TABLE.md).

For 10 rows the model name is the code itself (`ADE-AL10`, `ADL-AL00`, `ASTN-W10`, `BKYM-W00`, `BKYM-W20`, `JDY-AL50`, `JDY-AL80`, `SUPN-AL91`, `TGRM-W30DM`, `TGRM-W40`): FirmwareFetcher has no marketing name for those devices yet.

<!-- STATS:BEGIN -->
434 links · 90 models · full_base 133 / full_cust 151 / full_preload 150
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
| [`firmware.json`](firmware.json) | all 434 links, structured |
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

The same directory also has `filelist.xml` with file names, `sha256`, `size`, plus `<vendorInfo>`, `<cloudRomInfo>` and `<osCompatibleVersion>`. All 434 links have one; checked.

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
| [FirmwareFetcher](https://firmwarefetcher.ljlvink.top) | 383 | ljlvink's Huawei firmware database ([ljlvink/FirmwareFetcher](https://github.com/ljlvink/FirmwareFetcher)). One record per device code: the newest NEXT record that ships an `update_full_base.zip`; `sha256` and `size` come from its `filelist.xml` |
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