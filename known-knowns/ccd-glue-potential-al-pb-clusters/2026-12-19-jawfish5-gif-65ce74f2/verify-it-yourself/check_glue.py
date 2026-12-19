#!/usr/bin/env python3
# Standalone checker for the glue Al/Pb claim: Pb_120, Al_123, Al_104, Al_130.
# Python 3 standard library + numpy. Potential: verify-it-yourself/glue_core.py (constants copied from
# the Wales GMIN sources Alglue.f and Pbglue.f).
#
# usage: check_glue.py [AL_POINTS_DIR] [PB_POINTS_DIR] [AL_TABLE_HTML] [PB_TABLE_HTML]
#   AL_POINTS_DIR / PB_POINTS_DIR: unpacked CCD point directories (files named 3, 4, ...). If given, the
#     checker calibrates the potential on 10 posted point files of that metal and polishes the posted
#     structures of the claimed sizes.
#   AL_TABLE_HTML / PB_TABLE_HTML: copies of the CCD table pages; the claimed rows are re-read from them.
# Environment equivalents: V3R1T4S_GLUE_AL_POINTS, V3R1T4S_GLUE_PB_POINTS, V3R1T4S_GLUE_AL_TABLE,
#   V3R1T4S_GLUE_PB_TABLE.
import sys, os, hashlib, re
from decimal import Decimal as Dc
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glue_core import (load, arr, energy_grad_np, hessian_np, fd_gradient_np, fd_hessian_np, polish_np,
                       geometry, spectrum, eg_hp, gnorm_hp)

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
MARGIN = Dc('0.0001')
GTOL = Dc('1e-10')

# label, family, N, table value, claimed energy (45-digit), object sha256, polished posted sha256, posted file sha256
CELLS = [
    ('Pb_120', 'pb', 120, Dc('-196.361528'), Dc('-196.7429147320396129634105614'),
     '65ce74f2f5b2e0f591664c545a0e34984b0383bb8569d26464554d91970f0220',
     '678825cb15fc90a8a0e99fbabd5da4301b4ac0b2549e524410831635e197c4a8',
     'd0c755aebc2eba2842b96f217921d5fa7a9e7552f339ab5491915e0f1520d0ce'),
    ('Al_123', 'al', 123, Dc('-362.088084'), Dc('-362.1444887306743410923984144'),
     '70b3d6593f38c93b4d776deb567d764c6356f20958ae0053454547d9b5ed2e16',
     '97576332c5b43c4a74f988afa4da6fb177f537d1667beb8618fc280253c857cd',
     'cf040472dbeb58c7448ab1e86f31fedf79b417cde28d417758639e5316d2535d'),
    ('Al_104', 'al', 104, Dc('-303.576439'), Dc('-303.6104821957113188641705290'),
     '256a56228d005b2fe93a8b0d89e97948c9a912e42eefb6f6cb6c55f5d01a062e',
     '91f2a5b7257a913e52bb1df4b810cc4b68bea2c74508f4990ee07f18428c9163',
     '448d61e35ba8d5d3740f67c794594ca66e272b30f9a428b24cfd68fb7df41ea2'),
    ('Al_130', 'al', 130, Dc('-383.890586'), Dc('-383.9213109453998335093084628'),
     '437c6b6db3ed923fe6f331af4238982feb768da087b2d3c615e1083488200634',
     'eda04eef43ec5aee150cc750de26d98247352e753f43da4ec694479d0a54aabb',
     '4126d9b8924511213194fb60a2bee666ca3acb8d375dbb6aedea830356bf13e7'),
]
BOND = {'al': 3.6, 'pb': 4.3}     # connectivity cut-off, Angstrom (nearest-neighbour distances are about 2.8 / 3.4)
CAL = {'al': [17, 36, 58, 77, 95, 112, 141, 156, 171, 186],
       'pb': [14, 29, 47, 63, 82, 97, 111, 128, 143, 157]}
fails = []

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def need(cond, why):
    if not cond:
        fails.append(why); print('FAIL reason:', why)

def check_minimum(name, fam, N, path):
    rows = load(path); X = arr(rows)
    need(len(rows) == N, '%s does not have %d atoms (found %d)' % (name, N, len(rows)))
    if len(rows) != N or N < 3:
        return None, None, None
    E2, g2 = energy_grad_np(fam, X)
    Eh, Gh = eg_hp(fam, rows, 45)
    gn = gnorm_hp(Gh)
    H = hessian_np(fam, X)
    ev = np.linalg.eigvalsh(H)
    nz = int(np.sum(np.abs(ev) < 1e-6)); neg = int(np.sum(ev < -1e-6))
    fdg = float(np.abs(fd_gradient_np(fam, X) - g2).max())
    fdH = float(np.abs(fd_hessian_np(fam, X) - H).max())
    dmin, conn = geometry(X, BOND[fam])
    print('%s: atoms %d' % (name, len(rows)))
    print('%s: energy double %.12f ; energy 45-digit Decimal %s ; |double - 45-digit| %.2e' % (name, E2, format(Eh, '.22f'), abs(E2 - float(Eh))))
    print('%s: gradient 2-norm 45-digit %.3e (needs < 1e-10); analytic gradient vs central finite differences: max |diff| %.2e' % (name, float(gn), fdg))
    print('%s: analytic Hessian %dx%d (double): %d near-zero modes (|lambda| < 1e-6), %d negative; eigenvalues 1-8: %s'
          % (name, 3 * N, 3 * N, nz, neg, ' '.join('%.4e' % v for v in ev[:8])))
    print('%s: analytic Hessian vs central finite differences of the analytic gradient: max |diff| %.2e' % (name, fdH))
    print('%s: min interatomic distance %.4f A; connected (pairs closer than %.1f A): %s' % (name, dmin, BOND[fam], 'yes' if conn else 'no'))
    need(abs(E2 - float(Eh)) < 1e-9, '%s double and 45-digit energies disagree' % name)
    need(gn < GTOL, '%s gradient norm too large' % name)
    need(fdg < 1e-6, '%s analytic gradient disagrees with finite differences' % name)
    need(fdH < 1e-6, '%s analytic Hessian disagrees with finite differences' % name)
    need(nz == 6 and neg == 0, '%s is not a certified local minimum (needs exactly 6 near-zero and 0 negative modes)' % name)
    need(dmin > 2.0 and conn, '%s has overlapping atoms or is not connected' % name)
    return Eh, X, rows

def table_rows(path, cells):
    t = open(path, errors='replace').read()
    out = {}
    for n in cells:
        m = re.search(r'points/%d">\s*%d\s*</A></TD>\s*<TD[^>]*>(.*?)</TD>\s*<TD[^>]*>\s*([-0-9.]+)\s*</TD>' % (n, n), t, re.S)
        if m:
            out[n] = (Dc(m.group(2)), re.sub('<[^>]+>', '', m.group(1)).strip())
    return out

def points_file(d, n):
    for c in (os.path.join(d, str(n)), os.path.join(d, 'points', str(n))):
        if os.path.isfile(c):
            return c
    return None

def all_table_values(fam):
    # table energies of the calibration sizes, read from the saved rows below (CCD values, 6 decimals)
    return CAL_TABLE[fam]

CAL_TABLE = {
 'al': {17: -41.750455, 36: -97.324952, 58: -163.479187, 77: -221.514884, 95: -276.204093,
        112: -328.390553, 141: -418.022390, 156: -464.682681, 171: -511.527235, 186: -558.089863},
 'pb': {14: -16.488673, 29: -39.653184, 47: -69.227454, 63: -96.835577, 82: -129.829950,
        97: -156.124859, 111: -180.771206, 128: -210.764087, 143: -238.007461, 157: -263.019401},
}

def main():
    args = [a if a else None for a in sys.argv[1:5]]
    while len(args) < 4:
        args.append(None)
    env = os.environ
    pts = {'al': args[0] or env.get('V3R1T4S_GLUE_AL_POINTS') or None,
           'pb': args[1] or env.get('V3R1T4S_GLUE_PB_POINTS') or None}
    tabs = {'al': args[2] or env.get('V3R1T4S_GLUE_AL_TABLE') or None,
            'pb': args[3] or env.get('V3R1T4S_GLUE_PB_TABLE') or None}
    results = {}
    for (lab, fam, N, TV, CE, osha, isha, psha) in CELLS:
        print('=== %s (glue %s, N = %d) ===' % (lab, fam.upper() if fam == 'pb' else 'Al', N))
        obj = os.path.join(PKG, 'object', lab + '.txt')
        h = sha(obj)
        print('object %s sha256: %s (%s)' % (lab, h, 'matches the claimed object' if h == osha else 'DOES NOT MATCH the claimed object'))
        need(h == osha, 'object %s sha256 differs from the claimed object' % lab)
        E, X, rows = check_minimum('object ' + lab, fam, N, obj)
        if E is None:
            continue
        need(abs(E - CE) < Dc('1e-15'), 'object %s energy does not match the claimed value' % lab)
        print('|E - claimed| = %.3e' % float(abs(E - CE)))
        inc = os.path.join(PKG, 'the-record-we-beat', lab + '_posted_polished.txt')
        need(sha(inc) == isha, 'bundled polished posted %s sha256 differs' % lab)
        Ei, XI, _ = check_minimum('posted %s polished (bundled)' % lab, fam, N, inc)
        mt = TV - E; mi = Ei - E
        print('table row %s: %s; margin table - object = %.9f eV (needs >= 1e-4)' % (lab, TV, float(mt)))
        print('margin polished posted - object = %.9f eV (needs >= 1e-4)' % float(mi))
        need(mt >= MARGIN, '%s margin below the table is less than 1e-4 eV' % lab)
        need(mi >= MARGIN, '%s margin below the polished posted structure is less than 1e-4 eV' % lab)
        sd = float(np.abs(spectrum(X) - spectrum(XI)).max())
        print('largest difference of sorted pair-distance spectra, object vs polished posted: %.4f A (different basins)' % sd)
        need(sd > 0.01, '%s object and posted structure have the same pair-distance spectrum' % lab)
        results[lab] = (E, Ei)
        if tabs[fam]:
            tr = table_rows(tabs[fam], [N]).get(N)
            if tr is None:
                need(False, 'could not parse the %s row of the supplied table page' % lab)
            else:
                print('supplied CCD glue %s table page sha256 %s: %s row %s (%s)' % (fam, sha(tabs[fam]), lab, tr[0], tr[1]))
                need(tr[0] == TV, 'supplied table page %s row differs from the recorded table value' % lab)
    for fam in ('al', 'pb'):
        if not pts[fam]:
            continue
        worst = 0.0; cnt = 0
        for n in CAL[fam]:
            f = points_file(pts[fam], n)
            if not f:
                need(False, 'calibration point file %s %d not found' % (fam, n)); continue
            rows = load(f)
            e2 = energy_grad_np(fam, arr(rows))[0]
            eh = float(eg_hp(fam, rows, 30)[0])
            tv = CAL_TABLE[fam][n]
            d1 = abs(e2 - tv); d2 = abs(eh - tv); worst = max(worst, d1, d2); cnt += 1
            print('calibration %s_%d: table %.6f, numpy %.9f (|diff| %.2e), 30-digit %.9f (|diff| %.2e)' % (fam.capitalize() if fam == 'al' else 'Pb', n, tv, e2, d1, eh, d2))
        print('calibration glue %s: %d posted point files, largest |computed - table| = %.2e eV (needs <= 1e-6)' % (fam, cnt, worst))
        need(cnt == 10 and worst <= 1e-6, 'calibration failed for glue %s' % fam)
        for (lab, f2, N, TV, CE, osha, isha, psha) in CELLS:
            if f2 != fam:
                continue
            f = points_file(pts[fam], N)
            if not f:
                need(False, 'posted point file %s not found' % lab); continue
            hp = sha(f)
            print('posted CCD point file %s sha256: %s (%s)' % (lab, hp, 'matches the 2026-12-19 fetch' if hp == psha else 'differs from the 2026-12-19 fetch'))
            need(hp == psha, 'posted %s point file differs from the 2026-12-19 fetch' % lab)
            PX = arr(load(f))
            E0 = energy_grad_np(fam, PX)[0]
            Xq, Eq, gq, it = polish_np(fam, PX)
            Eobj = float(results[lab][0])
            print('posted %s as published: E = %.12f; polished (numpy Newton, %d steps): E = %.12f; gradient 2-norm %.3e (needs < 1e-8)' % (lab, E0, it, Eq, gq))
            print('posted %s polished is above the object by %.9f eV (needs >= 1e-4)' % (lab, Eq - Eobj))
            need(gq < 1e-8, 'posted %s polish did not converge (gradient 2-norm >= 1e-8)' % lab)
            need(Eq - Eobj >= 1e-4, 'polished posted %s is not at least 1e-4 eV above the object' % lab)
            need(abs(Eq - float(results[lab][1])) < 1e-9, 'polished posted %s differs from the bundled polish' % lab)
    if not (pts['al'] or pts['pb']):
        print('note: no CCD points directories given; calibration on posted point files and polishing of the posted')
        print('      structures were skipped (the bundled polished posted structures are checked above).')
        print('      See RUN_IT_YOURSELF.md for the optional arguments.')
    print('FAIL' if fails else 'PASS')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
