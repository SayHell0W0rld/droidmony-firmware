#!/usr/bin/env python3
"""Generate FIRMWARE_TABLE.md and the device table embedded in README.md / README.en.md.

firmware.json is the source of truth. Run after editing it:

    python scripts/build_tables.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, 'firmware.json')
TABLE = os.path.join(ROOT, 'FIRMWARE_TABLE.md')
READMES = [os.path.join(ROOT, 'README.md'), os.path.join(ROOT, 'README.en.md')]

PT_ORDER = {'full_base': 0, 'full_cust': 1, 'full_preload': 2}

DROIDMONY_FILE = 'https://github.com/NarYuki/Droidmony/blob/main/shared/src/jvmMain/kotlin/Firmware.kt'
HMOS2SWEET = 'https://github.com/tsryzenstech/hmos2sweet/blob/main/lib/fetchfw_catalog.json'


def parse_version(s):
    """(family, display, sort_key) for a version string; (None, None, None) when unknown."""
    if not s:
        return None, None, None
    m = re.search(r'(\d+)\.(\d+)\.(\d+)\.(\d+)(?:\(SP(\d+)\))?', s)
    if not m:
        return None, s, None
    a, b, c, d = (int(x) for x in m.groups()[:4])
    sp = int(m.group(5) or 0)
    if a >= 200:        # 207.0.0.136 -> HarmonyOS 7.0.0.136
        h = a - 200
    elif a >= 100:      # 104.0.0.122 -> HarmonyOS 4.0.0.122
        h = a - 100
    elif 2 <= a <= 7:   # already written as HarmonyOS: 7.0.0.130(SP6)
        h = a
    else:               # 9.x .. 14.x -> EMUI
        return f'EMUI {a}.{b}', f'{a}.{b}.{c}.{d}' + (f'(SP{sp})' if sp else ''), (0, a, b, c, d, sp)
    return (f'HarmonyOS {h}.{b}',
            f'{h}.{b}.{c}.{d}' + (f'(SP{sp})' if sp else ''),
            (1, h, b, c, d, sp))


def is_next(version):
    """True for the HarmonyOS NEXT line: HarmonyOS 5.0 and later."""
    fam = parse_version(version)[0]
    if not fam or not fam.startswith('HarmonyOS'):
        return False
    return int(fam.split()[1].split('.')[0]) >= 5


def human_size(n):
    # 1024-based, same as Windows Explorer / phone file managers
    if not n:
        return '—'
    gb = n / 1024 ** 3
    if gb >= 1:
        return f'{gb:.1f} GB'
    mb = n / 1024 ** 2
    if mb >= 1:
        return f'{mb:.0f} MB'
    return f'{n / 1024:.0f} KB'


def source_md(s):
    """Turn a firmware.json source string into markdown with links to the index page."""
    out = []
    for part in (p.strip() for p in s.split(';') if p.strip()):
        if part.startswith('hisweet.pro/rom.php?id='):
            n = part.rsplit('=', 1)[1]
            out.append(f'[hisweet #{n}](https://{part})')
        elif part == 'NarYuki/Droidmony Firmware.kt':
            out.append(f'[Droidmony Firmware.kt]({DROIDMONY_FILE})')
        elif part.startswith('NarYuki/Droidmony PR #'):
            n = part.rsplit('#', 1)[1]
            out.append(f'[Droidmony PR #{n}](https://github.com/NarYuki/Droidmony/pull/{n})')
        elif part.startswith('tsryzenstech/hmos2sweet'):
            out.append(f'[hmos2sweet]({HMOS2SWEET})')
        elif part.startswith('hu60.cn/q.php/bbs.topic.'):
            n = part.split('.')[-2]
            out.append(f'[hu60 #{n}](https://{part})')
        elif part.startswith('coolapk.com/feed/'):
            n = part.rsplit('/', 1)[1]
            out.append(f'[酷安 #{n}](https://{part})')
        elif part == 'firmwarefetcher.ljlvink.top':
            out.append('[FirmwareFetcher](https://firmwarefetcher.ljlvink.top)')
        else:
            out.append(part)   # 酷安 (no feed link on record)
    return ' · '.join(out)


def load():
    rows = json.load(open(DB, encoding='utf-8'))
    models = {}
    for r in rows:
        m = models.setdefault(r['name'], {'name': r['name'], 'rows': []})
        m['rows'].append(r)
    for m in models.values():
        m['rows'].sort(key=lambda r: (PT_ORDER.get(r['package_type'], 9),
                                       parse_version(r['version'])[2] or (0, 0, 0, 0, 0, 0),
                                       r['url']))
        m['bases'] = [r for r in m['rows'] if r['package_type'] == 'full_base']
        codes = []
        for r in m['rows']:
            for c in r['model'].split(';'):
                if c not in codes:
                    codes.append(c)
        m['code'] = ';'.join(codes)
        top = max(m['rows'], key=lambda r: parse_version(r['version'])[2] or (0, 0, 0, 0, 0, 0))
        fam, disp, key = parse_version(top['version'])
        m['family'] = fam or '未标注版本'
        m['sort'] = key or (0, 0, 0, 0, 0, 0)
    return rows, models


def ordered_models(models):
    with_base = [m for m in models.values() if m['bases']]
    without = [m for m in models.values() if not m['bases']]
    with_base.sort(key=lambda m: (0 if m['name'] == 'OSTA O1 Pro' else 1, -m['sort'][0], -m['sort'][1], -m['sort'][2], m['name'].lower(), m['code']))
    without.sort(key=lambda m: (m['name'].lower(), m['code']))
    return with_base, without


def is_unknown(m):
    """No marketing name: the name is just one of the device codes."""
    return any(m['name'] == c for r in m['rows'] for c in r['model'].split(';'))


def stats(rows):
    pt = {k: 0 for k in PT_ORDER}
    for r in rows:
        pt[r['package_type']] = pt.get(r['package_type'], 0) + 1
    src = {'酷安': 0, 'hisweet': 0, 'droidmony': 0, 'hmos2sweet': 0, 'hu60': 0}
    for r in rows:
        s = r['source']
        if '酷安' in s or 'coolapk.com' in s:
            src['酷安'] += 1
        if 'hisweet' in s:
            src['hisweet'] += 1
        if 'Droidmony' in s:
            src['droidmony'] += 1
        if 'hmos2sweet' in s:
            src['hmos2sweet'] += 1
        if 'hu60' in s:
            src['hu60'] += 1
    unknown = len({r['name'] for r in rows if r['name'] in r['model'].split(';')})
    return {'rows': len(rows), 'models': len({r['name'] for r in rows}), 'unknown': unknown,
            'base_models': len({r['name'] for r in rows if r['package_type'] == 'full_base'}),
            'base': pt['full_base'], 'cust': pt['full_cust'], 'preload': pt['full_preload'], 'src': src}


def device_block_zh(with_base, without, st):
    known = [m for m in with_base if not is_unknown(m)]
    unknown = [m for m in with_base if is_unknown(m)]
    out = ['| 机型 | 型号代码 | 版本 | 大小 | 来源 | 直链 |',
           '|:--|:--|:--|--:|:--|:--|']
    for m in known:
        rows = sorted(m['bases'], key=lambda r: parse_version(r['version'])[2] or (0, 0, 0, 0, 0, 0), reverse=True)
        code = '<br>'.join(f'`{r["model"]}`' for r in rows)
        ver = '<br>'.join(parse_version(r['version'])[1] for r in rows)
        size = '<br>'.join(human_size(r['size']) for r in rows)
        src = '<br>'.join(source_md(r['source']) for r in rows)
        link = '<br>'.join(f'[update_full_base.zip]({r["url"]})' for r in rows)
        out.append(f"| {m['name']} | {code} | {ver} | {size} | {src} | {link} |")
    if unknown:
        out += ['', f'### 未命名机型（{len(unknown)} 个）', '',
                '下面这些设备代码在 FirmwareFetcher 里没有营销名，查不到对应机型，单列在这里；代码和固件包内 `packageinfo.mbn` 的 `deviceModel` 一致。', '',
                '| 型号代码 | 版本 | 大小 | 来源 | 直链 |', '|:--|:--|--:|:--|:--|']
        for m in unknown:
            rows = sorted(m['bases'], key=lambda r: parse_version(r['version'])[2] or (0, 0, 0, 0, 0, 0), reverse=True)
            code = '<br>'.join(f'`{r["model"]}`' for r in rows)
            ver = '<br>'.join(parse_version(r['version'])[1] for r in rows)
            size = '<br>'.join(human_size(r['size']) for r in rows)
            src = '<br>'.join(source_md(r['source']) for r in rows)
            link = '<br>'.join(f'[update_full_base.zip]({r["url"]})' for r in rows)
            out.append(f"| {code} | {ver} | {size} | {src} | {link} |")
    if without:
        out += ['', f'### 只有 cust / preload 包（{len(without)} 个机型）', '',
                '| 机型 | 型号代码 | 已有包 |', '|:--|:--|:--|']
        for m in without:
            c = sum(1 for r in m['rows'] if r['package_type'] == 'full_cust')
            p = sum(1 for r in m['rows'] if r['package_type'] == 'full_preload')
            parts = ([f'cust ×{c}'] if c else []) + ([f'preload ×{p}'] if p else [])
            out.append(f"| {m['name']} | `{m['code']}` | {', '.join(parts)} |")
    return '\n'.join(out)


def device_block_en(with_base, without, st):
    known = [m for m in with_base if not is_unknown(m)]
    unknown = [m for m in with_base if is_unknown(m)]
    out = ['| Model | Code | Version | Size | Source | Link |',
           '|:--|:--|:--|--:|:--|:--|']
    for m in known:
        rows = sorted(m['bases'], key=lambda r: parse_version(r['version'])[2] or (0, 0, 0, 0, 0, 0), reverse=True)
        code = '<br>'.join(f'`{r["model"]}`' for r in rows)
        ver = '<br>'.join(parse_version(r['version'])[1] for r in rows)
        size = '<br>'.join(human_size(r['size']) for r in rows)
        src = '<br>'.join(source_md(r['source']) for r in rows)
        link = '<br>'.join(f'[update_full_base.zip]({r["url"]})' for r in rows)
        out.append(f"| {m['name']} | {code} | {ver} | {size} | {src} | {link} |")
    if unknown:
        out += ['', f'### Unnamed models ({len(unknown)})', '',
                'FirmwareFetcher has no marketing name for these device codes yet. Each code matches `deviceModel` in the package\'s `packageinfo.mbn`.', '',
                '| Code | Version | Size | Source | Link |', '|:--|:--|--:|:--|:--|']
        for m in unknown:
            rows = sorted(m['bases'], key=lambda r: parse_version(r['version'])[2] or (0, 0, 0, 0, 0, 0), reverse=True)
            code = '<br>'.join(f'`{r["model"]}`' for r in rows)
            ver = '<br>'.join(parse_version(r['version'])[1] for r in rows)
            size = '<br>'.join(human_size(r['size']) for r in rows)
            src = '<br>'.join(source_md(r['source']) for r in rows)
            link = '<br>'.join(f'[update_full_base.zip]({r["url"]})' for r in rows)
            out.append(f"| {code} | {ver} | {size} | {src} | {link} |")
    if without:
        out += ['', f'### Models with cust / preload packages only ({len(without)})', '',
                '| Model | Code | Packages |', '|:--|:--|:--|']
        for m in without:
            c = sum(1 for r in m['rows'] if r['package_type'] == 'full_cust')
            p = sum(1 for r in m['rows'] if r['package_type'] == 'full_preload')
            parts = ([f'cust ×{c}'] if c else []) + ([f'preload ×{p}'] if p else [])
            out.append(f"| {m['name']} | `{m['code']}` | {', '.join(parts)} |")
    return '\n'.join(out)


def firmware_table(rows, models, st):
    out = ['# 固件总表', '',
           f"{st['rows']} 条直链，{st['models']} 个机型："
           f"{st['base']} 个 `full_base`、{st['cust']} 个 `full_cust`、{st['preload']} 个 `full_preload`。", '',
           '本文件由 `scripts/build_tables.py` 从 [`firmware.json`](firmware.json) 生成，不要手改。', '',
           '链接只做过 HTTP Range 校验（206 + 读包内版本信息），没有逐条完整下载，见 [README](README.md#免责声明)。', '']
    fams = {}
    for m in models.values():
        fams.setdefault(m['family'], []).append(m)

    def fam_key(f):
        if f.startswith('HarmonyOS'):
            a = f.split()[1].split('.')
            return (0, -int(a[0]), -int(a[1]))
        if f.startswith('EMUI'):
            a = f.split()[1].split('.')
            return (1, -int(a[0]), -int(a[1]))
        return (2, 0, 0)

    for fam in sorted(fams, key=fam_key):
        out += [f'## {fam}', '']
        for m in sorted(fams[fam], key=lambda m: (m['name'], m['code'])):
            out += [f"### {m['name']} · {m['code']}", '',
                    '| 版本 | 包 | 大小 | 来源 | 直链 |', '|:--|:--|--:|:--|:--|']
            for r in m['rows']:
                _, disp, _ = parse_version(r['version'])
                fn = r['url'].rsplit('/', 1)[1]
                out.append(f"| {disp or '—'} | {r['package_type']} | {human_size(r['size'])} | "
                           f"{source_md(r['source'])} | [{fn}]({r['url']}) |")
            out.append('')
    return '\n'.join(out).rstrip() + '\n'


def replace_block(text, begin, end, body):
    pat = re.compile(re.escape(begin) + r'.*?' + re.escape(end), re.S)
    if not pat.search(text):
        return None
    return pat.sub(begin + '\n' + body + '\n' + end, text, count=1)


def main():
    rows, models = load()
    st = stats(rows)
    with_base, without = ordered_models(models)

    table = firmware_table(rows, models, st)
    open(TABLE, 'w', encoding='utf-8', newline='\n').write(table)
    print('wrote', os.path.relpath(TABLE, ROOT), len(table), 'bytes')

    s = st['src']
    stats_zh = (f"{st['rows']} 条直链 · {st['models']} 个机型"
                + (f"（其中 {st['unknown']} 个未命名）" if st.get('unknown') else "")
                + f" · full_base {st['base']} / full_cust {st['cust']} / full_preload {st['preload']}")
    stats_en = (f"{st['rows']} links · {st['models']} models"
                + (f" ({st['unknown']} unnamed)" if st.get('unknown') else "")
                + f" · full_base {st['base']} / full_cust {st['cust']} / full_preload {st['preload']}")

    blocks = {'README.md': (device_block_zh(with_base, without, st), stats_zh),
              'README.en.md': (device_block_en(with_base, without, st), stats_en)}
    for path in READMES:
        name = os.path.basename(path)
        if not os.path.exists(path):
            continue
        text = open(path, encoding='utf-8').read()
        dev, stat = blocks[name]
        new = replace_block(text, '<!-- DEVICES:BEGIN -->', '<!-- DEVICES:END -->', dev)
        new = replace_block(new or text, '<!-- STATS:BEGIN -->', '<!-- STATS:END -->', stat)
        if new is None:
            print('no markers in', name, file=sys.stderr)
            continue
        new = re.sub(r'links-\d+%20range--checked', f"links-{st['rows']}%20range--checked", new)
        if new != text:
            open(path, 'w', encoding='utf-8', newline='\n').write(new)
            print('updated', name)
        else:
            print('unchanged', name)


if __name__ == '__main__':
    main()