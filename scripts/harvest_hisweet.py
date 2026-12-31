#!/usr/bin/env python3
"""Harvest the public hisweet.pro ROM index and verify Huawei CDN links with HTTP Range."""
import concurrent.futures
import html
import json
import os
import re
import ssl
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import verify
from build_tables import is_next, parse_version

CTX = ssl._create_unverified_context()
UA = {'User-Agent': 'Mozilla/5.0'}
INDEX = 'https://hisweet.pro/roms.php?page={page}'


def get(url, timeout=20, retries=4):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:
            last = e
            time.sleep(0.5 * (i + 1))
    raise last


def index_ids(max_pages=26):
    ids = set()
    for p in range(1, max_pages + 1):
        s = get(INDEX.format(page=p))
        found = [int(x) for x in re.findall(r'rom\.php\?id=(\d+)', s)]
        ids.update(found)
        if len(found) < 50:
            break
    return sorted(ids, reverse=True)


def parse_rom(rom_id):
    url = f'https://hisweet.pro/rom.php?id={rom_id}'
    s = get(url)
    title = re.search(r'<title>(.*?)</title>', s, re.S)
    title = html.unescape(title.group(1).strip()) if title else ''
    packages = []
    for block in re.findall(r'<div class="package">(.*?)</div>\s*(?=<div class="package">|<h2>)', s, re.S):
        h3 = re.search(r'<h3>(.*?)</h3>', block, re.S)
        code = re.search(r'<code>(.*?)</code>', block, re.S)
        link = re.search(r'href="(https?://[^"]+dbankcdn[^"]+)"', block)
        if link:
            packages.append((html.unescape(h3.group(1)).split('·')[0].strip() if h3 else '',
                             html.unescape(code.group(1)).strip() if code else '',
                             html.unescape(link.group(1))))
    if not packages:
        m = re.search(r'"downloadUrl":"(https?://[^"]+dbankcdn[^"]+)"', s)
        if m:
            packages.append(('Base', title, html.unescape(m.group(1))))
    return {'id': rom_id, 'title': title, 'packages': packages}


def verify_row(url, model_hint):
    try:
        status, cr, etag, exp = verify.probe(url)
        if status != 206:
            return None, f'HTTP {status}'
        info = verify.parse_update_info(url) if 'update_full_base.zip' in url else {}
        pi = info.get('packageinfo.mbn') or info.get('package_info') or ''
        model = re.search(r'deviceModel=([^\r\n]+)', pi)
        if model and model_hint and model_hint.split('-')[0] not in model.group(1):
            return None, 'model mismatch'
        size = int(cr.rsplit('/', 1)[1]) if cr and cr.rsplit('/', 1)[-1].isdigit() else None
        return {'status': status, 'etag': etag, 'expires': exp, 'size': size,
                'model': model.group(1) if model else '',
                'version': info.get('VERSION.mbn', '').strip()}, None
    except Exception as e:
        return None, str(e)


def name_from_title(t):
    m = re.search(r'(Huawei|Honor)\s+(.*?)\s+([A-Z][A-Z0-9]*-[A-Z0-9]+)', t)
    return m.group(2).strip() if m else t


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 1276
    ids = index_ids()[:limit]
    print('INDEX_IDS', len(ids), 'max', ids[0] if ids else None, flush=True)
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for r in ex.map(parse_rom, ids):
            if r['packages']:
                rows.append(r)
    print('ROM_PAGES_WITH_LINKS', len(rows), flush=True)

    out = []
    for r in rows:
        mm = re.search(r'([A-Z][A-Z0-9]*-[A-Z0-9]+)', r['title'])
        model = mm.group(1) if mm else ''
        entry = {'rom_id': r['id'], 'title': r['title'], 'model': model, 'packages': []}
        for typ, code, url in r['packages']:
            v, err = verify_row(url, model if typ == 'Base' else '')
            if v:
                entry['packages'].append({'type': typ, 'code': code, 'url': url, **v})
        if entry['packages']:
            out.append(entry)

    dest = os.path.join(ROOT, 'work', 'hisweet_harvest.json')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    json.dump(out, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('VERIFIED_ROMS', len(out), 'VERIFIED_PACKAGES', sum(len(x['packages']) for x in out), '->', dest)

    db = os.path.join(ROOT, 'firmware.json')
    fw = json.load(open(db, encoding='utf-8'))
    known_urls = {x['url'].replace('http://', 'https://', 1) for x in fw}
    known_names = {x['model']: x['name'] for x in fw}
    added = 0
    for r in out:
        for pkg in r['packages']:
            u = pkg['url'].replace('http://', 'https://', 1)
            if u in known_urls:
                continue
            version = parse_version(pkg['version'])[1] or pkg['version']
            if not is_next(version):
                continue
            typ = pkg['type'].lower()
            ptype = {'base': 'full_base', 'cust': 'full_cust', 'preload': 'full_preload'}.get(typ, 'full')
            fw.append({
                'brand': 'honor' if 'Honor' in r['title'] else 'huawei',
                'model': r['model'],
                'name': known_names.get(r['model']) or name_from_title(r['title']),
                'version': version,
                'package_type': ptype,
                'url': u,
                'source': 'hisweet.pro/rom.php?id=' + str(r['rom_id']),
                'captured_at': '2026-12-31',
                'expires_at': None,
                'size': pkg.get('size'),
                'sha256': None,
                'etag': pkg.get('etag'),
                'verified_version': pkg.get('version'),
            })
            known_urls.add(u)
            added += 1
    json.dump(fw, open(db, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('MERGED', added, 'TOTAL', len(fw), '->', db)


if __name__ == '__main__':
    main()