"""Generate profile chains (float search, untrusted) for bound.py.
Every generated profile is verified strictly by bound.py in Arb ball arithmetic.
Usage: python3 make_chains.py N out.json [workers]"""
import sys, json, math, os
from fractions import Fraction as F
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

M = 10.0 / 3.0

class Grid:
    def __init__(self, n):
        self.n = n
        self.s = np.linspace(10.0, 20.0, n + 1)
        self.D = 1.0 / self.s[:-1] - 1.0 / self.s[1:]
        self.L = np.log(self.s[1:] / self.s[:-1])

_HERE = os.path.dirname(os.path.abspath(__file__))
for _cand in (os.path.join(_HERE, '..', 'result', 'checker'), os.path.join(_HERE, '..', 'verify-it-yourself'), _HERE):
    if os.path.exists(os.path.join(_cand, 'bound.py')):
        sys.path.insert(0, _cand)
        break
import bound as B

def pref_float(vk, hk):
    if vk > 141:
        return None
    res = B.prefs(vk, hk)
    if res is None:
        return None
    return float(res[0].upper()), float(res[1].upper())

def abel_float(t, da, Acap, lo_i, hi_i):
    best = math.inf
    for m in range(lo_i, hi_i + 2):
        if m <= hi_i:
            val = t[m] * Acap + float(np.sum((t[lo_i:m] - t[m]) * da[lo_i:m]))
        else:
            val = float(np.sum(t[lo_i:hi_i + 1] * da[lo_i:hi_i + 1]))
        if val < best:
            best = val
    return math.exp(best)

def coeffs_float(G, psi, elo):
    n = G.n
    v = np.sinh(psi); t = np.tanh(psi)
    c = np.zeros(n); e = np.zeros(n)
    X = 0.0; J = 0.0
    for j in range(n - 1, -1, -1):
        X += 2.0 * v[j] * v[j] * G.L[j]
        c[j] = math.sqrt(1.0 + v[j] * v[j]) * math.exp(X)
        J += c[j] * G.D[j]
        f = 2.0 / 3.0 - 2.0 * M * J
        lo = max(f, elo)
        if lo <= 1e-6:
            return None
        e[j] = lo
    hlo = np.maximum(e, 1.0 - 2.0 * M / G.s[:-1])
    P = [pref_float(math.floor(v[j] * 100.0) + 1, math.floor(hlo[j] * 100.0)) for j in range(n)]
    D = 1.0 / np.sqrt(hlo * e)
    inv_q = 1.0 / np.sqrt(hlo)
    inv_E = 1.0 / np.sqrt(e)
    da = M * c * D * G.D
    A0 = 0.5 * math.log((2.0 / 3.0) / e[0])
    KY = np.array([abel_float(t, da, A0, 0, j) for j in range(n)])
    KZ = np.array([abel_float(t, da, 0.5 * math.log((2.0 / 3.0) / e[j]), j, n - 1) for j in range(n)])
    th = np.minimum(1.0, KZ / c) * (1.0 - 1e-12)
    return dict(k=1.0 + t, c=c, e=e, hlo=hlo, D=D, inv_q=inv_q, inv_E=inv_E, P=P, KY=KY, KZ=KZ, th=th, floor0=2.0/3.0 - 2.0*M*J)

def solve_lp(G, C, elo, ehi, k0, outer=False):
    n = G.n; g = lambda i: n + 1 + i
    nv = 2 * (n + 1); nf = n - k0
    I = []; J = []; V = []; b = []; rid = 0
    def add(dd, rhs):
        nonlocal rid
        for k, val in dd.items(): I.append(rid); J.append(k); V.append(val)
        b.append(rhs); rid += 1
    for i in range(n):
        add({i: 1.0, i + 1: -1.0}, 0.0)
        add({g(i): 1.0, g(i + 1): -1.0}, 0.0)
    for i in range(k0 if outer else 0, n):
        dd = {i: 1.0}
        for l in range(i, n): dd[g(l + 1)] = -G.s[i] * M * C['c'][l] * G.D[l]
        add(dd, G.s[i] / 6.0)
        add({i: 1.0}, G.s[i] * (1.0 - elo) / 2.0)
    if not outer:
        add({g(l + 1): -2.0 * M * C['c'][l] * G.D[l] for l in range(n)}, -(2.0 / 3.0 - ehi))
    def addT(dd, l, w):
        dd[l + 1] = dd.get(l + 1, 0.0) + w * (1.0 / G.s[l + 1] + 2.0 * G.D[l])
        dd[l] = dd.get(l, 0.0) - w / G.s[l]
    for j in range(k0, n):
        Dj = C['D'][j]
        if not outer:
            dd = {nv + j - k0: 1.0}
            for l in range(j + 1): addT(dd, l, -Dj * G.L[j] * C['KY'][j] * C['k'][l])
            dd[g(j + 1)] = -Dj * M * C['c'][j] * G.D[j]
            add(dd, 0.0)
        dd = {nv + j - k0: 1.0}
        for l in range(j, n): addT(dd, l, -Dj * G.L[j] * C['KZ'][j] * C['k'][l])
        dd[g(j)] = Dj * M * C['th'][j] * G.D[j]
        add(dd, Dj * G.L[j] * C['KZ'][j] * M / 20.0)
        if C['P'][j] is not None:
            P2, P1 = C['P'][j]
            z = P2 * C['inv_q'][j]
            add({nv + j - k0: 1.0, g(j + 1): -P1 * M * C['c'][j] * C['inv_E'][j] * G.D[j],
                 j + 1: -(z / G.s[j + 1] + (z - 1.0) * G.D[j]), j: z / G.s[j]}, 0.0)
    m0 = M if (outer and k0 == 0) else 0.0
    bd = [(0, m0)] + [(0, M)] * (n - 1) + [(M, M)] + [(0, 1)] * (n + 1) + [(0, None)] * nf
    cost = np.zeros(nv + nf); cost[nv:] = -1.0
    res = linprog(cost, A_ub=coo_matrix((V, (I, J)), shape=(rid, nv + nf)).tocsr(), b_ub=b, bounds=bd, method='highs')
    if res.status != 0:
        return None
    return -res.fun

def march_init(G, elo, ehi, margin=1e-3):
    """Build valid first profile psi[n-1..0] marching inward from R2."""
    n = G.n
    psi = np.full(n, 0.01)
    # March inward from j = n-1 to 0, finding psi[j] > lpbound(..., outer=True)
    for j in range(n - 1, -1, -1):
        # Set cells 0..j temporarily to candidate val (nonincreasing)
        lo_v = psi[j + 1] if j + 1 < n else 1e-4
        val = max(lo_v, 0.02)
        ok = False
        for _ in range(30):
            psi[:j + 1] = val
            if math.sinh(psi[0])**2 >= 1.98:
                return None, j
            C = coeffs_float(G, psi, elo)
            if C is None:
                return None, j
            v = solve_lp(G, C, elo, ehi, j, outer=True)
            if v is None:
                return None, j
            need = max(lo_v, v + margin)
            if val >= need and v < val - 0.5 * margin:
                ok = True
                break
            val = max(need, val * 1.02 + margin)
        if not ok:
            return None, j
        psi[j] = val
    # Final nonincreasing pass + verify all march cells
    psi = np.maximum.accumulate(psi[::-1])[::-1]
    C = coeffs_float(G, psi, elo)
    if C is None:
        return None, -1
    for j in range(n - 1, -1, -1):
        v = solve_lp(G, C, elo, ehi, j, outer=True)
        if v is None or v >= psi[j] - 2e-4:
            return None, j
    return psi, None

def q6(p):
    return [str(F(int(math.ceil(x * 10**6)), 10**6)) for x in p]

def job(a):
    n, lo_q, hi_q, ein_q = a
    lo = float(F(lo_q)); hi = float(F(hi_q)); ein = float(F(ein_q))
    G = Grid(n)
    psi, bad = march_init(G, lo, hi, margin=1.5e-3)
    if psi is None:
        return dict(lo_q=lo_q, hi_q=hi_q, ein_q=ein_q, chain=None, bad=bad)
    ch = [q6(psi)]
    cur = np.array([float(F(x)) for x in ch[0]])
    for k in range(10):
        C = coeffs_float(G, cur, lo)
        if C is None:
            return dict(lo_q=lo_q, hi_q=hi_q, ein_q=ein_q, chain=None, bad='no_floor')
        if C['floor0'] > hi + 2e-4:
            break  # EMPTY bin certified by floor!
        new = cur.copy()
        for j in range(n):
            v = solve_lp(G, C, lo, ein, j, outer=False)
            if v is None:
                return dict(lo_q=lo_q, hi_q=hi_q, ein_q=ein_q, chain=None, bad=f'lp_fail_{k}_{j}')
            # Generous safety margin so independent coarse-box Arb verifiers also pass!
            new[j] = min(cur[j], v * 1.0005 + 1.5e-4)
        new = np.minimum(np.maximum.accumulate(new[::-1])[::-1], cur)
        s = q6(new)
        f = np.array([float(F(x)) for x in s])
        # Ensure monotone decrease relative to cur
        f = np.minimum(f, cur)
        s = [str(F(int(round(x * 10**6)), 10**6)) for x in f]
        done = (cur[0] - f[0]) < 1.5e-4
        cur = f
        ch.append(s)
        if done:
            break
    return dict(lo_q=lo_q, hi_q=hi_q, ein_q=ein_q, chain=ch)

if __name__ == '__main__':
    n = int(sys.argv[1])
    out = sys.argv[2]
    W = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    # Edges covering (0, 2/3]: 0, 32/100, ..., 50/100, 101/200..115/200, 58/100..65/100, 2/3
    ed = ['2/3']
    for k in range(65, 57, -1):
        ed.append(f'{k}/100')
    for k in range(115, 99, -1):
        ed.append(f'{k}/200' if k % 2 else f'{k//2}/100')
    for k in range(49, 31, -1):
        ed.append(f'{k}/100')
    ed.append('0')
    tasks = [(n, l, h, '2/3' if l in ('0', '32/100') else h) for l, h in zip(ed[1:], ed[:-1])]
    with Pool(W) as P:
        bins = P.map(job, tasks, chunksize=1)
    json.dump(dict(n=n, bins=bins), open(out, 'w'))
    worst = 0.0
    for b in bins:
        c = b['chain']
        if c is None:
            print(b['lo_q'], b['hi_q'], 'FAILED:', b.get('bad'))
        else:
            val = math.sqrt(float(F(b['hi_q']))) * math.sinh(float(F(c[-1][0])))
            if b['lo_q'] != '0':
                worst = max(worst, val)
            print(f"{b['lo_q']:>7s} {b['hi_q']:>7s}  profiles={len(c):2d}  est_beta={val:.6f}", flush=True)
    print(f"DONE n={n} bins={len(bins)} max_est_beta={worst:.6f} size={os.path.getsize(out)} bytes")
