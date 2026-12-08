"""Standalone check of object/Zn107.txt against the CCD Zn Gupta table row, written from the definition.
E = sum_i [ sum_{j!=i} A exp(-p (r_ij - 1)) - sqrt( sum_{j!=i} xi^2 exp(-2q (r_ij - 1)) ) ], r in units of r0, E in eV,
Zn (Cleri and Rosato 1993): A 0.1477, xi 0.8900, p 9.689, q 4.602.
Checks: (1) energy in 40-digit Decimal; (2) Decimal gradient max-norm < 1e-10; (3) margin to the table row >= 1e-4 eV;
(4) with numpy: the 3N x 3N double Hessian (central differences of the analytic gradient, h 1e-5) has exactly 6 modes
|lambda| < 1e-6 and none < -1e-6; (5) optional: V3R1T4S_POSTED_107 = path of CCD Gupta/Zn/points/107, polished,
must lie >= 1e-4 eV above the object. Last line PASS or FAIL."""
import sys, os, math
from decimal import Decimal as D, getcontext
getcontext().prec = 40
A, XI, P, Q = D("0.1477"), D("0.8900"), D("9.689"), D("4.602")
TABLE_ROW, CLAIMED, MARGIN = D("-143.279843"), D("-143.291815546716"), D("1e-4")
def load(path):
    X = [[D(t) for t in line.split()] for line in open(path) if line.strip()]
    if len(X) != 107 or any(len(r) != 3 for r in X): raise SystemExit("bad object shape\nFAIL")
    return X
def energy_grad(X):
    n = len(X); rho = [D(0)] * n; E = D(0); pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            d = [X[i][k] - X[j][k] for k in range(3)]; r = (d[0]**2 + d[1]**2 + d[2]**2).sqrt()
            a = XI * XI * (-2 * Q * (r - 1)).exp(); rep = A * (-P * (r - 1)).exp()
            rho[i] += a; rho[j] += a; E += 2 * rep; pairs.append((i, j, d, r, a, rep))
    s = [x.sqrt() for x in rho]; E -= sum(s)
    g = [[D(0)] * 3 for _ in range(n)]
    for i, j, d, r, a, rep in pairs:
        f = (-2 * P * rep + Q * a * (1 / s[i] + 1 / s[j])) / r
        for k in range(3): g[i][k] += f * d[k]; g[j][k] -= f * d[k]
    return E, g
def float_grad(x, np):
    n = len(x) // 3; X = x.reshape(n, 3); d = X[:, None] - X[None]; r = np.sqrt((d**2).sum(-1)); np.fill_diagonal(r, 1.0)
    a = 0.89**2 * np.exp(-2 * 4.602 * (r - 1)); rep = 0.1477 * np.exp(-9.689 * (r - 1)); np.fill_diagonal(a, 0); np.fill_diagonal(rep, 0)
    s = np.sqrt(a.sum(1)); f = (-2 * 9.689 * rep + 4.602 * a * (1 / s[:, None] + 1 / s[None])) / r
    np.fill_diagonal(f, 0); return (f[:, :, None] * d).sum(1).ravel()
ok = True
X = load(sys.argv[1] if len(sys.argv) > 1 else "object/Zn107.txt")
E, g = energy_grad(X); gmax = max(abs(c) for row in g for c in row)
print("energy (40-digit Decimal): %s eV" % format(E, ".15f"))
print("|E - claimed| = %.3e eV" % abs(E - CLAIMED)); ok &= abs(E - CLAIMED) < D("1e-9")
print("gradient max-norm: %.3e (needs < 1e-10)" % gmax); ok &= gmax < D("1e-10")
print("table row N = 107: %s; margin %s eV (needs >= 1e-4)" % (TABLE_ROW, format(TABLE_ROW - E, ".9f"))); ok &= TABLE_ROW - E >= MARGIN
try:
    import numpy as np
    x = np.array([[float(c) for c in row] for row in X]).ravel(); h = 1e-5; H = np.empty((x.size, x.size))
    for i in range(x.size):
        a = x.copy(); b = x.copy(); a[i] += h; b[i] -= h; H[i] = (float_grad(a, np) - float_grad(b, np)) / (2 * h)
    w = np.linalg.eigvalsh((H + H.T) / 2); nz = int((abs(w) < 1e-6).sum()); neg = int((w < -1e-6).sum())
    print("Hessian: %d near-zero modes, %d negative, 7th smallest |lambda| %.4f" % (nz, neg, np.sort(abs(w))[6])); ok &= nz == 6 and neg == 0
    pp = os.environ.get("V3R1T4S_POSTED_107")
    if pp:
        from scipy.optimize import minimize
        Y = np.loadtxt(pp).ravel()
        def fg(y):
            Z = [[D(repr(float(c))) for c in y[3*k:3*k+3]] for k in range(len(y)//3)]
            return float(energy_grad_fast(y, np)), float_grad(y, np)
        def energy_grad_fast(y, np):
            n = len(y)//3; Z = y.reshape(n, 3); d = Z[:, None] - Z[None]; r = np.sqrt((d**2).sum(-1)); np.fill_diagonal(r, 1.0)
            a = 0.89**2*np.exp(-2*4.602*(r-1)); rep = 0.1477*np.exp(-9.689*(r-1)); np.fill_diagonal(a, 0); np.fill_diagonal(rep, 0)
            return rep.sum() - np.sqrt(a.sum(1)).sum()
        res = minimize(lambda y: (energy_grad_fast(y, np), float_grad(y, np)), Y, jac=True, method="L-BFGS-B", options={"gtol": 1e-10, "ftol": 1e-16, "maxiter": 20000})
        print("polished posted 107: %.9f eV; above the object by %.9f eV (needs >= 1e-4)" % (res.fun, res.fun - float(E))); ok &= res.fun - float(E) >= 1e-4
    else:
        print("note: V3R1T4S_POSTED_107 not set; the posted-file polish check was skipped (see the-record-we-beat/TABLE.md)")
except ImportError:
    print("numpy not available: Hessian check not run"); ok = False
print("PASS" if ok else "FAIL")
