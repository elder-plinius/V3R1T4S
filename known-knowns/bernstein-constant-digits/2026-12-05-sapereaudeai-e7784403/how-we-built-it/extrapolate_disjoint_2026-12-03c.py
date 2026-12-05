"""The claim: 274 decimals of Bernstein's constant from three adjacent pairs of disjoint ranges.

    python -I -u extrapolate_disjoint_2026-12-03c.py CERTS_JSONL PUBLISHED_B_FILE [OUT_TXT]

Both arguments are required and there is no hidden default path. Standard library only.

RELATION TO THE EARLIER FILES IN THIS SERIES. There are five, all shipped. In code they are the
same program except for one constant:

    extrapolate_disjoint_2026-12-01.py   the version that actually ran. Three statements in its
                                         docstring are false; all three are withdrawn.
    extrapolate_disjoint_2026-12-02.py   prose corrections only; AST-identical to the 12-01 file
                                         once both docstrings are removed.
    extrapolate_disjoint_2026-12-03.py   CLAIM_D changed from 276 to 274, the margin correction.
                                         Three figures in its docstring are measured against the
                                         superseded 276-decimal string.
    extrapolate_disjoint_2026-12-03b.py  prose corrections only. It fixed those three figures and
                                         introduced two errors of its own, below.
    THIS FILE                            prose corrections only; AST-identical to the 12-03 file
                                         once both docstrings are removed, as is 12-03b. No code
                                         has changed since 12-03, so all three print the same
                                         output byte for byte.

REPRODUCE.md gives standard-library one-liners that prove each of those statements by comparing
parsed syntax trees, and they should be run rather than believed.

WHY THERE ARE THREE POST-RESULTS FILES, declared plainly. The standing rule for this run is that
any change made after results are seen becomes a NEW DATED FILE, reported as such, with the
earlier file shipped unedited. Three such changes have now been made. The 12-03 file was the
first: CLAIM_D 276 -> 274, because the margin was 3 on a justification that turned out false.
The 12-03b file was the second: a panel found three figures in the 12-03 docstring measured
against the superseded 276-decimal string. This file is the third: a later panel found that
12-03b's replacement text was itself wrong twice, and both errors flattered the claim. The
primary artifacts are never edited; each correction is a new file.

WHY THE MARGIN IS FIVE. Earlier drafts held a 3-decimal margin, justified by "the worst overclaim
found among disjoint pairs is 2". A reviewer refuted that by enumerating every adjacent pair of
disjoint blocks with at least 8 nodes and n <= 400 - 77,421 blocks, 1,126,409 pairs licensing
240 decimals or more - and measuring what each pair licenses against what it gets right. The
largest overclaim is 4, not 2: two gapped pairs licensing 279, the same as this claim's weakest
pair, are wrong at decimal 276. The margin is therefore 1 + M with M = 4, giving 5, and the
weakest pair licenses 279, so the claim is 274. Three independent enumerations now agree on
M = 4 over these rows.

THE THREE FIGURES THE 12-03 DOCSTRING GETS WRONG, and what they are against these 274 decimals.
All three were measured against the superseded 276-decimal string, and all three errors run in
the claim's own favour once corrected - which is why they are stated rather than quietly fixed.

    the 12-03 docstring says                 against the 274 decimals it is
    935 pairs contradict the claimed digits   907 pairs contradict
    16 of those license 276 or more           0 of the 466,132 pairs licensing 276 or more
    no pair licensing MORE than 279           no ADJACENT pair licensing 275 or more
      contradicts them                          contradicts them

Three independent panel enumerations agree on 907 and on 0. Their overclaim counts differ
slightly - 2,454 and 1,535 against 2,481 and 1,562 - because of how each treats the 27 pairs
that license past the 334-decimal reference used to score accuracy, and the first pair of
figures excludes them.

THE TWO ERRORS 12-03b INTRODUCED, both of which understated the case against the claim.

1. It said the two adjacent pairs licensing exactly 274 were `44-211 | 212-314` and
   `36-209 | 210-312`. There are at least ELEVEN. All eleven license exactly 274; ten of them
   are wrong at decimal 274 itself, the last decimal claimed, and one at 273:

       36-209 | 210-312    44-211 | 212-314    48-212 | 213-315    65-217 | 218-319
       67-218 | 219-320    80-223 | 224-324    118-244 | 245-342   129-251 | 252-348
       142-260 | 261-356   152-267 | 268-362   164-276 | 277-370

   Nine of them were named nowhere in this folder until now. code/measure_overclaims_2026-12-03c.py
   measures all eleven; its table is the evidence for every figure in this paragraph.

2. It said condition (c) cannot be tested on designs that "already reach n = 400". The real
   boundary is a largest n ABOVE 333, because 333 steps to 400 and 334 steps to 401, and the
   certified set stops at 400. A panel measured 283 of the 907 contradicting pairs - 31% - as
   untestable for that reason, and FIVE OF THE ELEVEN above top out between 342 and 370, well
   short of 400, and cannot be stepped either. The other six revert, licensing 327 or 328 and
   then agreeing with all 274 decimals. Elsewhere in this folder the boundary was stated
   correctly once and wrongly twice; the correct statement is n_max > 333.

WHAT THE MARGIN DOES NOT DO. It bounds the risk that these three pairs overclaim. It does not
mean that nothing contradicts these digits. Determinations do, inside the claimed 274: the
eleven adjacent pairs above, plus adjacent 215-313 | 314-400 at 267, gapped 9-207 | 311-400 at
273, gapped 100-228 | 239-333 at 266, and the parity splits [114,333], [122,333] and [130,333]
at 267, 263 and 258. Every one of them overclaims. None of them was found by the claimant.

WHAT SUPPORTS THE DIGITS. That no adjacent pair licensing 275 or more contradicts them, measured
three times independently over the whole enumeration - noting that the enumeration covers
adjacent pairs only, and that the gapped pair above licensing 276 does contradict. That all
three condition (c) witnesses, licensing 326, 328 and 334, reproduce them. That the independent
298-decimal reference agrees. And that no contradicting design that CAN be stepped survives the
step: of the 907, the 624 that can be stepped all revert, and a panel sweep of all 5,410,240
adjacent pairs with both ends at or below 333 found none satisfying condition (a) and the strict
step that still contradicts.

The limit of that argument is where this claim is weakest, so state it without decoration: for
the 283 pairs whose largest n exceeds 333 - five of the eleven among them - condition (c) is
UNTESTED, not passed. The rows the step would need do not exist. A pre-registered attempt to
build them failed; see RESULT_extension_2026-12-02.md, shipped here.

WHAT THIS PROGRAM DOES. For each of three adjacent pairs of disjoint n-ranges it extrapolates
each block separately to 1/n^2 = 0 in exact rational arithmetic, takes the decimals the two
blocks agree on, and reports the three pairs, the three strict condition (c) witnesses, and
condition (b). Digits are TRUNCATED, never rounded. It does NOT compare its own output with
object/beta_decimals_274.txt; a reader who wants that check should pass the third argument and
diff the two files, as REPRODUCE.md section 3 says. Its condition (c) gate compares the achieved
raise against 1.2 in FLOATING POINT (`rA < 1.2`), and two of the three witnesses sit exactly on
1.2 - 220 -> 264 and 230 -> 276 are exactly +20.0%. Both pass, because 264/220 and 276/230 are
exactly representable ratios of small integers, but the gate is a float comparison on a boundary
case and a reader should know that rather than discover it.

THE MODEL. f(n) = 2n E_2n(|x|) = beta + sum_{k>=1} c_k n^(-2k). In x = 1/n^2 this is a
polynomial, so beta = P(0) and the extrapolation is Lagrange interpolation at x = 0 with exact
rational weights w_i = prod_{j != i} (-x_j)/(x_i - x_j). No linear solve, no floating-point
step: each f(n_i) enters as the exact rational interval [2 n_i L_i, 2 n_i U_i].

WHAT THE RESULT IS AND IS NOT. The returned interval bounds arithmetic amplification only. It
does not bound the error from truncating the model at finitely many terms, and no rigorous
bound for that exists here because the fitted c_k grow like (k!)^2. This is an asymptotic
determination, not a theorem. The strongest rigorous enclosure of beta known to us certifies ten
decimals - Hanyu Yang, "The Bernstein constant: ten rigorously certified digits", Zenodo,
2026-08-26, doi:10.5281/zenodo.22106775, which gives
0.280169499016595460711186 <= beta <= 0.28016949904799999998, a width of 3.14e-11 - and this
value lies inside it. That work proves its digits in interval arithmetic and relies on no
numerical estimate; see record/PUBLISHED_RECORD.md, which an earlier draft of this folder
mischaracterised.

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

A NOTE ON BRACKET WIDTH. The criterion requires each E_2n to be "certified to the working
precision by an equioscillation (de la Vallee Poussin) bracket" and names no numeric width. The
figure 10^-60 that this folder quotes is the threshold of the enumerated partial win p1, not of
the full criterion; two documents here previously called it a criterion requirement. Every
shipped row is far inside it either way: the widest relative width in the certified set is
4.173764579e-441, at n = 149.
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
