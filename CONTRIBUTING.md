# 参与

## 提交一条固件直链

点 **New issue → 提交固件直链**，按表单填：

- 机型名、型号代码
- 版本（不确定可以不填）
- 包类型：`full_base` / `full_cust` / `full_preload` / 不确定
- 固件直链（完整 URL，一条一行）
- 来源（链接优先）

只收 HarmonyOS NEXT（5.0 起）的包，域名必须是 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com`。

提交前可以自己先验：

```powershell
python scripts\verify.py --url "https://..."
```

## 直接改数据（PR）

1. 在 `firmware.json` 里加一条，字段照相邻记录，`source` 写清楚来源页
2. `python scripts\verify.py`
3. `python scripts\build_tables.py`
4. 提交 PR