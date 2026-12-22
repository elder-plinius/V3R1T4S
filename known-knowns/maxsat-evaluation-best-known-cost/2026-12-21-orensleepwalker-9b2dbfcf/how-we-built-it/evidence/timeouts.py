"""What do the numbers mean that a solver printed when it timed out (S = N/A, T = TO) in the MSE 2014 and 2016 complete-track tables?
For every solver: its timeout values on files whose optimum was proved by another solver (in either table; Eva500a and maxino16 are not
used as provers). A value taken from an answer can never be below the optimum. Run from anywhere: python3 timeouts.py"""
import re, html, lzma, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'old-evaluations/')
def load(p):
    t = lzma.open(p, 'rt', errors='replace').read(); rows = re.findall(r'<tr[^>]*>(.*?)</tr>', t, re.S)
    cell = lambda r: [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', c))).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)]
    H = max((cell(r) for r in rows[:60]), key=len); d = {}
    for r in rows:
        c = cell(r)
        if len(c) == len(H) and c[0] and c[0] != H[0]:
            d[c[0]] = {H[i]: m.groups() for i, x in enumerate(c) if i > 0 and H[i] != 'Best solver' and (m := re.search(r'S = (\S+?) ?O = (\S+?) ?T = ?(\S+)', x))}
    return d
T = {y: load(D + f'{y}-complete-pms-industrial-table.html.xz') for y in ('2014', '2016')}
opt = {}
for d in T.values():
    for f, v in d.items():
        for s, (st, o, _) in v.items():
            if st == 'OPT' and o.isdigit() and not s.startswith(('Eva500a', 'maxino')): opt.setdefault(f, set()).add(int(o))
print('files with a proved optimum:', len(opt), '; with two different proved optima:', sum(len(x) > 1 for x in opt.values()))
print('timeout values against the proved optimum, per solver:')
for y, d in T.items():
    for s in sorted({s for v in d.values() for s in v}):
        n = [0, 0, 0]
        for f, v in d.items():
            if s in v and v[s][0] != 'OPT' and v[s][1].isdigit() and f in opt:
                a, b = int(v[s][1]), min(opt[f]); n[(a > b) - (a < b) + 1] += 1
        if sum(n): print(f'  {y} {s:14} below {n[0]:4}  equal {n[1]:4}  above {n[2]:4}')
print('all values printed for the two files of the claim:')
for y, d in T.items():
    for f in ('atcoss_mesat_15.wcnf', 'atcoss_sugar_15.wcnf'): print(' ', y, f, {s: x for s, x in d[f].items() if x[1].isdigit()})
for y in ('2014', '2016'):
    t = lzma.open(D + f'{y}-incomplete-pms-industrial-table.html.xz', 'rt', errors='replace').read()
    for f in ('atcoss_mesat_15.wcnf', 'atcoss_sugar_15.wcnf'):
        r = [x for x in re.findall(r'<tr[^>]*>(.*?)</tr>', t, re.S) if f in x]; assert len(r) == 1
        print(' ', y, 'incomplete track', f, 'numeric values:', re.findall(r'O = (\d+)', re.sub('<[^>]+>', '', r[0])))
