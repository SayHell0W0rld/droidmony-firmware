# 参与

## 提交固件直链

用你自己的华为设备抓（HiSuite + Frida，步骤见 README 的「采集步骤」或 [docs/HISUITE_CAPTURE.md](docs/HISUITE_CAPTURE.md)），然后开 issue：**New issue → 提交固件直链**。

表单里填：型号代码、机型名、版本、包类型、固件直链、来源。只收 HarmonyOS NEXT（5.0 起）的包，域名要属于 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`。

提交后 CI 会自动校验 issue 里的链接，并把结果回帖。

## 直接改数据（PR）

1. 在 `firmware.json` 里加一条，字段照相邻记录，`source` 写清楚来源页
2. `python scripts\verify.py`
3. `python scripts\build_tables.py`
4. 提交 PR