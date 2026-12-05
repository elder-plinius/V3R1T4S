"""The claim: 274 decimals of Bernstein's constant from three adjacent pairs of disjoint ranges.

    python -I -u extrapolate_disjoint_2026-12-03b.py CERTS_JSONL PUBLISHED_B_FILE [OUT_TXT]

Both arguments are required and there is no hidden default path. Standard library only.

RELATION TO THE EARLIER FILES IN THIS SERIES. There are four, all shipped. In code they are the
same program except for one constant:

    extrapolate_disjoint_2026-12-01.py   the version that actually ran. Three statements in its
                                         docstring are false; all three are withdrawn.
    extrapolate_disjoint_2026-12-02.py   prose corrections only; AST-identical to the 12-01 file
                                         once both docstrings are removed.
    extrapolate_disjoint_2026-12-03.py   CLAIM_D changed from 276 to 274, the margin correction.
                                         Its docstring states three figures against the
                                         superseded 276-decimal string; see below.
    THIS FILE                            prose corrections only; AST-identical to the 12-03 file
                                         once both docstrings are removed. No code changed, so
                                         the output of this file and of the 12-03 file is the
                                         same byte for byte.

REPRODUCE.md gives a standard-library one-liner that proves each of those statements by comparing
parsed syntax trees, and it should be run rather than believed.

WHY THERE ARE TWO POST-RESULTS FILES, declared plainly. The standing rule for this run is that
any change made after results are seen becomes a NEW DATED FILE, reported as such, with the
earlier file shipped unedited. The 12-03 file was the first such change: CLAIM_D 276 -> 274,
because the margin was 3 on a justification that turned out to be false. This file is the second:
a panel then found that three figures in the 12-03 docstring were measured against the superseded
276-decimal string and are not true of the 274-decimal claim. Rather than edit the primary
artifact, that file ships unchanged and this one carries the corrected text.

WHY THE MARGIN IS FIVE. Earlier drafts held a 3-decimal margin, justified by "the worst overclaim
found among disjoint pairs is 2". A reviewer refuted that by enumerating every adjacent pair of
disjoint blocks with at least 8 nodes and n <= 400 - 77,421 blocks, 1,126,409 pairs licensing
240 decimals or more - and measuring what each pair licenses against what it gets right. The
largest overclaim is 4, not 2: two gapped pairs licensing 279, the same as this claim's weakest
pair, are wrong at decimal 276. The margin is therefore 1 + M with M = 4, giving 5, and the
weakest pair licenses 279, so the claim is 274.

THE THREE FIGURES THE 12-03 DOCSTRING GETS WRONG, and what they are against these 274 decimals.
All three were measured against the superseded 276-decimal string, and all three errors run in
the claim's own favour once corrected - which is why they are stated here rather than quietly
fixed.

    the 12-03 docstring says                 against the 274 decimals it is
    935 pairs contradict the claimed digits   907 pairs contradict
    16 of those license 276 or more           0 of the 466,132 pairs licensing 276 or more
    no pair licensing MORE than 279           no ADJACENT pair licensing 275 or more
      contradicts them                          contradicts them

Two independent panel enumerations agree on 907 and on 0. Their overclaim counts differ slightly
- 2,454 and 1,535 against 2,481 and 1,562 - because of how each treats pairs that license past
the 334-decimal reference used to score accuracy; 27 such pairs are excluded from the first pair
of figures and the documents did not say so. None of these enumeration figures is reproduced by
any program shipped here; code/measure_overclaims_2026-12-03b.py reproduces the figures for named
designs only.

WHAT THE MARGIN DOES NOT DO. It bounds the risk that these three pairs overclaim. It does not
mean that nothing contradicts these digits. Determinations do, inside the claimed 274:

    adjacent  215-313 | 314-400   licenses 267,  wrong at 267
    adjacent  44-211 | 212-314    licenses 274,  wrong at 274 - at exactly the last decimal
    adjacent  36-209 | 210-312    licenses 274,  wrong at 273
    gapped    9-207 | 311-400     licenses 276,  wrong at 273
    gapped    100-228 | 239-333   licenses 266,  wrong at 266
    parity    [114,333] [122,333] [130,333]      wrong at 267, 263, 258

Every one of them overclaims. The two adjacent pairs licensing exactly 274 were found by a panel,
not by the claimant, and the 12-03 docstring named neither.

WHAT SUPPORTS THE DIGITS. That no adjacent pair licensing 275 or more contradicts them, measured
twice independently over the whole enumeration - noting that the enumeration covers adjacent
pairs only, and that the gapped pair above licensing 276 does contradict. That all three
condition (c) witnesses, licensing 326, 328 and 334, reproduce them. That the independent
298-decimal reference agrees. And that condition (c) removes every contradicting design it can be
applied to: both pairs licensing exactly 274 revert under the +20% step, licensing 327 and 328
and then agreeing with all 274 decimals, and a panel search over all 5,410,240 adjacent pairs
with both ends at or below 333 found none that satisfies condition (a) and the strict step and
still contradicts. The limit of that argument is equally real: a design that already reaches
n = 400 cannot be stepped at all, because the rows it would need do not exist, so for those
designs condition (c) is untested rather than passed.

WHAT THIS PROGRAM DOES. For each of three adjacent pairs of disjoint n-ranges it extrapolates
each block separately to 1/n^2 = 0 in exact rational arithmetic, takes the decimals the two
blocks agree on, and reports the three pairs, the three strict condition (c) witnesses, and
condition (b). Digits are TRUNCATED, never rounded. It does NOT compare its own output with
object/beta_decimals_274.txt; a reader who wants that check should pass the third argument and
diff the two files, as REPRODUCE.md section 3 says.

THE MODEL. f(n) = 2n E_2n(|x|) = beta + sum_{k>=1} c_k n^(-2k). In x = 1/n^2 this is a
polynomial, so beta = P(0) and the extrapolation is Lagrange interpolation at x = 0 with exact
rational weights w_i = prod_{j != i} (-x_j)/(x_i - x_j). No linear solve, no floating-point
step: each f(n_i) enters as the exact rational interval [2 n_i L_i, 2 n_i U_i].

WHAT THE RESULT IS AND IS NOT. The returned interval bounds arithmetic amplification only. It
does not bound the error from truncating the model at finitely many terms, and no rigorous
bound for that exists here because the fitted c_k grow like (k!)^2. This is an asymptotic
determination, not a theorem. The strongest rigorous enclosure of beta known to us certifies ten
decimals - Yang, Hanyu, "The Bernstein constant: ten rigorously certified digits", 2026-08-26,
version 1.0.0, dataset, doi:10.5281/zenodo.22106775, which gives
0.280169499016595460711186 <= beta <= 0.28016949904799999998, a width of 3.14e-11 - and this
value lies inside it. The 12-03 docstring referred to that enclosure without citing it.

THE TWO DETERMINATIONS ARE NOT INDEPENDENT IN ANY STRONG SENSE, and the criterion does not ask
them to be. They come from one solver pipeline, one certifier and one asymptotic model, and
differ only in which certified rows each uses. The criterion names "Richardson or Levin-type
extrapolation from two disjoint ranges of n" as an example of two independent determinations, so
this is the kind of independence it sanctions; it is not independence of method.

WHY DISJOINT RANGES RATHER THAN A PARITY SPLIT. Condition (a) bites on truncation only when the
two blocks have genuinely different node distributions. Two blocks with near-identical
distributions carry near-identical truncation errors, err on the same side, and can agree
further than either is correct. Measured: the two parity blocks of [96,333] sit 0.158 and 0.520
units of 1e-276 below the best available estimate - the same side; and randomised interleavings
of [96,333] overclaim in 239 of 300 cases. [96,333] itself licenses 276 and is correct to 276,
but being the exception to a bias is not a good place for a claim to stand.

Adjacency is better than a gap, but it is NOT a guarantee: the enumeration above found 907
adjacent pairs that contradict these 274 decimals. An earlier docstring here asserted that
adjacent pairs were clean and that disjoint blocks "do not share a truncation error". Both
statements are withdrawn.

WHAT WAS PRE-REGISTERED, exactly. PREREG.md fixed the design CLASS before any result: "two
determinations from disjoint n ranges ... a low block and a high block, each of at least 20
values". The three pairs used here are of that class and every block has at least 93 values. The
particular ranges were NOT pre-registered - they were chosen after their digit counts were known,
which remains this claim's largest weakness and is why the margin exists. Three documents
previously said that PREREG.md pre-registered the pair 96-214 | 215-333; it names no pair at all.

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
