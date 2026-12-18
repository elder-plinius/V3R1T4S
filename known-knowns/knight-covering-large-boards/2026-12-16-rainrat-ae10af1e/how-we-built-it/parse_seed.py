#!/usr/bin/env python3
"""Fetch the public Contest Center 35x35 page once and print its minimum knight set."""
import re, sys, urllib.request
from collections import Counter
URL = 'https://www.contestcen.com/kn35.htm'
R = C = 35
req = urllib.request.Request(URL, headers={'User-Agent': 'V3R1T4S'})
with urllib.request.urlopen(req, timeout=30) as r:
    h = r.read().decode('utf-8', 'replace')
best = None
for t in re.findall(r'<table\b[^>]*>.*?</table>', h, re.S | re.I):
    rows = []
    for row in re.findall(r'<tr\b[^>]*>(.*?)</tr>', t, re.S | re.I):
        cells = re.findall(r'<td\b[^>]*>(.*?)</td>', row, re.S | re.I)
        src = [re.search(r'src="([^"]+)"', c).group(1) if 'src="' in c else None for c in cells]
        if len(src) == C:
            rows.append(src)
    if len(rows) != R:
        continue
    flat = [x for row in rows for x in row]
    bg = Counter(flat).most_common(1)[0][0]
    ks = sorted((r, c) for r in range(R) for c in range(C) if rows[r][c] != bg)
    if best is None or len(ks) < len(best):
        best = ks
if best is None:
    sys.exit('could not parse a 35x35 table')
for r, c in best:
    print(r, c)
