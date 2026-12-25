"""Find low-coherence packings of n lines in C^d that are unions of orbits of diag(1,w,w^2,..), w=exp(2 pi i/m).

Starts from random points only. Three stages: random restarts, basin hopping on the orbit representatives,
then kicks and relaxation of all n vectors without the symmetry.
usage: python find_packing.py OUT.txt SECONDS SEED THREADS [d n m]     (default 4 64 4)
Needs numpy and numba. Results depend on the seed, the number of threads and the machine; the package's claim
rests on the object file and the checker, not on this script."""
import sys, time, threading, numpy as np
from concurrent.futures import ThreadPoolExecutor
from engine import descend, expand, coh2
out, T, seed, TH = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
d, n, m = map(int, sys.argv[5:8]) if len(sys.argv) > 7 else (4, 64, 4)
k = n//m; assert k*m == n and m >= d, 'this script handles free orbits with distinct weights only'
W = np.zeros((m, d, 2)); t = 2*np.pi*np.outer(np.arange(m), np.arange(d))/m; W[:, :, 0] = np.cos(t); W[:, :, 1] = np.sin(t)
W1 = np.stack([np.ones((1, d)), np.zeros((1, d))], 2); M, M1 = np.ones((k, d)), np.ones((n, d))
A = (np.array([20., 80, 300, 1200, 5000]), np.array([60, 60, 80, 120, 150])); B = (np.array([3e4, 2e5, 1.5e6, 1e7]), np.array([200, 250, 300, 400]))
C = (np.array([3e3, 3e4, 3e5, 3e6, 3e7]), np.array([200, 250, 300, 400, 500]))
best = [9.0, None]; lock = threading.Lock(); t0 = time.time()
def sym(x, cut):                       # relax representatives; stop early if clearly worse than cut
    if descend(x, k, 0, d, m, W, M, *A, cut**2, 1000.)[2] < 5: return 9.0
    return descend(x, k, 0, d, m, W, M, *B, 9., 1e18)[0]**.5
def note(c, x, tag):
    with lock:
        if c < best[0] - 1e-10: best[0], best[1] = c, x.copy(); print('%.0fs %s %.10f' % (time.time()-t0, tag, c), flush=True)
def worker(i):
    rng = np.random.default_rng([seed, i])
    while time.time()-t0 < .4*T:
        x = rng.normal(size=(k, 2*d)); c = sym(x, min(best[0], 9.)*1.002); note(c, x, 'restart')
    while time.time()-t0 < .8*T:
        c0, x = best[0], best[1].copy()
        if rng.random() < .65: x[rng.integers(0, k, rng.integers(1, 4))] = rng.normal(size=(1, 2*d))
        else: x += 10**rng.uniform(-1.6, -.4)*rng.normal(size=x.shape)
        c = sym(x, c0*1.0015); note(c, x, 'hop')
with ThreadPoolExecutor(TH) as ex: list(ex.map(worker, range(TH)))
X = expand(best[1], k, 0, d, m, W); cur = coh2(X, d)**.5; rng = np.random.default_rng([seed, 999])
while time.time()-t0 < T:
    Y = np.ascontiguousarray(X + 10**rng.uniform(-4, -1.3)*rng.normal(size=X.shape)); descend(Y, n, 0, d, 1, W1, M1, *C, 9., 1e18); c = coh2(Y, d)**.5
    if c < cur - 1e-11: X, cur = Y.copy(), c; print('%.0fs full %.12f' % (time.time()-t0, c), flush=True)
R = X/np.linalg.norm(X, axis=1, keepdims=True)
open(out, 'w', newline='\n').write(''.join('%.17e\n' % v for v in np.r_[R[:, :d].ravel(), R[:, d:].ravel()])); print('coherence %.12f written to %s' % (cur, out))
