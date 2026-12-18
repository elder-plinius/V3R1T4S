"""Certified part of PROOF.md (Sections 5-7), in Arb ball arithmetic (python-flint).
Usage: python3 bound.py chains.json [B_num B_den] [workers] [prec_bits]
chains.json holds only the rational profiles psibar. LP multipliers come from scipy/HiGHS and are
NOT trusted: they are clipped to >= 0, turned into exact rationals, and the dual bound is recomputed
in Arb. Every cell of every refinement step is certified with ZERO skips. Box edges V_j and H_j are
computed in exact Fraction arithmetic and explicitly certified in Arb."""
import sys, json, math
from fractions import Fraction as F
from functools import lru_cache
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from flint import arb, fmpq, ctx

ctx.prec = 80
M = F(10, 3)

def A(x):
    x = F(x)
    return arb(fmpq(x.numerator, x.denominator))

def up(x):
    """Finite float rigorously certified in Arb to satisfy x <= A(F(f))."""
    f = math.nextafter(float(x.upper()), math.inf)
    while not bool(x <= A(F(f))):
        f = math.nextafter(f, math.inf)
    if not math.isfinite(f):
        raise ValueError('non-finite upper bound')
    return f

def dn(x):
    """Finite float rigorously certified in Arb to satisfy A(F(f)) <= x."""
    f = math.nextafter(float(x.lower()), -math.inf)
    while not bool(A(F(f)) <= x):
        f = math.nextafter(f, -math.inf)
    if not math.isfinite(f):
        raise ValueError('non-finite lower bound')
    return f

def hull(lo, hi):
    return A(lo).union(A(hi))

@lru_cache(maxsize=None)
def prefs(vk, hk):
    """Rigorous upper bounds (P2, P1) for v in [0, vk/100], h in [hk/100, 1];
    returns None if tau^3 - delta > 0 is not proved on every sub-box."""
    nv = max(2, 2 * vk)
    nh = max(8, (100 - hk) // 2)
    P2 = arb(1)
    P1 = arb(1)
    dv = F(vk, 100 * nv)
    dh = F(100 - hk, 100 * nh)
    for i in range(nv):
        v = hull(i * dv, (i + 1) * dv)
        for j in range(nh):
            h = hull(F(hk, 100) + j * dh, F(hk, 100) + (j + 1) * dh)
            q = h.sqrt()
            ta = (1 + h * v * v).sqrt()
            de = q * v * (2 - h + h * v * v)
            den = ta**3 - de
            if not bool(den > 0):
                return None
            p = (1 + v * v).sqrt() / den
            p1 = p * ta * ta * (1 - v * ta / (q * (1 + v * v)))
            P2 = A(F(max(up(P2), up(p))))
            P1 = A(F(max(up(P1), up(p1))))
    return P2, P1

class Shell:
    def __init__(S, n):
        S.n = n
        S.s = [F(10) + F(10 * i, n) for i in range(n + 1)]
        S.D = [1 / S.s[i] - 1 / S.s[i + 1] for i in range(n)]
        S.sA = [A(x) for x in S.s]
        S.DA = [A(x) for x in S.D]
        S.L = [(S.sA[i + 1] / S.sA[i]).log() for i in range(n)]

def abel_exp_bound(t, da, A_cap, lo_idx, hi_idx):
    """Exact Abel-summation upper bound on exp(sum_{l=lo_idx}^{hi_idx} t[l] * x_l) for any
    0 <= x_l <= da[l] with sum x_l <= A_cap, where t is nonincreasing and >= 0.
    For EVERY fixed integer m in [lo_idx, hi_idx+1], the formula
      S(m) = t[m]*A_cap + sum_{l=lo_idx}^{m-1} (t[l]-t[m])*da[l]   (with t[hi_idx+1] := 0)
    is an unconditional upper bound with zero branch ambiguity. We pick m minimising the
    upper endpoint (untrusted choice) and return the Arb ball exp(S(m)) and chosen m."""
    best_s = None
    best_u = math.inf
    best_m = hi_idx + 1
    for m in range(lo_idx, hi_idx + 2):
        if m <= hi_idx:
            tm = t[m]
            s_val = tm * A_cap
            for l in range(lo_idx, m):
                s_val = s_val + (t[l] - tm) * da[l]
        else:
            s_val = arb(0)
            for l in range(lo_idx, hi_idx + 1):
                s_val = s_val + t[l] * da[l]
        u = up(s_val)
        if u < best_u:
            best_u = u
            best_s = s_val
            best_m = m
    return best_s.exp(), best_m

def exact_vk(v_ball):
    """Exact integer vk such that v_ball < A(F(vk, 100)) rigorously certified in Arb,
    with zero floating-point multiplication."""
    v_up_q = F(up(v_ball))
    vk = math.floor(v_up_q * 100) + 1
    if not bool(v_ball < A(F(vk, 100))):
        vk += 1
    assert bool(v_ball < A(F(vk, 100)))
    return vk

def coeffs(S, psi, elo):
    """psi: exact rationals, nonincreasing and > 0. Every constant is rigorously enclosed in Arb."""
    n = S.n
    v = [A(p).sinh() for p in psi]
    t = [A(p).tanh() for p in psi]
    c = [None] * n
    e = [None] * n
    X = arb(0)
    J = arb(0)
    for j in range(n - 1, -1, -1):
        X = X + 2 * v[j]**2 * S.L[j]
        c[j] = (1 + v[j]**2).sqrt() * X.exp()
        J = J + c[j] * S.DA[j]
        f = A(F(2, 3)) - 2 * A(M) * J
        lo_f = F(dn(f))
        lo = max(lo_f, F(elo))
        if lo <= 0:
            return None
        e[j] = lo
    hlo = [max(e[j], 1 - 2 * M / S.s[j]) for j in range(n)]
    P = []
    vk_list = []
    hk_list = []
    for j in range(n):
        vk = exact_vk(v[j])
        hk = math.floor(hlo[j] * 100)
        assert F(hk, 100) <= hlo[j]
        vk_list.append(vk)
        hk_list.append(hk)
        P.append(prefs(vk, hk) if vk <= 141 else None)
    eA = [A(x) for x in e]
    hloA = [A(x) for x in hlo]
    D = [1 / (hloA[j] * eA[j]).sqrt() for j in range(n)]
    inv_q = [1 / hloA[j].sqrt() for j in range(n)]
    inv_E = [1 / eA[j].sqrt() for j in range(n)]
    da_cap = [A(M) * c[j] * D[j] * S.DA[j] for j in range(n)]
    T23 = A(F(2, 3))
    A0 = (T23 / eA[0]).log() / 2
    KY = []; KY_m = []
    KZ = []; KZ_m = []
    for j in range(n):
        ky_j, my = abel_exp_bound(t, da_cap, A0, 0, j)
        KY.append(ky_j); KY_m.append(my)
        Aj = (T23 / eA[j]).log() / 2
        kz_j, mz = abel_exp_bound(t, da_cap, Aj, j, n - 1)
        KZ.append(kz_j); KZ_m.append(mz)
    th = []
    for j in range(n):
        x = dn(KZ[j] / c[j])
        if x <= 0:
            return None
        th.append(min(F(1), F(x)))
    return dict(
        k=[1 + x for x in t], t=t, c=c, e=e, hlo=hlo, D=D, inv_q=inv_q, inv_E=inv_E,
        da_cap=da_cap, P=P, vk=vk_list, hk=hk_list, KY=KY, KY_m=KY_m, KZ=KZ, KZ_m=KZ_m,
        th=[A(x) for x in th], th_q=th, floor0=A(F(2, 3)) - 2 * A(M) * J, v=v
    )

def rows(S, C, elo, ehi, k0, outer):
    """Linear constraints a.x <= b and cell upper-bound rows f_j <= const + coef.x."""
    n = S.n
    g = lambda i: n + 1 + i
    R = []
    Fr = []
    MA = A(M)
    for i in range(n):
        R.append(({i: arb(1), i + 1: arb(-1)}, arb(0)))
        R.append(({g(i): arb(1), g(i + 1): arb(-1)}, arb(0)))
    for i in range(k0 if outer else 0, n):
        d = {i: arb(1)}
        for l in range(i, n):
            d[g(l + 1)] = -S.sA[i] * MA * C['c'][l] * S.DA[l]
        R.append((d, S.sA[i] / 6))
        R.append(({i: arb(1)}, S.sA[i] * (1 - A(elo)) / 2))
    if not outer:
        R.append(({g(l + 1): -2 * MA * C['c'][l] * S.DA[l] for l in range(n)}, -(A(F(2, 3)) - A(ehi))))
    def addT(d, l, w):
        d[l + 1] = d.get(l + 1, arb(0)) + w * (1 / S.sA[l + 1] + 2 * S.DA[l])
        d[l] = d.get(l, arb(0)) - w / S.sA[l]
    for j in range(k0, n):
        D = C['D'][j]
        if not outer:
            d = {}
            for l in range(j + 1):
                addT(d, l, D * S.L[j] * C['KY'][j] * C['k'][l])
            d[g(j + 1)] = D * MA * C['c'][j] * S.DA[j]
            Fr.append((j, 'A', d, arb(0)))
        d = {}
        for l in range(j, n):
            addT(d, l, D * S.L[j] * C['KZ'][j] * C['k'][l])
        d[g(j)] = -D * MA * C['th'][j] * S.DA[j]
        Fr.append((j, 'B', d, D * S.L[j] * C['KZ'][j] * MA / 20))
        if C['P'][j] is not None:
            P2, P1 = C['P'][j]
            z = P2 * C['inv_q'][j]
            Fr.append((j, 'C', {
                g(j + 1): P1 * MA * C['c'][j] * C['inv_E'][j] * S.DA[j],
                j + 1: z / S.sA[j + 1] + (z - 1) * S.DA[j],
                j: -z / S.sA[j],
            }, arb(0)))
    return R, Fr

def lpbound(S, C, elo, ehi, k0, outer=False):
    """Certified upper bound (Arb) for psi^+ on cell k0."""
    n = S.n
    R, Fr = rows(S, C, elo, ehi, k0, outer)
    nv = 2 * (n + 1)
    nf = n - k0
    I = []; J = []; V = []; b = []
    for i, (d, rhs) in enumerate(R):
        for x, co in d.items():
            I.append(i); J.append(x); V.append(float(co.mid()))
        b.append(float(rhs.mid()))
    for i, (j, _, d, cst) in enumerate(Fr):
        for x, co in d.items():
            I.append(len(R) + i); J.append(x); V.append(-float(co.mid()))
        I.append(len(R) + i); J.append(nv + j - k0); V.append(1.0)
        b.append(float(cst.mid()))
    m0 = float(M) if (outer and k0 == 0) else 0.0
    bd = [(0, m0)] + [(0, float(M))] * (n - 1) + [(float(M), float(M))] + [(0, 1)] * (n + 1) + [(0, None)] * nf
    cost = np.zeros(nv + nf)
    cost[nv:] = -1.0
    z = linprog(cost, A_ub=coo_matrix((V, (I, J)), shape=(len(b), nv + nf)).tocsr(), b_ub=b, bounds=bd, method='highs')
    if z.status != 0:
        return None
    if not np.all(np.isfinite(z.ineqlin.marginals)):
        return None
    y = [F(max(0.0, -float(x))) for x in z.ineqlin.marginals]
    yR = y[:len(R)]
    yF = y[len(R):]
    tot = {}
    for (j, _, _, _), w in zip(Fr, yF):
        tot[j] = tot.get(j, F(0)) + w
    coef = [arb(0)] * nv
    val = arb(0)
    for (j, kind, d, cst), w in zip(Fr, yF):
        if tot[j] == 0:
            w = F(1) if kind == 'B' else F(0)
        else:
            w = w / tot[j]
        if w == 0:
            continue
        wA = A(w)
        val = val + wA * cst
        for x, co in d.items():
            coef[x] = coef[x] + wA * co
    for (d, rhs), w in zip(R, yR):
        if w == 0:
            continue
        wA = A(w)
        val = val + wA * rhs
        for x, co in d.items():
            coef[x] = coef[x] - wA * co
    MA = A(M)
    for x in range(nv):
        if x == n:
            val = val + coef[x] * MA
            continue
        if x == 0 and not (outer and k0 == 0):
            continue
        ub = MA if x <= n else arb(1)
        u = up(coef[x])
        if u > 0:
            val = val + A(F(u)) * ub
    return val

def check_bin(a):
    n, b, B, prec = a
    ctx.prec = prec
    S = Shell(n)
    elo, ehi = F(b['lo_q']), F(b['hi_q'])
    ein = max(ehi, F(b.get('ein_q', b['hi_q'])))
    ch = [[F(x) for x in c] for c in b['chain']]
    tag = '[%s, %s]' % (b['lo_q'], b['hi_q'])
    for c in ch:
        if len(c) != n or any(c[i] < c[i + 1] for i in range(n - 1)) or c[-1] <= 0:
            return tag, False, 'bad profile', None, 0
    if not bool(A(ch[0][0]).sinh()**2 < 2):
        return tag, False, 'profile too large for Section 3', None, 0
    C = coeffs(S, ch[0], elo)
    if C is None:
        return tag, False, 'no floor', None, 0
    for j in range(n - 1, -1, -1):  # Section 6: march inward (strict inequality)
        x = lpbound(S, C, elo, ehi, j, outer=True)
        if x is None or not bool(x < A(ch[0][j])):
            return tag, False, 'march fails at cell %d: %s vs %s' % (j, x, float(ch[0][j])), None, 0
    ref_checked = 0
    for k in range(len(ch)):  # Section 7: refinement (ZERO cells skipped)
        C = coeffs(S, ch[k], elo)
        if C is None:
            return tag, False, 'no floor', None, ref_checked
        if bool(C['floor0'] > A(ehi)):
            return tag, True, 'EMPTY (floor %.5f > eps_hi) after profile %d' % (float(C['floor0'].mid()), k), None, ref_checked
        if k + 1 == len(ch):
            break
        for j in range(n):
            x = lpbound(S, C, elo, ein, j, outer=False)
            ref_checked += 1
            if x is None or not bool(x <= A(ch[k + 1][j])):
                return tag, False, 'refine %d fails at cell %d: %s vs %s' % (k + 1, j, x, float(ch[k + 1][j])), None, ref_checked
    beta = A(ehi).sqrt() * A(ch[-1][0]).sinh()
    return tag, bool(beta <= A(B)), 'beta <= %.6f' % up(beta), up(beta), ref_checked

def main():
    d = json.load(open(sys.argv[1]))
    B = F(int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else F(1, 5)
    W = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    prec = int(sys.argv[5]) if len(sys.argv) > 5 else 80
    b = d['bins']
    ok = True
    e = sorted((F(x['lo_q']), F(x['hi_q'])) for x in b)
    cover = e[0][0] == 0 and e[-1][1] >= F(2, 3) and all(e[i][1] >= e[i + 1][0] for i in range(len(e) - 1))
    print('cells', d['n'], 'bins', len(b), 'prec', prec, '| bins cover (0, 2/3]:', cover)
    ok &= cover
    worst = 0.0
    tot_ref = 0
    with Pool(W) as P:
        for tag, good, msg, v, rc in P.imap(check_bin, [(d['n'], x, B, prec) for x in b]):
            print('E(R1)^2 in', tag, 'PASS' if good else 'FAIL', msg, flush=True)
            ok &= good
            worst = max(worst, v or 0.0)
            tot_ref += rc
    print('total refinement cells certified (0 skipped):', tot_ref)
    print('largest certified bin bound: %.6f ; B = %s = %.6f' % (worst, B, float(B)))
    print('BOUND CHECK:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
