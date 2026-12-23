#!/usr/bin/env python3
"""Z^4 dimer upper bound at (m1,m2,m3) = (3,3,2): standard library only.

1  brute-force trace identity on the 4D quotient (2,2,2), l = 4 (546803712 perfect matchings)
2  property C on the full 4D matrices (2,2,2) and (3,2,2)
3  the shipped sector-9 certificate (v = (XY)^4 1, 1404 orbits): layer, group (36 elements) and orbits rebuilt from
   the definitions, every listed (XY v)_u recomputed, exact ratio and bound
4  p = 4 iterates from the all-ones vector for every sector 0..9 (about 5 minutes; CW_QUICK=1 skips this):
   all ten sectors must give a ratio, sector 9 must be the largest and equal the shipped ratio, and no sector
   0..8 may exceed it

The last line is ALL CHECKS PASS, with exit status 0, only when steps 1 to 4 all ran and held.  A failed check ends
SOME CHECK FAILED with exit status 1.  A run without step 4 (CW_QUICK=1) that finds no error ends INCOMPLETE with
exit status 3: the bound needs the comparison with sectors 0 to 8.
"""
import os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import cwcheck as cw
from decimal import Decimal

claim = os.path.dirname(here)
ok_all = True
full = False        # True only when the all-sector step ran to its end


def report(name, ok, extra=''):
    global ok_all
    ok_all = ok_all and ok
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, extra), flush=True)


report('trace identity (2,2,2), l=4', cw.cmd_trace([2, 2, 2], 4))
report('property C (2,2,2)', cw.cmd_propc([2, 2, 2]))
report('property C (3,2,2)', cw.cmd_propc([3, 2, 2]))
t0 = time.time()
res = cw.cmd_cert([3, 3, 2], 9, os.path.join(claim, 'object', 'cert_4d_332.txt'))
exp = (4527733104115888037323625277988191910329450496, 3349983888759867418883092542107779072)
if res is None:
    report('certificate', False)
else:
    num, den, b = res
    report('sector 9 exact ratio equals the shipped one; l4 <= %s (ten places, rounded up), rounded up to six places %s' % ((b * 10 ** 10).to_integral_value(rounding='ROUND_CEILING') / 10 ** 10, cw.ceil6(b)),
           num * exp[1] == exp[0] * den and cw.ceil6(b) == Decimal('0.584015'), '%.0fs' % (time.time() - t0))
    if os.environ.get('CW_QUICK') != '1':
        per = []
        best = cw.cmd_iter([3, 3, 2], 4, per)
        b4, sec, n4, d4 = best[4]
        report('all sectors at p=4: maximum %.10f in sector %d; equals the shipped ratio' % (b4, sec),
               sec == 9 and n4 * exp[1] == exp[0] * d4 and b4 == b)
        seen = sorted(r[0] for r in per)
        low = sorted(r[0] for r in per if r[0] != 9 and r[2] * exp[1] <= exp[0] * r[3])
        report('all ten sectors 0..9 gave a ratio at p=4 (%d of 10 did) and none of sectors 0..8 exceeds the shipped sector-9 ratio (%d of 9 are at or below it)' % (len(set(seen) & set(range(10))), len(low)),
               seen == list(range(10)) and low == list(range(9)))
        full = True
if not ok_all:
    print('SOME CHECK FAILED')
    sys.exit(1)
if not full:
    print('INCOMPLETE: no check that ran found an error, but sectors 0 to 8 were not compared with sector 9 (CW_QUICK=1)')
    sys.exit(3)
print('ALL CHECKS PASS')
sys.exit(0)
