#!/usr/bin/env python3
"""Re-derive Huawei CDN direct links from Firm Finder v2's encoded firmwards.hash."""
import re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import verify

ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
REV = {c: i for i, c in enumerate(ALPHABET)}

def lzw_decode_3char(text):
    # Firm Finder "firmwards.hash" is LZW-encoded in 3-char alphabet[6-bit] groups.
    if len(text) % 3:
        text = text[:len(text) // 3 * 3]
    words = [bytes([i]) for i in range(256)] + [b'', b'']
    out = bytearray()
    prev = None
    for i in range(0, len(text), 3):
        code = REV[text[i]] | (REV[text[i + 1]] << 6) | (REV[text[i + 2]] << 12)
        if code < 256:
            entry = bytes([code])
        elif code < len(words):
            entry = words[code]
        elif prev is not None and code == len(words):
            entry = prev + prev[:1]
        else:
            raise ValueError(f'bad LZW code {code} at {i} (dict {len(words)})')
        out += entry
        if prev is not None and len(words) < 262143:
            words.append(prev + entry[:1])
        prev = entry
    return bytes(out)

def decode_file(path):
    s = open(path, encoding='ascii').read().strip()
    raw = lzw_decode_3char(s)
    return raw

if __name__ == '__main__':
    for name in sys.argv[1:]:
        raw = decode_file(name)
        urls = re.findall(rb'https?://[^\x00-\x20"\'<>\\]+', raw)
        print(name, 'decoded', len(raw), 'urls', len(urls), 'dbank', sum(b'dbankcdn' in u for u in urls))
        for u in urls[:10]: print(' ', u[:180].decode('latin1'))
