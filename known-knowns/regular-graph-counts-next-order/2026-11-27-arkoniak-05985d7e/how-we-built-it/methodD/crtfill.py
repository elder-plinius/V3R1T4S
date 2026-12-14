#!/usr/bin/env python3
"""Fill the ERR/TIMEOUT types of a ddsum cell by crtF (CRT over small Mersenne primes, 16 B svdp values).
usage: crtfill.py D N OUTDIR [TCAP]  -> for each type whose last row in OUTDIR/DdD_NN_lane{0,1}.txt is ERR/TIMEOUT, appends
'partition;F;-1;Donly;seconds' to that lane file (the following ddsum item then finds the cell complete and runs dsumcheck)."""
import sys, os, time, signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crtF
from math import comb
d, N, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; tcap = int(sys.argv[4]) if len(sys.argv) > 4 else 0
todo = []
for L in (0, 1):
    fn = os.path.join(out, f'Dd{d}_N{N}_lane{L}.txt'); last = {}
    if not os.path.exists(fn): continue
    for ln in open(fn):
        f = ln.split(';')
        if len(f) >= 4: last[f[0]] = f[3]
    todo += [(fn, p) for p, st in last.items() if st in ('ERR', 'TIMEOUT')]
print(f'crtfill d={d} N={N} todo={len(todo)}', flush=True)
def _al(*_): raise TimeoutError()
signal.signal(signal.SIGALRM, _al)
bad = 0
for fn, p in todo:
    lam = tuple(map(int, p.split())); t = time.time()
    try:
        signal.alarm(tcap)
        x, M = crtF.crt([(crtF.F_mod(lam, d, P), P) for P in crtF.primes_for(N, d)]); signal.alarm(0)
        assert 2 * comb(N * (N - 1) // 2, d * N // 2) < M
        with open(fn, 'a') as fo: fo.write(f'{p};{x};-1;Donly;{time.time()-t:.3f}\n')
        print(f'done {p} {time.time()-t:.1f}s', flush=True)
    except (MemoryError, TimeoutError, RuntimeError) as e:
        signal.alarm(0); bad += 1; print(f'fail {p} {type(e).__name__} {time.time()-t:.1f}s', flush=True)
sys.exit(1 if bad else 0)
