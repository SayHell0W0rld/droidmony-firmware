#!/usr/bin/env python3
"""Verify the firmware URLs in an issue and post (or update) a comment with the result.

Run by .github/workflows/verify-issue.yml on issues (opened, edited).
Needs GITHUB_TOKEN, GITHUB_REPOSITORY, ISSUE_NUMBER in the environment.
Pass --dry-run to check a text file locally and print the comment instead.
"""
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify

API = 'https://api.github.com'
MARK = '<!-- verify-issue -->'
HOSTS = verify.HOSTS


def gh(path, method='GET', body=None):
    token = os.environ.get('GITHUB_TOKEN')
    req = urllib.request.Request(
        API + path, method=method,
        data=json.dumps(body).encode('utf-8') if body is not None else None,
        headers={'Authorization': 'Bearer ' + token, 'Accept': 'application/vnd.github+json',
                 'User-Agent': 'verify-issue', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def extract_urls(text):
    out = []
    for m in re.finditer(r'https?://[^\s<>"\'`\)\]]+', text):
        u = m.group(0).rstrip('.,;')
        host = u.split('/')[2].split(':')[0].lower()
        if any(host == h or host.endswith('.' + h) for h in HOSTS) and u not in out:
            out.append(u)
    return out


def check(url):
    try:
        status, cr, etag, exp = verify.probe(url)
    except Exception as e:
        return ['- ❌ `%s`' % url, '  - 请求失败：%s' % e]
    if status != 206:
        return ['- ❌ `%s`' % url, '  - HTTP %s' % status]
    out = ['- ✅ `%s`' % url]
    try:
        size = int(cr.rsplit('/', 1)[1]) if cr and cr.rsplit('/', 1)[-1].isdigit() else None
    except Exception:
        size = None
    out.append('  - HTTP 206 · %.1f GB' % (size / 1e9) if size else '  - HTTP 206')
    try:
        info = verify.parse_update_info(url)
    except Exception as e:
        out.append('  - 读包信息失败：%s' % e)
        return out
    pi = info.get('packageinfo.mbn') or info.get('package_info') or ''
    dm = re.search(r'deviceModel=([^\r\n]+)', pi)
    vc = re.search(r'versionCode=([^\r\n]+)', pi)
    if dm:
        out.append('  - deviceModel: `%s`' % dm.group(1).strip())
    if vc:
        out.append('  - versionCode: `%s`' % vc.group(1).strip())
    if info.get('VERSION.mbn'):
        out.append('  - VERSION.mbn: `%s`' % info['VERSION.mbn'].strip())
    return out


def build_comment(body):
    urls = extract_urls(body or '')
    lines = [MARK, '自动校验结果（`scripts/verify_issue.py`）：', '']
    if not urls:
        lines.append('issue 里没有找到 `dbankcdn.com` / `dbankcdn.cn` / `hicloud.com` / `huawei.com` 的链接。')
        return '\n'.join(lines)
    for u in urls:
        lines += check(u)
        lines.append('')
    lines.append('校验只发 HTTP Range，不下载固件。结果对得上就可以合进 `firmware.json`。')
    return '\n'.join(lines)


def main():
    if len(sys.argv) > 2 and sys.argv[1] == '--dry-run':
        text = open(sys.argv[2], encoding='utf-8').read()
        print(build_comment(text))
        return

    repo = os.environ['GITHUB_REPOSITORY']
    number = os.environ['ISSUE_NUMBER']
    issue = gh('/repos/%s/issues/%s' % (repo, number))
    body = build_comment(issue.get('body') or '')

    comments = gh('/repos/%s/issues/%s/comments?per_page=100' % (repo, number))
    mine = [c for c in comments if MARK in (c.get('body') or '')]
    if mine:
        gh('/repos/%s/issues/comments/%s' % (repo, mine[0]['id']), 'PATCH', {'body': body})
        print('updated comment', mine[0]['id'])
    else:
        r = gh('/repos/%s/issues/%s/comments' % (repo, number), 'POST', {'body': body})
        print('created comment', r.get('id'))


if __name__ == '__main__':
    main()