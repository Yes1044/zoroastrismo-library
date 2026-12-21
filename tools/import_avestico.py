#!/usr/bin/env python3
"""Extrae de sources/avestico/ (Peterson, sobre Geldner 1896) los pasajes que Mills no imprime."""
import re, html, json
R = lambda a, b: list(range(a, b + 1))
WANT = {0: R(1,15), 5: [6], 17: R(1,10)+[19], 18: R(2,9), 22: R(5,19), 23: [5],
        24: R(10,13)+[27,28]+R(32,34), 27: R(3,5)+R(8,12)}
ch = {}
for f in ('y0to8', 'y13to27'):
    s = open('sources/avestico/%s.htm' % f, encoding='utf-8', errors='replace').read()
    parts = re.split(r'(?is)<h3[^>]*>(.*?)</h3>', s)
    for h, body in zip(parts[1::2], parts[2::2]):
        n = int(re.search(r'\d+', h).group())
        d = ch.setdefault(n, {})
        for lab, t in re.findall(r'(?is)<dt>\s*(\d+)\s*<dd>(.*?)(?=<dt>|</dl>)', body):
            t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
            d[int(lab)] = ' '.join(t.split())
out = {}
for n, l in WANT.items():
    miss = [i for i in l if not ch.get(n, {}).get(i)]
    assert not miss, (n, miss)
    out[str(n)] = [[i, ch[n][i]] for i in l]
json.dump(out, open('content/avestico.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in out.items()}, sum(map(len, out.values())))
