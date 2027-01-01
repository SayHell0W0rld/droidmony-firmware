# 链接结构笔记

## URL

```text
https://update.dbankcdn.com/download/data/pub_13/HWHOTA_hota_900_9/{xx}/v3/{token}/full/{file}
```

| 段 | 说明 |
|---|---|
| `pub_13` | 发布根路径 |
| `HWHOTA_hota_900_9` | HarmonyOS NEXT 包的固件族，目前 2047 条都在这一族 |
| `{xx}` | 2 位十六进制分桶，跟机型无关 |
| `{token}` | 22 位 base64url，约 128 bit |
| `{file}` | `update_full_base.zip` / `update_full_cust_*.zip` / `update_full_preload_*.zip` |

## 同目录下的文件

| 文件 | 内容 |
|---|---|
| `filelist.xml` | `<files>` 包名 / `sha256` / `size`；`<vendorInfo>`；`<cloudRomInfo>`；`<osCompatibleVersion>` |
| `update_package_info.zip` | 安装信息包，只有部分包有 |

2047 条链接同目录的 `filelist.xml` 全部实测存在（2047/2047，HTTP 206）。

`filelist.xml` 片段：

```xml
<installExtPackageInfo>
  <filename>update_package_info.zip</filename>
  <sha256>11276FE4...</sha256>
  <size>4924</size>
</installExtPackageInfo>
<files>
  <file>
    <spath>update_full_base.zip</spath>
    <sha256>03DD1074...</sha256>
    <size>7117321302</size>
  </file>
</files>
<vendorInfo logfile="changelog_base.xml" name="base" package="update_full_base.zip" subpath=""/>
```

## 能反推的

- 同目录 `filelist.xml`；`update_package_info.zip`（只有部分包有）
- 包内 `packageinfo.mbn` 的 `deviceModel=`、`versionCode=`，`VERSION.mbn` 的版本串

## 不能的

- token 是 128 bit 级随机串，枚举不出来
- 不能从一个 token 算别的机型 / 别的版本
- `query.hicloud.com` 的 VersionCheck 要设备证书 + key attestation，没凭据拿不到全量

## versionCode 到 HarmonyOS 版本

| versionCode | 系统版本 |
|---|---|
| `207.0.0.136(SP6)` | HarmonyOS 7.0.0.136(SP6) |
| `206.1.0.117(SP3)` | HarmonyOS 6.1.0.117(SP3) |
| `205.1.0.238(SP11)` | HarmonyOS 5.1.0.238(SP11) |
| `104.2.0.123` | HarmonyOS 4.2.0.123（不属于 NEXT，本仓库不收） |
| `104.0.0.122` | HarmonyOS 4.0.0.122（不属于 NEXT） |
| `103.0.0.192` | HarmonyOS 3.0.0.192（不属于 NEXT） |
| `102.0.0.386` | HarmonyOS 2.0.0.386（不属于 NEXT） |
| `10.1.0.182` / `11.0.0.153` / `14.3.0.218` | EMUI 10.1 / 11.0 / 14.3（不属于 NEXT） |

三位前缀：`10x.y.z.w` → `(x-100).y.z.w`，`20x.y.z.w` → `(x-200).y.z.w`；两位数是 EMUI 自己的版本号。本仓库只收 `20x`（HarmonyOS 5 起）和 `7.x` 这两类写法。