"""Put the six contradicting rivals of the 334-decimal claim through condition (c).

    python -I -B -u test_rivals_c_334_2026-12-06.py EXTRACT CLAIM_TXT

`find_rivals_334_2026-12-06.py` enumerated 12,070 designs and found six that contradict the
claim. This program does the thing the 274-decimal package could only do for six of its eleven
rivals: step each one up by 20% in both blocks' largest degree and ask what it then says.

Condition (c), as the bank defines it and as the pre-registration applies it: multiply each
block's own largest n by 1.2, rounding UP. A rival REVERTS if the stepped version agrees with
every claimed decimal it licenses. A rival SURVIVES if the stepped version still contradicts.

Two meanings of "survive" are kept apart, because conflating them flattered an earlier draft of
this project's own work:

  * STABILITY  - does the stepped design reproduce the rival's own contradicting digit?
  * PERSISTENCE - does the stepped design contradict the claim ANYWHERE inside what it licenses,
                  not necessarily at the same decimal?

Persistence is the stronger and more honest test, and it is the one reported as the verdict. A
design that stops contradicting at decimal 291 but starts contradicting at decimal 180 has not
been answered.

Every rival here is testable, because 1.2 x 400 = 480 and the ladder reaches 486. For the
274-decimal claim five of eleven rivals needed rows that did not exist and were reported as
UNTESTABLE; that gap is closed by the longer ladder, not by an argument.
"""
import io
import json
import math
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True

EXTRACT, CLAIMTXT = sys.argv[1], sys.argv[2]
DIGITS = 900

# The six found by find_rivals_334_2026-12-06.py, transcribed with their reported figures.
RIVALS = (
    (180, 234, 315, 360, 80, 163, 163),
    (190, 270, 291, 360, 20, 221, 221),
    (140, 247, 298, 380, 50, 254, 254),
    (170, 280, 311, 400, 30, 274, 273),
    (100, 234, 265, 360, 30, 275, 275),
    (60, 228, 279, 380, 50, 291, 291),
)

claim = io.open(CLAIMTXT, encoding="utf-8").read().strip()
if claim.startswith("0."):
    claim = claim[2:]
D = len(claim)


def val(pair):
    m, e = int(pair[0]), int(pair[1])
    return F(m) * (F(1, 1 << -e) if e < 0 else F(1 << e))


rows = {}
with io.open(EXTRACT, encoding="utf-8") as fh:
    for line in fh:
        if line.strip():
            r = json.loads(line)
            rows[int(r["n"])] = (val(r["L_man_exp"]), val(r["U_man_exp"]))
nmax = max(rows)


def digits_of(frac, k):
    num, den = frac.numerator, frac.denominator
    out = []
    for _ in range(k):
        num *= 10
        out.append(str(num // den))
        num %= den
    return "".join(out)


_cache = {}


def block(lo_n, hi_n):
    key = (lo_n, hi_n)
    if key in _cache:
        return _cache[key]
    ns = list(range(lo_n, hi_n + 1))
    xs = [F(1, n * n) for n in ns]
    lo = hi = F(0)
    for i, n in enumerate(ns):
        w = F(1)
        for j in range(len(ns)):
            if j != i:
                w *= (-xs[j]) / (xs[i] - xs[j])
        a, b = w * (2 * n * rows[n][0]), w * (2 * n * rows[n][1])
        lo += min(a, b)
        hi += max(a, b)
    da, db = digits_of(lo, DIGITS), digits_of(hi, DIGITS)
    p = next((i for i in range(DIGITS) if da[i] != db[i]), DIGITS)
    _cache[key] = (p, da[:p])
    return _cache[key]


def pair_licence(lo1, hi1, lo2, hi2):
    _, da = block(lo1, hi1)
    _, db = block(lo2, hi2)
    lim = min(len(da), len(db))
    k = next((i for i in range(lim) if da[i] != db[i]), lim)
    return k, da[:k]


print("claim under test: %d decimals; ladder reaches n = %d" % (D, nmax))
print()
reverted = survived = untestable = 0
for lo, split, up_lo, cap, gap, lic, at in RIVALS:
    s_split = int(math.ceil(split * 1.2))
    s_up_lo = int(math.ceil(up_lo * 1.2))
    s_cap = int(math.ceil(cap * 1.2))
    print("rival  %3d-%-3d | %3d-%-3d (gap %2d)  licenses %3d, contradicts at decimal %d"
          % (lo, split, up_lo, cap, gap, lic, at))
    print("  stepped +20%%: %3d-%-3d | %3d-%-3d   (needs n = %d)"
          % (lo, s_split, s_up_lo, s_cap, s_cap))
    if s_cap > nmax or s_up_lo >= s_cap:
        print("  UNTESTABLE: needs n = %d, ladder has %d" % (s_cap, nmax))
        untestable += 1
        print()
        continue
    k2, s2 = pair_licence(lo, s_split, s_up_lo, s_cap)
    inside = min(k2, D)
    j = next((x for x in range(inside) if s2[x] != claim[x]), None)
    stability = "reproduces" if (at - 1) < k2 and s2[at - 1] != claim[at - 1] else "does not reproduce"
    if j is None:
        print("  stepped licenses %3d and agrees with every claimed decimal it licenses: REVERTS"
              % k2)
        print("    (stability: the stepped design %s the original contradicting digit %d)"
              % (stability, at))
        reverted += 1
    else:
        print("  stepped licenses %3d and still contradicts, at decimal %d: SURVIVES" % (k2, j + 1))
        survived += 1
    print()

print("SUMMARY over the %d contradicting rivals" % len(RIVALS))
print("  revert under condition (c) : %d" % reverted)
print("  survive                    : %d" % survived)
print("  untestable                 : %d" % untestable)
print()
if survived == 0 and untestable == 0:
    print("Every contradicting design in the enumerated grid reverts when its degrees are")
    print("raised by 20%, and none is untestable. For the 274-decimal claim five of eleven")
    print("rivals were untestable for want of rows; that is now zero.")
else:
    print("NOT every rival is answered. The claim text must say so plainly.")
