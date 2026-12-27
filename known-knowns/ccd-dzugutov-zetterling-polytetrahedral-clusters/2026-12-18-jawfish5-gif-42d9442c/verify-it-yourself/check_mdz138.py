#!/usr/bin/env python3
# Standalone checker for the modified-Dzugutov N = 138 claim. Python 3 standard library + numpy.
# Written from the Cambridge Cluster Database potential definition:
#   V(r) = A (r^-m - B) exp(c/(r-a)) H(a-r) + B exp(d/(r-b)) H(b-r)
#   mDzugutov: A = 3.00, m = 4, c = 0.52, a = 1.65, B = 2.109, d = 0.55, b = 1.94   (reduced units)
# High precision: one vectorized 40-digit Decimal evaluation per structure (summed with math.fsum).
# usage: check_mdz138.py OBJECT [POSTED_CCD_POINT_FILE_138]
import sys, math, hashlib
from decimal import Decimal as D, getcontext
import numpy as np
getcontext().prec = 40

N_EXPECT = 138
CLAIMED = D('-353.652112900508')
TABLE = D('-353.530975')
MARGIN = D('0.0001')
OBJ_SHA = '42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1'
POSTED_SHA = '81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29'
A, B, a, b, c, d = D('3.00'), D('2.109'), D('1.65'), D('1.94'), D('0.52'), D('0.55')

def load_strings(p):
    rows = []
    for line in open(p):
        t = line.split()
        if len(t) >= 3:
            try:
                v = [x.replace('D', 'E') for x in t[-3:]]
                [float(x) for x in v]
                rows.append(v)
            except ValueError:
                pass
    return rows

def eg_dec(rows):
    """One 40-digit Decimal energy and gradient evaluation, vectorised over pairs."""
    X = [[D(s) for s in r] for r in rows]
    n = len(X)
    iu = [(i, j) for i in range(n) for j in range(i + 1, n)]
    terms = []; G = [[D(0)] * 3 for _ in range(n)]
    for i, j in iu:
        dx = [X[i][k] - X[j][k] for k in range(3)]
        r = (dx[0] * dx[0] + dx[1] * dx[1] + dx[2] * dx[2]).sqrt()
        v = D(0); g = D(0)
        if r < a:
            e = (c / (r - a)).exp(); t = 1 / (r ** 4) - B
            v += A * t * e; g += A * (-4 / r ** 5) * e + A * t * e * (-c / (r - a) ** 2)
        if r < b:
            e = (d / (r - b)).exp(); v += B * e; g += B * e * (-d / (r - b) ** 2)
        terms.append(v)
        if g != 0:
            f = g / r
            for k in range(3):
                G[i][k] += f * dx[k]; G[j][k] -= f * dx[k]
    E = D(repr(math.fsum(terms)))
    gn = sum(x * x for row in G for x in row).sqrt()
    gmax = max(abs(x) for row in G for x in row)
    return E, gn, gmax

Af, Bf, af, bf, cf, df = 3.00, 2.109, 1.65, 1.94, 0.52, 0.55
IU = np.triu_indices(N_EXPECT, 1)

def eg_np(X):
    """Energy and gradient, vectorised over the upper-triangle pairs."""
    i, j = IU
    Dm = X[i] - X[j]
    r = np.sqrt((Dm * Dm).sum(1))
    dv = np.zeros_like(r); E = 0.0
    s = r < af; rr = r[s]; e = np.exp(cf / (rr - af))
    E += (Af * (rr ** -4 - Bf) * e).sum()
    dv[s] += Af * (-4 * rr ** -5) * e + Af * (rr ** -4 - Bf) * e * (-cf / (rr - af) ** 2)
    s = r < bf; rr = r[s]; e = np.exp(df / (rr - bf))
    E += (Bf * e).sum()
    dv[s] += Bf * e * (-df / (rr - bf) ** 2)
    F = (dv / r)[:, None] * Dm
    G = np.zeros_like(X)
    np.add.at(G, i, F); np.add.at(G, j, -F)
    return E, G

def hess_eigs(X, h=1e-5):
    x = X.ravel(); n = x.size; H = np.empty((n, n))
    for k in range(n):
        xp = x.copy(); xm = x.copy(); xp[k] += h; xm[k] -= h
        H[k] = (eg_np(xp.reshape(-1, 3))[1].ravel() - eg_np(xm.reshape(-1, 3))[1].ravel()) / (2 * h)
    return np.linalg.eigvalsh(0.5 * (H + H.T))

def lbfgs(X, maxit=1000, tol=1e-9, mem=20):  # float64 stall floor for max|g| is about 6e-10
    x = X.ravel().copy(); S = []; Y = []; rho = []
    E, g = eg_np(x.reshape(-1, 3)); g = g.ravel()
    for _ in range(maxit):
        if np.abs(g).max() < tol:
            break
        q = g.copy(); al = []
        for s, y, r_ in zip(reversed(S), reversed(Y), reversed(rho)):
            ai = r_ * s.dot(q); al.append(ai); q = q - ai * y
        if S:
            q = q * (S[-1].dot(Y[-1]) / Y[-1].dot(Y[-1]))
        for s, y, r_, ai in zip(S, Y, rho, reversed(al)):
            be = r_ * y.dot(q); q = q + s * (ai - be)
        p = -q
        if p.dot(g) >= 0:
            p = -g; S = []; Y = []; rho = []
        step = 1.0
        for _ls in range(60):
            xn = x + step * p
            En, gn_ = eg_np(xn.reshape(-1, 3)); gn_ = gn_.ravel()
            if En <= E + 1e-4 * step * p.dot(g):
                break
            step *= 0.5
        s = xn - x; y = gn_ - g
        if s.dot(y) > 1e-20:
            S.append(s); Y.append(y); rho.append(1.0 / s.dot(y))
            if len(S) > mem:
                S.pop(0); Y.pop(0); rho.pop(0)
        x, E, g = xn, En, gn_
    return x.reshape(-1, 3)

def structure(X):
    n = len(X)
    Dm = np.linalg.norm(X[:, None] - X[None], axis=2)
    seen = [False] * n; comps = 0
    for s0 in range(n):
        if seen[s0]:
            continue
        comps += 1; st = [s0]; seen[s0] = True
        while st:
            u = st.pop()
            for v in range(n):
                if not seen[v] and Dm[u, v] < bf:
                    seen[v] = True; st.append(v)
    np.fill_diagonal(Dm, np.inf)
    return Dm.min(), comps

def modes(ev):
    return int((np.abs(ev) < 1e-6).sum()), int((ev < -1e-6).sum())

def main():
    ok = True
    obj = sys.argv[1]
    sha = hashlib.sha256(open(obj, 'rb').read()).hexdigest()
    print('object sha256:', sha, '(matches the claimed object)' if sha == OBJ_SHA else '(differs from the claimed object; the checks below still decide)')
    rows = load_strings(obj)
    print('object atoms:', len(rows))
    if len(rows) != N_EXPECT:
        print('FAIL reason: atom count is not 138'); print('FAIL'); return 1
    E, gn, gmax = eg_dec(rows)
    print('energy (40-digit Decimal):', format(E, '.18f'))
    print('|E - claimed| =', '%.3e' % abs(E - CLAIMED))
    if abs(E - CLAIMED) > D('1e-9'):
        ok = False; print('FAIL reason: energy does not match the claimed value')
    print('gradient 2-norm (40-digit Decimal): %.4e ; max-norm %.4e (needs < 1e-10)' % (gn, gmax))
    if not (gn < D('1e-10')):
        ok = False; print('FAIL reason: gradient norm too large')
    Xn = np.array([[float(v) for v in row] for row in rows])
    ev = hess_eigs(Xn); nz, neg = modes(ev)
    ev2 = hess_eigs(Xn, 1e-4); nz2, neg2 = modes(ev2)
    print('Hessian 414x414 (step 1e-5): %d near-zero modes (|lambda| < 1e-6), %d negative; 7th eigenvalue %.6f' % (nz, neg, np.sort(ev)[6]))
    print('Hessian step 1e-4: %d near-zero modes, %d negative' % (nz2, neg2))
    if (nz, neg, nz2, neg2) != (6, 0, 6, 0):
        ok = False; print('FAIL reason: not a certified local minimum (need exactly 6 near-zero modes and no negative mode)')
    md, comps = structure(Xn)
    print('min interatomic distance %.6f; connected components %d' % (md, comps))
    if md < 0.8 or comps != 1:
        ok = False; print('FAIL reason: overlapping atoms or disconnected cluster')
    marg = TABLE - E
    print('table row mDzugutov N = 138: %s; margin table - object = %.9f (needs >= 1e-4)' % (TABLE, marg))
    if marg < MARGIN:
        ok = False; print('FAIL reason: margin below 1e-4')
    if len(sys.argv) > 2:
        pp = sys.argv[2]
        psha = hashlib.sha256(open(pp, 'rb').read()).hexdigest()
        print('posted CCD point file sha256:', psha, ('(expected ' + POSTED_SHA + ')') if psha != POSTED_SHA else '(matches the 2026-12-18 fetch)')
        C = load_strings(pp)
        if len(C) != N_EXPECT:
            ok = False; print('FAIL reason: posted file does not hold 138 atoms')
        else:
            Cn = np.array([[float(v) for v in row] for row in C])
            print('posted 138 as published: E = %.12f (numpy)' % eg_np(Cn)[0])
            Cp = lbfgs(lbfgs(Cn))
            Epn, Gpn = eg_np(Cp)
            print('posted 138 polished (numpy L-BFGS): E = %.12f; gradient 2-norm %.3e; above the object by %.9f (needs >= 1e-4)' % (Epn, np.sqrt((Gpn * Gpn).sum()), D(repr(float(Epn))) - E))
            if D(repr(float(Epn))) - E < MARGIN:
                ok = False; print('FAIL reason: polished posted structure is not higher by 1e-4')
    else:
        print('note: no posted CCD point file given; the posted-file polish check was skipped')
        print('      (pass it as the second argument, or set V3R1T4S_POSTED_138; see the-record-we-beat/TABLE.md)')
    print('PASS' if ok else 'FAIL')
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
