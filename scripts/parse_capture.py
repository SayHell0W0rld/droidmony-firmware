import re, json, sys, os
text = open(sys.argv[1], encoding='utf-8', errors='replace').read()
urls = sorted(set(re.findall(r'https?://[^\s"\'<>\\]+', text)))
fw = sorted(set(u for u in urls if 'dbankcdn' in u or 'filelist.xml' in u))
print('ALL_URLS', len(urls), 'FIRMWARE_URLS', len(fw))
for u in fw:
    print(u)
