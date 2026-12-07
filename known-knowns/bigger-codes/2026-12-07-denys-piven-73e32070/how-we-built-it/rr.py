"""Ruin and recreate for any A(n,d,w): drop the code words matching a random coordinate
pattern, list every weight-w word compatible with the rest (cwc, K=0), re-solve the
region with ILS (mis2), keep equal or larger results.
Usage: rr.py n d w code.txt out.txt seed trials work_dir [region_frac] [secs]"""
import sys, subprocess, random, os, time
n, d, w = map(int, sys.argv[1:4]); code, out, seed, trials, W = sys.argv[4], sys.argv[5], int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
frac = float(sys.argv[9]) if len(sys.argv) > 9 else 0.25; secs = sys.argv[10] if len(sys.argv) > 10 else '5'
here = os.path.dirname(os.path.abspath(__file__)); t = w - d // 2
os.makedirs(W, exist_ok=True); random.seed(seed)
C = [int(l.split()[0], 16) for l in open(code) if l.strip() and not l.startswith('$')]
best = len(C); start = best
for trial in range(trials):
    # region: words containing coordinate set P, grow P until the region is ~frac of the code
    pats = list(range(n)); random.shuffle(pats)
    i = pats[0]; R = [x for x in C if x >> i & 1]
    for j in pats[1:]:
        if len(R) <= frac * len(C): break
        R2 = [x for x in R if (x >> j & 1) == random.randrange(2)]
        if len(R2) >= 2: R = R2
    Rs = set(R); F = [x for x in C if x not in Rs]
    open(f'{W}/fix.txt', 'w').write(''.join('%08X\n' % x for x in F))
    subprocess.run([f'{here}/cwc', str(n), str(d), str(w), f'{W}/fix.txt', '0', f'{W}/free.txt'], capture_output=True)
    free = [int(l.split()[0], 16) for l in open(f'{W}/free.txt')]
    if len(free) > 60000: print(trial, 'skip', len(R), len(free), flush=True); continue
    open(f'{W}/g.txt', 'w').write(''.join('%08X\n' % x for x in R) + ''.join('%08X\n' % x for x in free))
    r = subprocess.run([f'{here}/mis2', f'{W}/g.txt', str(len(R)), '1000000000000', str(trial + 1), f'{W}/o.txt', str(t), secs], capture_output=True, text=True)
    m = int(r.stdout.split()[-1])
    newR = [int(l, 16) for l in open(f'{W}/o.txt') if not l.startswith('$')] if os.path.exists(f'{W}/o.txt') else []
    if len(newR) >= len(R): C = F + newR
    print(trial, '|R|', len(R), 'free', len(free), 'MIS', m, 'size', len(C), flush=True)
    if len(C) > best:
        best = len(C)
        open(out, 'w').write('$BASE=16\n' + ''.join('%08X\n' % x for x in sorted(C)))
        print('IMPROVED', start, '->', best, flush=True)
