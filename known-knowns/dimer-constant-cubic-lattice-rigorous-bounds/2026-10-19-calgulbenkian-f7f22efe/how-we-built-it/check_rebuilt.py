#!/usr/bin/env python3
"""Check a rebuilt cert_4d_332.txt.  Usage: python3 -I check_rebuilt.py CERTFILE

Standard library plus the package's checker library (verify-it-yourself/cwcheck.py).
1  the file holds 1404 data rows (lines that are not comments)
2  the rows are exactly the 1404 orbits of sector 9 at (3,3,2), every listed product (XY v)_u equals the product
   recomputed from the definitions, and the exact maximum ratio equals the claimed one
3  the sha256 of the file is compared with that of the shipped object/cert_4d_332.txt.  This is reported only: a
   rebuilt file that passes 1 and 2 but differs in bytes would be a different valid certificate of the same ratio.
The last line is REBUILT CERTIFICATE VERIFIED (exit status 0) or REBUILT CERTIFICATE NOT VERIFIED (exit status 1).
"""
import hashlib, os, sys
here = os.path.dirname(os.path.abspath(__file__))
pkg = os.path.dirname(here)
sys.path.insert(0, os.path.join(pkg, 'verify-it-yourself'))
import cwcheck as cw

EXP = (4527733104115888037323625277988191910329450496, 3349983888759867418883092542107779072)
ROWS = 1404
path = sys.argv[1]
ok_all = True


def report(name, ok):
    global ok_all
    ok_all = ok_all and ok
    print('%s %s' % ('PASS' if ok else 'FAIL', name), flush=True)


rows = cw.read_cert(path)
report('%d data rows (expected %d)' % (len(rows), ROWS), len(rows) == ROWS)
if ok_all:
    L = cw.Layer([3, 3, 2])
    reps, oid = L.orbits(9)
    x = [None] * len(reps)
    listed = [None] * len(reps)
    good = len(reps) == ROWS
    for idn, mask, xv, tv in rows:
        if not good or mask not in oid or oid[mask] != idn or reps[idn] != mask or x[idn] is not None or xv <= 0 or tv is None:
            good = False
            break
        x[idn] = xv
        listed[idn] = tv
    good = good and all(v is not None for v in x)
    report('the rows are exactly the %d orbits of sector 9, each with a positive entry and a listed product' % ROWS, good)
    if good:
        X, Y = cw.sector_blocks(L, 9)
        z = cw.matvec(X, cw.matvec(Y, x))
        mism = sum(1 for r in range(len(z)) if listed[r] != z[r])
        report('every listed product equals the recomputed one (%d mismatches)' % mism, mism == 0)
        u = cw.argmax_ratio(z, x)
        report('exact maximum ratio %d/%d equals the claimed ratio' % (z[u], x[u]), z[u] * EXP[1] == EXP[0] * x[u])
        b = cw.bound_from_ratio(z[u], x[u], 2 * L.N)
        print('bound from this ratio, ten places, rounded up: %s' % ((b * 10 ** 10).to_integral_value(rounding='ROUND_CEILING') / 10 ** 10))
got = hashlib.sha256(open(path, 'rb').read()).hexdigest()
ref = hashlib.sha256(open(os.path.join(pkg, 'object', 'cert_4d_332.txt'), 'rb').read()).hexdigest()
print('sha256 of the rebuilt file:   %s' % got)
print('sha256 of the shipped object: %s (%s)' % (ref, 'identical' if got == ref else 'DIFFERENT bytes'))
print('REBUILT CERTIFICATE VERIFIED' if ok_all else 'REBUILT CERTIFICATE NOT VERIFIED')
sys.exit(0 if ok_all else 1)
