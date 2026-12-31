#!/usr/bin/env python3
"""Verify Huawei firmware links with HTTP Range (no full download)."""
import argparse
import concurrent.futures
import json
import os
import re
import ssl
import struct
import sys
import urllib.error
import urllib.parse
import urllib.request
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, 'firmware.json')
HOSTS = ('dbankcdn.com', 'dbankcdn.cn', 'hicloud.com', 'huawei.com')
CTX = ssl._create_unverified_context()  # Windows proxy MITM cert may be expired


def normalize(url: str) -> str:
    u = urllib.parse.urlparse(url)
    if u.scheme not in ('http', 'https') or not any(u.hostname == h or u.hostname.endswith('.' + h) for h in HOSTS):
        raise ValueError('not a Huawei CDN URL: ' + url)
    return 'https://' + u.hostname + u.path + ('?' + u.query if u.query else '')


def probe(url: str):
    req = urllib.request.Request(normalize(url), headers={'Range': 'bytes=0-0', 'Accept-Encoding': 'identity'}, method='GET')
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            return r.status, r.headers.get('Content-Range'), r.headers.get('ETag'), r.headers.get('X-CCDN-Expires')
    except urllib.error.HTTPError as e:
        return e.code, None, None, None


def parse_update_info(url: str):
    """Read packageinfo.mbn + VERSION.mbn from remote zip using tiny HTTP Range reads."""
    for tail_size in (65536, 1048576):
        req0 = urllib.request.Request(normalize(url), headers={'Range': f'bytes=-{tail_size}', 'Accept-Encoding': 'identity'})
        with urllib.request.urlopen(req0, timeout=30, context=CTX) as r:
            tail = r.read()
            cr = r.headers.get('Content-Range', '')
        total = int(cr.rsplit('/', 1)[1]) if '/' in cr else None
        e = len(tail) - 22
        while e >= 0 and tail[e:e + 4] != b'PK\x05\x06':
            e -= 1
        if e < 0:
            continue
        cd_size = int.from_bytes(tail[e + 12:e + 16], 'little')
        cd_off = int.from_bytes(tail[e + 16:e + 20], 'little')
        if cd_off == 0xffffffff:
            z = tail.rfind(b'PK\x06\x06')
            if z < 0:
                continue
            cd_off = int.from_bytes(tail[z + 48:z + 56], 'little')
            cd_size = int.from_bytes(tail[z + 40:z + 48], 'little')
        tail_start = total - len(tail) if total else 0
        off = cd_off - tail_start
        if off < 0 or off + cd_size > len(tail):
            continue
        break
    else:
        return {}
    out = {}
    p = 0
    while off + p + 46 <= len(tail) and tail[off + p:off + p + 4] == b'PK\x01\x02':
        method = int.from_bytes(tail[off + p + 10:off + p + 12], 'little')
        comp = int.from_bytes(tail[off + p + 20:off + p + 24], 'little')
        uncomp = int.from_bytes(tail[off + p + 24:off + p + 28], 'little')
        nl, xl, cl = struct.unpack_from('<HHH', tail, off + p + 28)
        name = tail[off + p + 46:off + p + 46 + nl].decode('utf-8', 'replace')
        local = int.from_bytes(tail[off + p + 42:off + p + 46], 'little')
        if local == 0xffffffff or comp == 0xffffffff:
            # ZIP64: sizes/offset live in the 0x0001 extra field, in this order.
            extra = tail[off + p + 46 + nl:off + p + 46 + nl + xl]
            q = 0
            while q + 4 <= len(extra):
                hid = int.from_bytes(extra[q:q + 2], 'little')
                hsz = int.from_bytes(extra[q + 2:q + 4], 'little')
                if hid == 0x0001:
                    body = extra[q + 4:q + 4 + hsz]
                    j = 0
                    if uncomp == 0xffffffff:
                        j += 8
                    if comp == 0xffffffff and j + 8 <= len(body):
                        comp = int.from_bytes(body[j:j + 8], 'little')
                        j += 8
                    if local == 0xffffffff and j + 8 <= len(body):
                        local = int.from_bytes(body[j:j + 8], 'little')
                    break
                q += 4 + hsz
        if name in ('packageinfo.mbn', 'package_info', 'VERSION.mbn'):
            h = tail[local - tail_start:local - tail_start + 30] if total and local >= tail_start else None
            if h is None or h[:4] != b'PK\x03\x04':
                with urllib.request.urlopen(urllib.request.Request(normalize(url), headers={'Range': f'bytes={local}-{local + 29}'}), timeout=20, context=CTX) as r:
                    h = r.read()
            nlen = int.from_bytes(h[26:28], 'little')
            elen = int.from_bytes(h[28:30], 'little')
            body_at = local + 30 + nlen + elen
            with urllib.request.urlopen(urllib.request.Request(normalize(url), headers={'Range': f'bytes={body_at}-{body_at + comp - 1}'}), timeout=20, context=CTX) as r:
                body = r.read()
            text = zlib.decompress(body, -15).decode('utf-8', 'replace') if method == 8 else body.decode('utf-8', 'replace')
            out[name] = text.strip()
        p += 46 + nl + xl + cl
    return out


def check(row):
    try:
        status, cr, etag, exp = probe(row['url'])
        info = parse_update_info(row['url']) if status == 206 else {}
        pi = info.get('packageinfo.mbn') or info.get('package_info') or ''
        model = re.search(r'deviceModel=([^\r\n]+)', pi)
        code = re.search(r'versionCode=([^\r\n]+)', pi)
        ver = info.get('VERSION.mbn', '')
        total = int(cr.rsplit('/', 1)[1]) if cr and '/' in cr else None
        size_ok = not row.get('size') or total == row['size']
        ok = (status == 206 and size_ok
              and (not model or any(m in model.group(1).split(';') for m in row['model'].split(';'))))
        line = (f"{'OK  ' if ok else 'FAIL'} {row['model']} {row['version']} {status} {cr} "
                f"ETag={etag} Expires={exp} {ver}")
        if not size_ok:
            line += f" SIZE {total} != {row['size']}"
        return ok, line
    except Exception as e:
        return False, f"ERR  {row['model']} {row['version']} {e}"


def check_url(url):
    status, cr, etag, exp = probe(url)
    print('status:', status)
    print('Content-Range:', cr)
    print('ETag:', etag)
    print('X-CCDN-Expires:', exp)
    if status != 206:
        return 1
    info = parse_update_info(url)
    for name, text in info.items():
        print('==', name)
        print(text)
    return 0


def main():
    ap = argparse.ArgumentParser(description='Verify firmware links with HTTP Range.')
    ap.add_argument('--workers', type=int, default=8)
    ap.add_argument('--limit', type=int, default=0, help='check only the first N rows')
    ap.add_argument('--url', help='check one URL and print what the package says about itself')
    args = ap.parse_args()

    if args.url:
        sys.exit(check_url(args.url))

    data = json.load(open(DB, encoding='utf-8'))
    if args.limit:
        data = data[:args.limit]
    bad = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for ok, line in ex.map(check, data):
            print(line, flush=True)
            if not ok:
                bad += 1
    print(f'checked {len(data)} links, {len(data) - bad} ok, {bad} failed')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()