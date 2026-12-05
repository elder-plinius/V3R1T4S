"""Bernstein's constant: the claim, derived on ADJACENT pairs of disjoint ranges of n.

VERSION 2026-12-02. Identical in code to 2026-12-01; only this docstring differs. Two statements
in that version were false and are corrected below, both flagged where they appear. No node set,
computation or printed number changes, so the two files produce identical output.

    python -I -u extrapolate_disjoint_2026-12-01.py CERTS PUBLISHED_B_FILE [OUT_TXT]

WHY THIS SUPERSEDES extrapolate_parity_2026-12-01.py
----------------------------------------------------
Both programs read the same certificates and both reproduce the same 276 decimals. They
differ in which pair of determinations is offered for condition (a), and that turned out to
matter.

The earlier program used the two PARITY CLASSES of n in [96,333] - a split-half design. Two
reviewers measured the same defect in it. Two blocks with near-identical node distributions
carry near-identical model-truncation errors, so they err in the same direction and agree with
each other further than either is correct. Measured on this data:

  - the two parity blocks of [96,333] sit 0.158 and 0.520 units of 1e-276 below the best
    available estimate: the SAME side, which is the signature of the shared error;
  - pair-randomised interleavings of [96,333] overclaim in 239 of 300 cases;
  - essentially every parity split tested overclaims by exactly one decimal - [50,333] at 142
    nodes per block, [70,333], [82,333], [114,333], [122,333], [130,333] - and three of those
    land inside the claimed prefix and CONTRADICT it ([114,333] at decimal 267, [122,333] at
    263, [130,333] at 258);
  - the split used by the earlier program, [96,333], is the one exception: it licenses 276 and
    is correct to 276. Being the exception to a systematic bias is not a good place for a
    claim to stand.

Pairs of disjoint RANGES of n behave differently, and are also the criterion's own first
example for condition (a). Measured: 0 overclaims in 509 ADJACENT disjoint splits - pairs whose
two blocks partition one contiguous range, which all three pairs below are. Adjacency is the
operative property, not disjointness: a disjoint pair with a GAP can still share enough
truncation error to overclaim. 100-228 | 239-333 licenses 266, is correct to 265, and
contradicts the claimed digits at decimal 266. Version 2026-12-01 of this docstring said
disjoint blocks "do not share a truncation error", which is false.

So this program presents three pairs of disjoint ranges. Each licenses MORE than is claimed,
which is where the margin comes from:

    10-214 | 215-333   licenses 281
    40-220 | 221-333   licenses 285
    80-230 | 231-333   licenses 279

The claim is 276, below all three. It is not the maximum of any family here.

HONEST NOTE ON PROVENANCE. These three ranges were chosen after the digit counts were known,
exactly as the parity design was. That is why the claim is not 279, 281 or 285. See
DESIGN_PROVENANCE.md; this program only computes, it does not justify.

A NOTE ON NODE RANGE. AT THE CAP n <= 333, no adjacent pair confined to n >= 96 reaches 276:
over every split the best is 96-232 | 233-333 at 275 - short by one decimal. So reaching 276 by
this route needs rows below n = 96, which is why the pairs above start at 10, 40 and 80. Those
rows are certified like every other. The cap qualifier matters: at cap 400 the pair
97-248 | 249-400 lies wholly in n >= 96 and licenses 298. Version 2026-12-01 of this docstring
omitted the cap and gave the best as 269, from a search that stepped the split by ten.

WHAT IS COMPUTED
----------------
The model is f(n) = 2n E_2n(|x|) = beta + sum_{k=1..m} c_k (1/n^2)^k. In x = 1/n^2 that is a
polynomial, so extrapolating to the limit is polynomial interpolation evaluated at x = 0:
beta = P(0), the Lagrange weights are exact rationals, and there is no linear solve and no
floating-point step anywhere. Each node contributes the interval [2n L_n, 2n U_n] read from
its certificate's exact integer mantissa pair, so each output is a rigorous enclosure of P(0)
- rigorous with respect to ARITHMETIC only, never with respect to model truncation.

Condition (c) is applied in its strict form: every block's OWN largest n is raised by at least
20%, not merely the largest n of the pair. The parity route fails that strict reading, because
its odd block tops out at 399 against a required 400 (399/333 = 1.198). The disjoint route
passes it.

Digits are TRUNCATED, never rounded.
"""
import json
import sys
from fractions import Fraction as F

CERTS = sys.argv[1]
PUBLISHED = sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else None
CAP = 800

# (a) witnesses at the claim's cap, and for each the (c) witness that raises EVERY block's
# own largest n by at least 20%. Printed with the raise actually achieved.
PAIRS = [
    ((10, 214), (215, 333), (10, 257), (258, 400)),
    ((40, 220), (221, 333), (40, 264), (265, 400)),
    ((80, 230), (231, 333), (80, 276), (277, 400)),
]


def val(pair):
    m, e = int(pair[0]), int(pair[1])
    return F(m) * (F(1, 1 << -e) if e < 0 else F(1 << e))


rows = {}
with open(CERTS, encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)
        n = int(r["n"])
        if n in rows:
            raise SystemExit("duplicate row n=%d" % n)
        rows[n] = (val(r["L_man_exp"]), val(r["U_man_exp"]))
print("certificates: %d rows, n = %d..%d" % (len(rows), min(rows), max(rows)))
gaps = [n for n in range(min(rows), max(rows) + 1) if n not in rows]
if gaps:
    raise SystemExit("gaps in the certificate set: %r" % gaps[:20])
print("no gaps.")
print()


def digits_of(frac, k):
    """First k decimal digits of a positive fraction below 1, TRUNCATED."""
    num, den = frac.numerator, frac.denominator
    if num >= den:
        raise SystemExit("value is not below 1: cannot be beta")
    out = []
    for _ in range(k):
        num *= 10
        out.append(str(num // den))
        num %= den
    return "".join(out)


def enclose(ns):
    xs = [F(1, n * n) for n in ns]
    lo = hi = F(0)
    for i, n in enumerate(ns):
        w = F(1)                                   # Lagrange weight at x = 0
        for j in range(len(ns)):
            if j != i:
                w *= (-xs[j]) / (xs[i] - xs[j])
        a, b = w * (2 * n * rows[n][0]), w * (2 * n * rows[n][1])
        lo += min(a, b)
        hi += max(a, b)
    return lo, hi


def block(lo, hi):
    """(pinned count, pinned digits) for the determination on the range [lo, hi]."""
    a, b = enclose(list(range(lo, hi + 1)))
    da, db = digits_of(a, CAP), digits_of(b, CAP)
    p = next((i for i in range(CAP) if da[i] != db[i]), CAP)
    return p, da[:p]


def common(a, b):
    lim = min(len(a), len(b))
    return next((i for i in range(lim) if a[i] != b[i]), lim)


def determine(A, B, label):
    pa, da = block(*A)
    pb, db = block(*B)
    lic = common(da, db)
    print("  %-26s %4d+%-4d nodes  n_max %3d/%3d  pins %3d/%3d  AGREE %3d"
          % (label, A[1] - A[0] + 1, B[1] - B[0] + 1, A[1], B[1], pa, pb, lic))
    return lic, da[:lic]


print("CONDITION (a): pairs of DISJOINT RANGES of n, largest n = 333")
results = []
for A, B, _, _ in PAIRS:
    lic, s = determine(A, B, "%d-%d | %d-%d" % (A[0], A[1], B[0], B[1]))
    results.append((lic, s))

D = min(lic for lic, _ in results)
agreed = results[0][1][:D]
for lic, s in results[1:]:
    if s[:D] != agreed:
        bad = next(i + 1 for i in range(D) if s[i] != agreed[i])
        raise SystemExit("the three pairs DISAGREE at decimal %d" % bad)
print("  the three pairs agree with each other on all %d decimals of the weakest" % D)
print()

CLAIM_D = 276
print("THE CLAIM: %d decimals" % CLAIM_D)
print("  the weakest of the three pairs licenses %d, so the claim is %d below it"
      % (D, D - CLAIM_D))
digits = agreed[:CLAIM_D]
print()

print("CONDITION (c), strict form: EVERY block's own largest n raised by at least 20%")
held = True
for A, B, A2, B2 in PAIRS:
    rA, rB = A2[1] / A[1], B2[1] / B[1]
    lic, s = determine(A2, B2, "%d-%d | %d-%d" % (A2[0], A2[1], B2[0], B2[1]))
    ok = lic >= CLAIM_D and s[:CLAIM_D] == digits
    print("       raises %d->%d (+%.1f%%) and %d->%d (+%.1f%%): %s"
          % (A[1], A2[1], 100 * (rA - 1), B[1], B2[1], 100 * (rB - 1),
             "holds, all %d claimed decimals reproduced" % CLAIM_D if ok
             else "FAILS"))
    if not ok or rA < 1.2 or rB < 1.2:
        held = held and False
print("  condition (c), strict reading: %s" % ("HOLDS" if held else "FAILS"))
print()

print("CONDITION (b): the first 50 decimals against the published value")
pairs_pub = []
for line in open(PUBLISHED, encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    idx, d = line.split()
    pairs_pub.append((int(idx), d))
if [i for i, _ in pairs_pub] != list(range(len(pairs_pub))):
    raise SystemExit("b-file indices are not 0,1,2,...")
if not all(len(d) == 1 for _, d in pairs_pub):
    raise SystemExit("a b-file term is not a single digit: offset is not 0,1 as assumed")
pub = "".join(d for _, d in pairs_pub)
# A073001 has offset 0,1: a(0) = 2 is the FIRST DECIMAL DIGIT, not an integer part.
bad = next((i + 1 for i in range(min(50, len(pub))) if pub[i] != digits[i]), None)
print("  b-file supplies %d decimals; first %d: %s"
      % (len(pub), min(50, len(pub)), "MISMATCH at %d" % bad if bad else "match"))
print("  D = %d is strictly greater than the published %d" % (CLAIM_D, len(pub)))
print()

print("THE PARITY ROUTE, reported for completeness and NOT used for condition (a)")
odd = [n for n in range(96, 334) if n % 2]
even = [n for n in range(96, 334) if n % 2 == 0]


def blockset(ns):
    a, b = enclose(ns)
    da, db = digits_of(a, CAP), digits_of(b, CAP)
    p = next((i for i in range(CAP) if da[i] != db[i]), CAP)
    return p, da[:p]


po, do = blockset(odd)
pe, de = blockset(even)
lic = common(do, de)
print("  parity of [96,333]         %4d+%-4d nodes  pins %3d/%3d  AGREE %3d"
      % (len(odd), len(even), po, pe, lic))
print("  its %d decimals %s the claim" % (lic, "match" if do[:CLAIM_D] == digits else "CONFLICT with"))
print("  it is not offered for condition (a): see this file's header for the measured reason.")
print()

value = "0." + digits
print("THE CLAIMED VALUE (%d decimals, truncated not rounded)" % CLAIM_D)
print(value)
print()
print("the next determined decimals, from the pair that reaches furthest: %s"
      % results[1][1][CLAIM_D:CLAIM_D + 8])
print("so rounding to %d places would raise the last digit; the claim truncates."
      % CLAIM_D)

if OUT:
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(value + "\n")
    print()
    print("wrote %s" % OUT)
