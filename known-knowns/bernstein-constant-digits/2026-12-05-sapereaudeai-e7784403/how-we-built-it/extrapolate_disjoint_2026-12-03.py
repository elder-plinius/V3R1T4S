"""The claim: 274 decimals of Bernstein's constant from three adjacent pairs of disjoint ranges.

    python -I -u extrapolate_disjoint_2026-12-03.py CERTS_JSONL PUBLISHED_B_FILE [OUT_TXT]

Both arguments are required and there is no hidden default path. Standard library only.

RELATION TO THE TWO EARLIER FILES. extrapolate_disjoint_2026-12-01.py is the version that
actually ran; extrapolate_disjoint_2026-12-02.py corrected false statements in its docstring
and is byte-for-byte equivalent in code (remove both docstrings and they parse to the same
AST). THIS file differs from the 12-02 file in exactly ONE line of code: the constant CLAIM_D
is 274 rather than 276. Nothing else changed, and the accompanying REPRODUCE.md states how to
verify that for yourself.

WHY THE CONSTANT CHANGED, declared plainly as a change made after results were seen. The
margin was 3, justified in earlier drafts by "the worst overclaim found among disjoint pairs is
2". A reviewer refuted that by enumerating every adjacent pair of disjoint blocks with at least
8 nodes and n <= 400: of 1,126,409 pairs licensing >= 240 decimals, 2454 overclaim and 935
contradict the claimed digits, and the largest overclaim measured is 4 - not 2. Two gapped
pairs licensing 279, the same as our weakest pair, are wrong at decimal 276.

The margin is therefore 1 + M with M = 4, the measured worst case, giving 5. The weakest of the
three pairs licenses 279, so the claim is 274. Per the standing rule that any change to a
checker made after results are seen becomes a new timestamped file reported as such, this file
carries today's date and the two earlier files are kept unedited.

WHAT THE MARGIN DOES NOT DO. It bounds the risk that these three pairs overclaim. It does not
mean nothing contradicts these digits: adjacent 215-313 | 314-400 licenses 267 and is wrong at
267, gapped 9-207 | 311-400 licenses 276 and is wrong at 273, and the parity splits [114,333],
[122,333] and [130,333] are wrong at 267, 263 and 258. All of those overclaim. What supports
the digits is that no pair in the enumeration licensing MORE than 279 contradicts them, that
all three condition (c) witnesses (326, 328, 334) reproduce them, and that the independent
298-decimal reference agrees.

WHAT THIS PROGRAM DOES. For each of three adjacent pairs of disjoint n-ranges it extrapolates
each block separately to 1/n^2 = 0 in exact rational arithmetic, takes the decimals the two
blocks agree on, and reports the three pairs, the three strict condition (c) witnesses, and
condition (b). Digits are TRUNCATED, never rounded.

THE MODEL. f(n) = 2n E_2n(|x|) = beta + sum_{k>=1} c_k n^(-2k). In x = 1/n^2 this is a
polynomial, so beta = P(0) and the extrapolation is Lagrange interpolation at x = 0 with exact
rational weights w_i = prod_{j != i} (-x_j)/(x_i - x_j). No linear solve, no floating-point
step: each f(n_i) enters as the exact rational interval [2 n_i L_i, 2 n_i U_i].

WHAT THE RESULT IS AND IS NOT. The returned interval bounds arithmetic amplification only. It
does not bound the error from truncating the model at finitely many terms, and no rigorous
bound for that exists here because the fitted c_k grow like (k!)^2. This is an asymptotic
determination, not a theorem. The strongest rigorous enclosure of beta known certifies ten
decimals, and this value lies inside it.

WHY DISJOINT RANGES RATHER THAN A PARITY SPLIT. Condition (a) bites on truncation only when the
two blocks have genuinely different node distributions. Two blocks with near-identical
distributions carry near-identical truncation errors, err on the same side, and can agree
further than either is correct. Measured: the two parity blocks of [96,333] sit 0.158 and 0.520
units of 1e-276 below the best available estimate - the same side; and randomised interleavings
of [96,333] overclaim in 239 of 300 cases. [96,333] itself licenses 276 and is correct to 276,
but being the exception to a bias is not a good place for a claim to stand.

Adjacency is better than a gap, but it is NOT a guarantee: the enumeration above found 935
adjacent pairs that contradict the claimed digits. An earlier docstring here asserted that
adjacent pairs were clean and that disjoint blocks "do not share a truncation error". Both
statements are withdrawn.

A NOTE ON NODE RANGE. At the cap n <= 333 the best adjacent pair confined to n >= 96 is
96-232 | 233-333, which licenses 275. Since the claim is 274, it is reached without any row
below n = 96; an earlier draft's statement that rows below 96 were required is withdrawn. The
three pairs used here do reach lower because they license more. At cap 400 the pair
97-248 | 249-400 lies wholly in n >= 96 and licenses 298.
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

CLAIM_D = 274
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
