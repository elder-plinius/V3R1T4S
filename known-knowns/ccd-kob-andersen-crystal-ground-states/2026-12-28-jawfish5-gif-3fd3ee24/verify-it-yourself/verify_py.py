#!/usr/bin/env python3
"""verify_py.py - independent pure-stdlib Python 3 verifier for the Kob-Andersen 80:20 binary
Lennard-Jones crystal claim (V3R1T4S target ccd-kob-andersen-crystal-ground-states, partial win p1).

Written from the definition, independently of verify_c.c: periodic images are enumerated by testing the
fractional shift of each pair against the inverse cell (all images n in Z^3 with |r_j + H n - r_i| < rc),
pairs are stored in a neighbour list with a small skin, and the energy is accumulated with math.fsum.

  phi_ab(r) = 4 eps_ab [(s/r)^12 - (s/r)^6 + (6 (s/rc)^12 - 3 (s/rc)^6)(r/rc)^2 - (7 (s/rc)^12 - 4 (s/rc)^6)]
  for r < rc = 2.5 s, else 0;  s = sigma_ab.
  sigma_AA=1, sigma_AB=0.8, sigma_BB=0.88; eps_AA=1, eps_AB=1.5, eps_BB=0.5.

usage: python3 verify_py.py --calib FILE EXPECTED   |  --claim FILE  |  --eval FILE
       add --decimal to also recompute E/N with 30-digit decimal arithmetic (spot check)
Exit status 0 = OK/ACCEPT, 1 = MISMATCH/REJECT, 2 = usage/parse error.
"""
import math
import os
import sys
from decimal import Decimal, getcontext

SIG = {(0, 0): 1.0, (0, 1): 0.8, (1, 0): 0.8, (1, 1): 0.88}
EPS = {(0, 0): 1.0, (0, 1): 1.5, (1, 0): 1.5, (1, 1): 0.5}
RC_FACTOR = 2.5
SKIN = 0.3


def parse(path):
    with open(path) as fh:
        raw = [ln.split("#")[0].strip() for ln in fh]
    lines = [ln for ln in raw if ln]
    n = int(lines[0].split()[0])
    a = [float(x) for x in lines[1].split()[:3]]   # dxx dyx dyy
    b = [float(x) for x in lines[2].split()[:3]]   # dzx dzy dzz
    # columns are lattice vectors: a1=(dxx,0,0), a2=(dyx,dyy,0), a3=(dzx,dzy,dzz)
    H = [[a[0], a[1], b[0]], [0.0, a[2], b[1]], [0.0, 0.0, b[2]]]
    if not (H[0][0] > 0 and H[1][1] > 0 and H[2][2] > 0):
        raise ValueError("non-positive cell diagonal")
    atoms = []
    bad = 0
    for ln in lines[3:]:
        p = ln.split()
        if len(p) < 4:
            raise ValueError("bad atom line")
        lab = p[3]
        if lab == "A":
            t = 0
        elif lab == "B":
            t = 1
        else:
            t = 0
            bad += 1
        atoms.append(([float(p[0]), float(p[1]), float(p[2])], t))
    if len(atoms) != n:
        raise ValueError("expected %d atoms, found %d" % (n, len(atoms)))
    return n, H, atoms, bad


def inverse_upper(H):
    # inverse of upper triangular H
    I = [[0.0] * 3 for _ in range(3)]
    for k in range(3):
        I[k][k] = 1.0 / H[k][k]
    I[0][1] = -H[0][1] / (H[0][0] * H[1][1])
    I[1][2] = -H[1][2] / (H[1][1] * H[2][2])
    I[0][2] = H[0][1] * H[1][2] / (H[0][0] * H[1][1] * H[2][2]) - H[0][2] / (H[0][0] * H[2][2])
    return I


def det3(H):
    return H[0][0] * H[1][1] * H[2][2]


def neighbour_list(n, H, atoms):
    """All unordered periodic pairs (i, j, shift) with |r_j - r_i + H shift| < rc_max + SKIN."""
    I = inverse_upper(H)
    frac = []
    for r, t in atoms:
        s = [sum(I[k][m] * r[m] for m in range(3)) for k in range(3)]
        frac.append([x - math.floor(x) for x in s])
    cart = []
    for s in frac:
        cart.append([sum(H[k][m] * s[m] for m in range(3)) for k in range(3)])
    rc_search = RC_FACTOR * max(SIG.values()) + SKIN  # largest sigma is sigma_AA = 1
    lim2 = rc_search * rc_search
    # bound on image indices: |n_k| <= rc_search * |row k of H^-1|
    nmax = [int(math.ceil(rc_search * math.sqrt(sum(I[k][m] ** 2 for m in range(3))))) + 1 for k in range(3)]
    shifts = []
    for nx in range(-nmax[0], nmax[0] + 1):
        for ny in range(-nmax[1], nmax[1] + 1):
            for nz in range(-nmax[2], nmax[2] + 1):
                v = [H[0][0] * nx + H[0][1] * ny + H[0][2] * nz, H[1][1] * ny + H[1][2] * nz, H[2][2] * nz]
                shifts.append(((nx, ny, nz), v))
    pairs = []
    for i in range(n):
        ci = cart[i]
        for j in range(i, n):
            cj = cart[j]
            dx0, dy0, dz0 = cj[0] - ci[0], cj[1] - ci[1], cj[2] - ci[2]
            for (nn, v) in shifts:
                if i == j and (nn[0] < 0 or (nn[0] == 0 and (nn[1] < 0 or (nn[1] == 0 and nn[2] <= 0)))):
                    continue
                dx, dy, dz = dx0 + v[0], dy0 + v[1], dz0 + v[2]
                if dx * dx + dy * dy + dz * dz < lim2:
                    pairs.append((i, j, nn))
    return frac, pairs


def evaluate(n, H, atoms, pairs_frac):
    frac, pairs = pairs_frac
    sr = 1.0 / RC_FACTOR
    c2 = 6.0 * sr ** 12 - 3.0 * sr ** 6
    c0 = -(7.0 * sr ** 12 - 4.0 * sr ** 6)
    eterms = []
    grad = [[0.0, 0.0, 0.0] for _ in range(n)]
    vir = [[0.0] * 3 for _ in range(3)]
    rmin2 = float("inf")
    for (i, j, nn) in pairs:
        ti, tj = atoms[i][1], atoms[j][1]
        sig = SIG[(ti, tj)]
        eps = EPS[(ti, tj)]
        rc2 = (RC_FACTOR * sig) ** 2
        d = [frac[j][k] - frac[i][k] + nn[k] for k in range(3)]
        dx = H[0][0] * d[0] + H[0][1] * d[1] + H[0][2] * d[2]
        dy = H[1][1] * d[1] + H[1][2] * d[2]
        dz = H[2][2] * d[2]
        r2 = dx * dx + dy * dy + dz * dz
        if r2 >= rc2:
            continue
        if r2 < rmin2:
            rmin2 = r2
        u2 = sig * sig / r2
        u6 = u2 ** 3
        u12 = u6 * u6
        eterms.append(4.0 * eps * (u12 - u6 + c2 * r2 / rc2 + c0))
        w = 4.0 * eps * ((-12.0 * u12 + 6.0 * u6) / r2 + 2.0 * c2 / rc2)
        if i != j:
            for k, dk in enumerate((dx, dy, dz)):
                grad[i][k] -= w * dk
                grad[j][k] += w * dk
        dd = (dx, dy, dz)
        for a in range(3):
            for b in range(a, 3):
                vir[a][b] += w * dd[a] * dd[b]
    vol = abs(det3(H))
    maxf = max(math.sqrt(g[0] ** 2 + g[1] ** 2 + g[2] ** 2) for g in grad)
    maxs = max(abs(vir[a][b] / vol) for a in range(3) for b in range(a, 3))
    return math.fsum(eterms) / n, maxf, maxs, math.sqrt(rmin2), vol


def decimal_energy(n, H, atoms, pairs_frac, prec=30):
    """Independent 30-digit recomputation of E/N from the decimal text of the file is not needed:
    the stored float64 inputs are converted exactly."""
    getcontext().prec = prec
    frac, pairs = pairs_frac
    D = Decimal
    Hd = [[D(x) for x in row] for row in H]
    fd = [[D(x) for x in s] for s in frac]
    sr = D(1) / D("2.5")
    c2 = 6 * sr ** 12 - 3 * sr ** 6
    c0 = -(7 * sr ** 12 - 4 * sr ** 6)
    tot = D(0)
    for (i, j, nn) in pairs:
        ti, tj = atoms[i][1], atoms[j][1]
        sig = D(str(SIG[(ti, tj)]))
        eps = D(str(EPS[(ti, tj)]))
        rc2 = (D("2.5") * sig) ** 2
        d = [fd[j][k] - fd[i][k] + nn[k] for k in range(3)]
        dx = Hd[0][0] * d[0] + Hd[0][1] * d[1] + Hd[0][2] * d[2]
        dy = Hd[1][1] * d[1] + Hd[1][2] * d[2]
        dz = Hd[2][2] * d[2]
        r2 = dx * dx + dy * dy + dz * dz
        if r2 >= rc2:
            continue
        u2 = sig * sig / r2
        u6 = u2 ** 3
        tot += 4 * eps * (u6 * u6 - u6 + c2 * r2 / rc2 + c0)
    return tot / n


def main(argv):
    args = [a for a in argv[1:] if a != "--decimal"]
    do_dec = "--decimal" in argv
    if len(args) < 2 or args[0] not in ("--calib", "--claim", "--eval"):
        print(__doc__)
        return 2
    mode, path = args[0], args[1]
    try:
        n, H, atoms, bad = parse(path)
    except Exception as e:  # malformed file
        print("PY %s %s: PARSE ERROR (%s)" % (mode[2:], os.path.basename(path), e))
        print("REJECT")
        return 1
    pf = neighbour_list(n, H, atoms)
    en, maxf, maxs, rmin, vol = evaluate(n, H, atoms, pf)
    nA = sum(1 for _, t in atoms if t == 0) - bad
    nB = sum(1 for _, t in atoms if t == 1)
    print("PY %s %s: N=%d (%dA+%dB) E/N=%.15f max|F|=%.3e max|S|=%.3e rmin=%.6f V/N=%.6f"
          % (mode[2:], os.path.basename(path), n, nA, nB, en, maxf, maxs, rmin, vol / n))
    print("EN=%.17g" % en)
    rc = 0
    if do_dec:
        ed = decimal_energy(n, H, atoms, pf)
        print("PY decimal30 E/N=%s |decimal30 - float64|=%.3e" % (str(+ed)[:20], abs(float(ed) - en)))
    if mode == "--calib":
        exp_ = float(args[2])
        ok = abs(en - exp_) <= 1e-5 and bad == 0
        print("calibration expected=%.6f |diff|=%.3e -> %s" % (exp_, abs(en - exp_), "OK" if ok else "MISMATCH"))
        rc = 0 if ok else 1
    elif mode == "--claim":
        checks = [("321<=N<=5000", 321 <= n <= 5000),
                  ("N_A==4*N_B", bad == 0 and nA == 4 * nB and nA + nB == n),
                  ("E/N<=-7.502546", en <= -7.502546),
                  ("max|F|<1e-8", maxf < 1e-8),
                  ("max|S|<1e-7", maxs < 1e-7),
                  ("rmin>0.5", rmin > 0.5)]
        print("p1 checks: " + "  ".join("%s:%s" % (k, "yes" if v else "no") for k, v in checks))
        ok = all(v for _, v in checks)
        print("ACCEPT" if ok else "REJECT")
        rc = 0 if ok else 1
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
