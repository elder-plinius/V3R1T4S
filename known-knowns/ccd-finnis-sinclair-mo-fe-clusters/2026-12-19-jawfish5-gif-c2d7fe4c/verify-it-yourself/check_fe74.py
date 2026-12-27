#!/usr/bin/env python3
# Standalone checker for the Finnis-Sinclair iron Fe_74 claim. Python 3 standard library + numpy.
# Written from the Finnis-Sinclair definition (see verify-it-yourself/fscore.py):
#   E = sum_i [ 1/2 sum_{j!=i} V(r_ij) - A sqrt(rho_i) ],  rho_i = sum_{j!=i} phi(r_ij)
#   phi(r) = (r-d)^2 (1 + beta (r-d)/d)  for r < d, else 0
#   V(r)   = (r-c)^2 (c0 + c1 r + c2 r^2)  for r < c, else 0
#   Fe (1986 modified parameters): d=3.569745, A=1.828905, beta=1.8, c=3.40,
#                                  c0=1.2371147, c1=-0.3592185, c2=-0.0385607   (Angstrom, eV)
# usage: check_fe74.py OBJECT [CCD_FS_FE_POINTS_DIR_OR_TGZ] [CCD_FS_FE_TABLE_HTML]
# The optional second argument is the unpacked CCD FS_Fe points directory (or points.tgz); with it the
# checker calibrates on 10 fixed posted Fe point files and polishes the posted Fe_74 structure.
# The optional third argument is a fresh copy of the CCD FS_Fe table page; its Fe_74 row is compared.
import sys, os, hashlib, tarfile, tempfile, re
from decimal import Decimal as Dc
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fscore import load, eg_dec, gnorm_dec, arr, energy_grad_np, hessian_np, polish_np, geometry

N_EXPECT = 74
CLAIMED = Dc('-266.726084348285669')
TABLE = Dc('-266.6987191961')
MARGIN = Dc('0.0001')
OBJ_SHA = 'c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74'
INC_POL_SHA = 'ff6e47f81d184b50e58ddc2f618afb894e6042e5e457a936b5c3cbc165884997'
POSTED74_SHA = 'f4ba563383f32f5ba7872ae183f9358af0e44ad6e2b1bfa5d4982fb0a4506521'
CAL_NS = [23, 25, 29, 50, 61, 63, 66, 74, 80, 82]   # the 10 Fe sizes drawn for calibration on 2026-12-19
CAL_TABLE = {23: -76.0972258361, 25: -82.9401777754, 29: -97.9671258647, 50: -175.4720023772,
             61: -218.1706708567, 63: -225.3540809484, 66: -236.2673351249, 74: -266.6987191961,
             80: -290.2862867297, 82: -297.7575236300}
HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
fails = []

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def need(cond, why):
    if not cond:
        fails.append(why); print('FAIL reason:', why)

def check_minimum(name, rows, X):
    E, G = eg_dec(rows); gn = gnorm_dec(G)
    ev = np.linalg.eigvalsh(hessian_np(X))
    nz = int(np.sum(np.abs(ev) < 1e-6)); neg = int(np.sum(ev < -1e-6))
    dmin, conn = geometry(X)
    print('%s: energy (40-digit Decimal) %s' % (name, format(E, '.18f')))
    print('%s: gradient 2-norm (40-digit Decimal) %.3e (needs < 1e-10)' % (name, float(gn)))
    print('%s: analytic Hessian %dx%d (double): %d near-zero modes (|lambda| < 1e-6), %d negative; '
          'eigenvalues 1-8: %s' % (name, 3*len(X), 3*len(X), nz, neg, ' '.join('%.4e' % v for v in ev[:8])))
    print('%s: min interatomic distance %.4f A; connected (pairs closer than d): %s' % (name, dmin, 'yes' if conn else 'no'))
    need(len(X) == N_EXPECT, '%s does not have 74 atoms' % name)
    need(gn < Dc('1e-10'), '%s gradient norm too large' % name)
    need(nz == 6 and neg == 0, '%s is not a certified local minimum' % name)
    need(dmin > 1.5 and conn, '%s has overlapping atoms or is not connected' % name)
    return E

def points_dir(arg):
    if os.path.isdir(arg):
        for cand in (arg, os.path.join(arg, 'points')):
            if os.path.isfile(os.path.join(cand, '74')):
                return cand
        return arg
    tmp = tempfile.mkdtemp(prefix='fsfe_points_')
    with tarfile.open(arg) as t:
        try:
            t.extractall(tmp, filter='data')
        except TypeError:
            t.extractall(tmp)
    return os.path.join(tmp, 'points') if os.path.isdir(os.path.join(tmp, 'points')) else tmp

def table_value(path):
    t = open(path, errors='replace').read()
    m = re.search(r'points/74">74</A></TD>\s*<TD[^>]*>(.*?)</TD>\s*<td[^>]*>([-0-9.]+)</td>', t, re.S)
    if not m:
        return None, None
    return Dc(m.group(2)), re.sub('<[^>]+>', '', m.group(1)).strip()

def spec(Y):
    Dm = np.sqrt(((Y[:, None] - Y[None])**2).sum(-1)); return np.sort(Dm[np.triu_indices(len(Y), 1)])

def main():
    obj = sys.argv[1]
    pts = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else None
    tab = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else None
    h = sha(obj)
    print('object sha256: %s (%s)' % (h, 'matches the claimed object' if h == OBJ_SHA else 'DOES NOT MATCH the claimed object'))
    need(h == OBJ_SHA, 'object sha256 differs from the claimed object')
    rows = load(obj); X = arr(rows)
    print('object atoms: %d' % len(rows))
    E = check_minimum('object Fe_74', rows, X)
    need(abs(E - CLAIMED) < Dc('1e-15'), 'energy does not match the claimed value')
    print('|E - claimed| = %.3e' % float(abs(E - CLAIMED)))

    if tab:
        tv, pg = table_value(tab)
        if tv is None:
            need(False, 'could not parse the Fe_74 row of the supplied table page')
        else:
            print('supplied CCD FS_Fe table page sha256 %s: Fe_74 row %s (%s)' % (sha(tab), tv, pg))
            need(tv == TABLE, 'supplied table page Fe_74 row differs from the recorded table value')
    marg = TABLE - E
    print('table row FS_Fe N = 74: %s; margin table - object = %.9f eV (needs >= 1e-4)' % (TABLE, float(marg)))
    need(marg >= MARGIN, 'margin below the table is less than 1e-4 eV')

    inc = os.path.join(PKG, 'the-record-we-beat', 'Fe_74_posted_polished_40digit.txt')
    need(sha(inc) == INC_POL_SHA, 'bundled polished posted structure sha256 differs')
    irows = load(inc); IX = arr(irows)
    Ei = check_minimum('posted Fe_74 polished (bundled)', irows, IX)
    mi = Ei - E
    print('margin polished posted - object = %.9f eV (needs >= 1e-4)' % float(mi))
    need(mi >= MARGIN, 'margin below the polished posted structure is less than 1e-4 eV')
    sd = float(np.abs(spec(X) - spec(IX)).max())
    print('largest difference of sorted pair-distance spectra, object vs polished posted: %.4f A (different basins)' % sd)
    need(sd > 0.01, 'object and posted structure have the same pair-distance spectrum')

    if pts:
        pd = points_dir(pts)
        worst = 0.0; CAL = {}
        for n in CAL_NS:
            f = os.path.join(pd, str(n))
            if not os.path.isfile(f):
                need(False, 'calibration point file %d not found' % n); continue
            r = load(f)
            CAL[n] = (float(energy_grad_np(arr(r))[0]), float(eg_dec(r)[0]))
        for n in CAL_NS:
            if n in CAL:
                tv = CAL_TABLE[n]; e1 = abs(CAL[n][0] - tv); e2 = abs(CAL[n][1] - tv); worst = max(worst, e1, e2)
                print('calibration Fe_%d: table %.10f, numpy %.10f (|diff| %.2e), 40-digit %.10f (|diff| %.2e)'
                      % (n, tv, CAL[n][0], e1, CAL[n][1], e2))
        print('calibration: %d posted Fe point files, largest |computed - table| = %.2e eV (needs < 1e-7)' % (len(CAL), worst))
        need(len(CAL) == 10 and worst < 1e-7, 'calibration failed: a posted Fe energy is not reproduced to 1e-7 eV')
        f74 = os.path.join(pd, '74')
        if os.path.isfile(f74):
            hp = sha(f74)
            print('posted CCD FS_Fe point file 74 sha256: %s (%s)' % (hp, 'matches the 2026-12-19 fetch' if hp == POSTED74_SHA else 'differs from the 2026-12-19 fetch'))
            need(hp == POSTED74_SHA, 'posted Fe_74 point file differs from the 2026-12-19 fetch')
            pr = load(f74); PX = arr(pr)
            E0 = float(energy_grad_np(PX)[0])
            Xq, Eq, gq, it = polish_np(PX)
            print('posted Fe_74 as published: E = %.12f; polished (numpy Newton, %d steps): E = %.12f; gradient 2-norm %.3e' % (E0, it, Eq, gq))
            mp_ = Eq - float(E)
            print('posted Fe_74 polished is above the object by %.9f eV (needs >= 1e-4)' % mp_)
            need(gq < 1e-10, 'posted Fe_74 polish did not converge')
            need(mp_ >= 1e-4, 'polished posted Fe_74 is not at least 1e-4 eV above the object')
            need(abs(Eq - float(Ei)) < 1e-9, 'polished posted Fe_74 differs from the bundled 40-digit polish')
    else:
        print('note: no CCD FS_Fe points directory given; calibration and the posted-file polish were skipped')
        print('      (pass it as the second argument, or set V3R1T4S_FS_FE_POINTS; see RUN_IT_YOURSELF.md)')
    print('FAIL' if fails else 'PASS')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
