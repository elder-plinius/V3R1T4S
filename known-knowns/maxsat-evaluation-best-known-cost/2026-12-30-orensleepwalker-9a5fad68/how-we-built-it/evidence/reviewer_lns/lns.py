# Own LNS: exact re-solve (CP-SAT) of BFS regions of the slot conflict graph, from a start assignment.
# usage: lns.py graph.g start(.sol/.sol.xz with signed literals, or MSE log .o/.o.xz with v 0101 line) seconds seed out.sol [Kmin Kmax]
import sys, struct, lzma, random, time
import numpy as np
from ortools.sat.python import cp_model
gp, sp, secs, seed, outp = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
Kmin = int(sys.argv[6]) if len(sys.argv) > 6 else 80; Kmax = int(sys.argv[7]) if len(sys.argv) > 7 else 400
b = open(gp, 'rb').read(); n = struct.unpack('<i', b[:4])[0]; m = struct.unpack('<q', b[4:12])[0]; o = 12
w = np.frombuffer(b, dtype=np.int64, count=n+1, offset=o); o += 8*(n+1)
fl = np.frombuffer(b, dtype=np.uint8, count=n+1, offset=o); o += n+1
st = np.frombuffer(b, dtype=np.int64, count=n+2, offset=o); o += 8*(n+2)
adj = np.frombuffer(b, dtype=np.int32, count=m, offset=o)
soft = (fl & 1) == 1; bad = (fl & 2) == 2; ok = soft & ~bad
op = (lambda p: lzma.open(p, 'rt')) if sp.endswith('.xz') else (lambda p: open(p))
A = np.zeros(n+1, dtype=bool)
with op(sp) as f:
    for line in f:
        if not line.startswith('v'): continue
        t = line[1:].split()
        if t and all(c in '01' for c in ''.join(t)):
            s = ''.join(t); A[1:min(n, len(s))+1] = np.frombuffer(s[:n].encode(), dtype=np.uint8) == ord('1')
        else:
            for x in t:
                x = int(x)
                if 0 < x <= n: A[x] = True
A &= ok
def nb(v): return adj[st[v]:st[v+1]]
viol = sum(1 for v in np.nonzero(A)[0] if A[nb(v)].any())
total = int(w[soft].sum()); cost = total - int(w[A].sum())
print('start cost', cost, 'viol', viol, flush=True)
assert viol == 0
rng = random.Random(seed); okv = np.nonzero(ok)[0]
t0 = time.time(); it = 0; imp = 0; start = cost
while time.time() - t0 < secs:
    it += 1; K = rng.randint(Kmin, Kmax)
    s0 = int(okv[rng.randrange(len(okv))]); R = [s0]; inR = {s0}; q = 0
    while q < len(R) and len(R) < K:
        v = R[q]; q += 1
        nbs = list(nb(v)); rng.shuffle(nbs)
        for u in nbs:
            u = int(u)
            if ok[u] and u not in inR:
                inR.add(u); R.append(u)
                if len(R) >= K: break
    free = []
    for v in R:
        ex = False
        for u in nb(v):
            if A[u] and int(u) not in inR: ex = True; break
        if not ex: free.append(v)
    old = int(sum(int(w[v]) for v in R if A[v]))
    mdl = cp_model.CpModel(); X = {v: mdl.NewBoolVar('') for v in free}
    for v in free:
        for u in nb(v):
            u = int(u)
            if u in X and u > v: mdl.AddBoolOr([X[v].Not(), X[u].Not()])
    # random tiny tie-break to move on plateaus
    mdl.Maximize(sum((int(w[v]) * 1024 + rng.randint(0, 3)) * X[v] for v in free))
    for v in free: mdl.AddHint(X[v], bool(A[v]))
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = 3.0; sol.parameters.num_workers = 1; sol.parameters.random_seed = rng.randint(0, 10**6)
    r = sol.Solve(mdl)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): continue
    new = sum(int(w[v]) for v in free if sol.Value(X[v]))
    if new >= old:
        for v in R: A[v] = False
        for v in free:
            if sol.Value(X[v]): A[v] = True
        if new > old:
            cost -= new - old; imp += 1
            print(f'{time.time()-t0:.0f}s it {it} cost {cost}', flush=True)
print('done iters', it, 'improvements', imp, 'start', start, 'final', cost, flush=True)
viol = sum(1 for v in np.nonzero(A)[0] if A[nb(v)].any()); print('final viol', viol)
with open(outp, 'w') as f: f.write('v ' + ' '.join(str(v) for v in np.nonzero(A)[0]) + '\n')
