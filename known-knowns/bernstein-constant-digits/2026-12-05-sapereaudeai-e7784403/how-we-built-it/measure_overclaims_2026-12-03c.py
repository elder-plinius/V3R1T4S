"""What each named determination LICENSES, what it GETS RIGHT, and the margin that follows.

    python -I -u measure_overclaims_2026-12-03c.py CERTS_JSONL CLAIMED_DIGITS_TXT

Both arguments are required and there is no hidden default path. Standard library only.

WHY THIS FILE EXISTS, declared plainly as written after results were seen. A REPRODUCE
reviewer found that one measured sentence in DESIGN_PROVENANCE.md section 2 was false: it
said three adjacent pairs all license 307 and are correct to 303, when only the first does.
Re-measuring it by hand produced a second error, from a different cause - the accuracy was
scored against a reference only 298 decimals long, which cannot score a pair that licenses
307, so the overclaim came out inflated. Two measurement mistakes in one line of prose is
the argument for putting the measurement in a program instead. Per the standing rule that
any program written or changed after results are seen is a new dated file reported as such,
this file carries its date and nothing earlier was edited.

WHAT CHANGED FROM THE TWO EARLIER MEASUREMENT FILES, both shipped unedited beside this one.
Only the NAMED list has ever changed, and only by addition:

    measure_overclaims_2026-12-03.py    16 named designs. It named no design that contradicts
                                        the claim at the last decimal claimed.
    measure_overclaims_2026-12-03b.py   18. A panel had found two adjacent pairs licensing
                                        exactly 274 that contradict, and the documents then
                                        said there were two of them.
    THIS FILE                           27. A later panel found that there are at least
                                        ELEVEN such pairs. All eleven are measured here.

The eleven, each licensing exactly 274:

    pair                clash   pair                clash   pair                clash
    36-209 | 210-312     273    67-218 | 219-320     274    142-260 | 261-356    274
    44-211 | 212-314     274    80-223 | 224-324     274    152-267 | 268-362    274
    48-212 | 213-315     274    118-244 | 245-342    274    164-276 | 277-370    274
    65-217 | 218-319     274    129-251 | 252-348    274

Ten of the eleven are wrong at decimal 274 itself - the last decimal this claim makes - and
their 274th digits are 3, 4 and 5 against the claim's 6. Not one of them was found by the
claimant. **Five of them cannot be tested under condition (c) at all**, because their largest n
is between 342 and 370 and the step would need rows past 400: see the step section below, which
prints that verdict per pair rather than asserting it.

The check that no other code changed, which should be run rather than believed: delete from
this file the eleven NAMED tuples whose labels appear in the table above, remove both files'
docstrings, and this file and measure_overclaims_2026-12-03.py parse to the same syntax tree.
REPRODUCE.md section 3 gives the standard-library one-liner that does it.

A LINE OF THIS PROGRAM'S OWN OUTPUT IS WRONG, and it is kept rather than fixed. The closing
paragraph of the condition (c) section says the step cannot be tested "for the ones already
reaching n = 400". The real boundary is a largest n ABOVE 333: 333 steps to 400 and 334 steps
to 401, and the certified set stops at 400. The program's own PER-PAIR lines print the correct
requirement - 411, 418, 428, 435 and 444 for five of the eleven pairs above, none of which
reaches 400 - so the program contradicts its own output in its last paragraph. That sentence is
in code rather than in a docstring, and editing it would be a code change made after results
were seen; under this run's standing rule the file ships as it is and this is the correction.
Read the per-pair lines, not the summary.

WHAT IT MEASURES, and the definitions, because the words are used loosely elsewhere.

  LICENSES   how many leading decimals the pair's two blocks agree on. This is what
             condition (a) would make claimable from that pair, and it is a property of the
             pair alone - no reference is involved.
  CORRECT    how many leading decimals that agreed string gets right, against a reference
             determination the pair did not produce.
  OVERCLAIM  LICENSES - CORRECT. A pair that overclaims agrees with itself further than it
             is right, which is the failure mode the whole margin exists to cover.

THE CLIPPING TRAP, which is the reason two references are printed. A reference of length R
cannot certify more than R decimals of anything. Any pair licensing more than R therefore
scores at most R and its overclaim is inflated by the clipping - it is not a measurement of
the pair at all. Rows where that happens are marked `clipped`. The two references are:

  97-248 | 249-400   298 decimals. The "independent reference" the claim cites. Its blocks
                     have different n-ranges, so it shares no node distribution with the
                     designs being scored; but it is too short to score the high-licensing
                     pairs, and that is exactly how the inflated figures arose.
  80-276 | 277-400   334 decimals. The longest determination in the certified set, and the
                     only one that can score a pair licensing past 298.

A caveat about the longer reference, stated because it is not independent of the claim: it
is pair C's own condition (c) witness. The claim leans on it. What makes it usable here is
that the two references agree with each other on every decimal of the shorter one - the
program checks that and prints the result - so within 298 decimals the choice of reference
changes nothing, and beyond 298 the shorter reference measures nothing at all.

WHAT THIS PROGRAM DOES NOT DO. It measures the named pairs only. It is not the exhaustive
enumeration of 1,126,409 adjacent pairs that established M = 4 as a worst case over the
whole family, nor the count of 907 contradicting pairs, nor the 283 of those that cannot be
stepped; those were run by reviewers with implementations not shipped here, and a list of named
pairs cannot stand in for an exhaustive search. Nor are the wider panel sweeps recorded in
DESIGN_PROVENANCE.md section 2 reproduced here. What this program does is make every overclaim
figure quoted in that section reproducible, including the worst one and all eleven
counterexamples at licence 274, so the margin arithmetic rests on numbers a reader can recompute
rather than on a sentence.

TWO LIMITS OF THIS PROGRAM, stated because a reviewer asked for them. Its condition (c) test
compares its own stepped ranges against the claim's three documented witnesses by equality of
integers, so it would not notice a step rule that differed only below the rounding; and it
never compares its own licensed digits with object/beta_decimals_274.txt as a whole file - it
reads that file as the claimed string and reports clashes against it, which is a different
check from "this program reproduces the claim".

THE MODEL AND THE ARITHMETIC are those of extrapolate_disjoint_2026-12-03c.py, unchanged:
f(n) = 2n E_2n(|x|) = beta + sum_k c_k n^(-2k); in x = 1/n^2 that is a polynomial, so beta
is its value at 0, obtained by Lagrange interpolation with exact rational weights over the
exact rational bracket endpoints. No floating point anywhere. Digits are truncated.
"""

import json
import sys
from fractions import Fraction as F

CERTS = sys.argv[1]
CLAIMED = sys.argv[2]
CAP = 800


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

with open(CLAIMED, encoding="utf-8") as fh:
    text = fh.read().strip()
if not text.startswith("0."):
    raise SystemExit("expected the claimed string to start '0.', got %r" % text[:8])
claimed = text[2:]
if not claimed.isdigit():
    raise SystemExit("the claimed string is not all digits after '0.'")
print("claimed string: %d decimals" % len(claimed))
print()


def digits_of(frac, k):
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
        w = F(1)
        for j in range(len(ns)):
            if j != i:
                w *= (-xs[j]) / (xs[i] - xs[j])
        a, b = w * (2 * n * rows[n][0]), w * (2 * n * rows[n][1])
        lo += min(a, b)
        hi += max(a, b)
    return lo, hi


_cache = {}


def block(lo, hi):
    """(pinned count, pinned digits) for the determination on the range [lo, hi]."""
    key = (lo, hi)
    if key not in _cache:
        a, b = enclose(list(range(lo, hi + 1)))
        da, db = digits_of(a, CAP), digits_of(b, CAP)
        p = next((i for i in range(CAP) if da[i] != db[i]), CAP)
        _cache[key] = (p, da[:p])
    return _cache[key]


def common(a, b):
    lim = min(len(a), len(b))
    return next((i for i in range(lim) if a[i] != b[i]), lim)


def pair_digits(A, B):
    """(licensed count, licensed digits) for the pair of blocks A and B."""
    _, da = block(*A)
    _, db = block(*B)
    lic = common(da, db)
    return lic, da[:lic]


# ---- the two references -------------------------------------------------------------------

REF_SHORT = ((97, 248), (249, 400))
REF_LONG = ((80, 276), (277, 400))

ns_short, ds_short = pair_digits(*REF_SHORT)
ns_long, ds_long = pair_digits(*REF_LONG)
print("reference  97-248 | 249-400 : %d decimals" % ns_short)
print("reference  80-276 | 277-400 : %d decimals" % ns_long)
ag = common(ds_short, ds_long)
print("the two references agree with each other on %d decimals, which is %s the shorter one"
      % (ag, "all of" if ag == min(ns_short, ns_long) else "NOT all of"))
if ag != min(ns_short, ns_long):
    print("  *** they disagree inside the shorter one: everything below is unsafe ***")
print("both references agree with the claimed string on all %d claimed decimals: %s / %s"
      % (len(claimed),
         "yes" if ds_short[:len(claimed)] == claimed else "NO",
         "yes" if ds_long[:len(claimed)] == claimed else "NO"))
print()

# ---- single blocks, for the enclosure-versus-accuracy point -------------------------------
# A block on its own is not a determination - condition (a) needs two - but how many decimals a
# block PINS (its own enclosure) and how many it GETS RIGHT are different quantities, and
# DESIGN_PROVENANCE.md section 4 item 1 rests on their going in opposite directions.

print("Single blocks: what the enclosure PINS, versus what the block GETS RIGHT")
print("(measured against the 334-decimal reference; a figure equal to 334 is clipped by it)")
for lo, hi in [(96, 214), (215, 333), (10, 214), (80, 230), (231, 333), (277, 400)]:
    p, d = block(lo, hi)
    c = common(d, ds_long)
    print("  %-10s pins %3d  correct to %s"
          % ("%d-%d" % (lo, hi), p, ("%d (clipped)" % c) if c >= ns_long else str(c)))
print()

# ---- the named determinations -------------------------------------------------------------
# Every pair named in DESIGN_PROVENANCE.md section 2 or in the claim's own docstring, plus
# the three condition (a) witnesses themselves.

NAMED = [
    # (label, block A, block B, kind)
    ("10-214 | 215-333", (10, 214), (215, 333), "(a) witness"),
    ("40-220 | 221-333", (40, 220), (221, 333), "(a) witness"),
    ("80-230 | 231-333", (80, 230), (231, 333), "(a) witness"),
    ("96-232 | 233-333", (96, 232), (233, 333), "adjacent, no row below 96"),
    ("38-233 | 234-348", (38, 233), (234, 348), "adjacent, high count"),
    ("50-232 | 233-345", (50, 232), (233, 345), "adjacent, high count"),
    ("114-257 | 258-365", (114, 257), (258, 365), "adjacent, high count"),
    ("75-222 | 223-324", (75, 222), (223, 324), "adjacent"),
    ("93-231 | 232-332", (93, 231), (232, 332), "adjacent"),
    ("215-313 | 314-400", (215, 313), (314, 400), "adjacent"),
    ("44-211 | 212-314", (44, 211), (212, 314), "adjacent, wrong at 274"),
    ("36-209 | 210-312", (36, 209), (210, 312), "adjacent, wrong at 273"),
    ("48-212 | 213-315", (48, 212), (213, 315), "adjacent, wrong at 274"),
    ("65-217 | 218-319", (65, 217), (218, 319), "adjacent, wrong at 274"),
    ("67-218 | 219-320", (67, 218), (219, 320), "adjacent, wrong at 274"),
    ("80-223 | 224-324", (80, 223), (224, 324), "adjacent, wrong at 274"),
    ("118-244 | 245-342", (118, 244), (245, 342), "adjacent, wrong at 274"),
    ("129-251 | 252-348", (129, 251), (252, 348), "adjacent, wrong at 274"),
    ("142-260 | 261-356", (142, 260), (261, 356), "adjacent, wrong at 274"),
    ("152-267 | 268-362", (152, 267), (268, 362), "adjacent, wrong at 274"),
    ("164-276 | 277-370", (164, 276), (277, 370), "adjacent, wrong at 274"),
    ("118-245 | 293-385", (118, 245), (293, 385), "gapped"),
    ("87-228 | 305-396", (87, 228), (305, 396), "gapped"),
    ("10-211 | 232-333", (10, 211), (232, 333), "gapped"),
    ("100-228 | 239-333", (100, 228), (239, 333), "gapped"),
    ("9-207 | 311-400", (9, 207), (311, 400), "gapped"),
    ("151-267 | 310-400", (151, 267), (310, 400), "gapped"),
]

print("LIC  = decimals the pair's two blocks agree on (what (a) would license)")
print("C298 = correct against the 298-decimal reference; C334 = against the 334-decimal one")
print("OC   = LIC - C334, the overclaim; 'clip' marks a figure the reference is too short for")
print("CLASH = first decimal where the pair contradicts the claimed string, if any")
print()
print("%-20s %-27s %4s %5s %5s %4s %6s" %
      ("pair", "kind", "LIC", "C298", "C334", "OC", "CLASH"))
print("-" * 82)

worst = 0
worst_label = None
rowsout = []
for label, A, B, kind in NAMED:
    lic, dg = pair_digits(A, B)
    c298 = common(dg, ds_short)
    c334 = common(dg, ds_long)
    oc = lic - c334
    clip298 = lic > ns_short
    clip334 = lic > ns_long
    clash = next((i + 1 for i in range(min(lic, len(claimed))) if dg[i] != claimed[i]), None)
    print("%-20s %-27s %4d %5s %5s %4s %6s" %
          (label, kind, lic,
           ("%d*" % c298) if clip298 else str(c298),
           ("%d*" % c334) if clip334 else str(c334),
           "clip" if clip334 else str(oc),
           "-" if clash is None else str(clash)))
    rowsout.append((label, kind, lic, oc, clip334, clash))
    if not clip334 and oc > worst:
        worst, worst_label = oc, label
print("-" * 82)
print("* = clipped by the reference's own length; that figure is not a measurement of the pair")
print()

# ---- the margin ---------------------------------------------------------------------------

print("WORST OVERCLAIM among the pairs measured here: %d, at %s" % (worst, worst_label))
print()
print("The three condition (a) witnesses, which is what the claim rests on:")
awit = [r for r in rowsout if r[1] == "(a) witness"]
for label, _, lic, oc, clip, clash in awit:
    print("  %-20s licenses %3d  overclaim %s  contradicts the claim: %s"
          % (label, lic, "clip" if clip else str(oc), "no" if clash is None else "at %d" % clash))
weakest = min(r[2] for r in awit)
print("  weakest of the three licenses %d" % weakest)
if any(r[5] is not None for r in awit):
    print("  *** an (a) witness contradicts the claimed string ***")
if any((not r[4]) and r[3] != 0 for r in awit):
    print("  *** an (a) witness overclaims ***")
print()
print("The margin rule, fixed in writing in PREREG_extension_2026-12-01.md - which is shipped")
print("in this folder, and which quoted M = 4 as already known over these rows, so read the")
print("DESIGN_PROVENANCE.md subsection on it before treating the rule as out-of-sample:")
print("    MARGIN = 1 + M,   D = (weakest (a) licence) - MARGIN")
M = 4
print("  M = %d is the worst overclaim from the exhaustive 1,126,409-pair enumeration," % M)
print("      not from this program; the worst this program sees among the named pairs is %d."
      % worst)
print("  MARGIN = 1 + %d = %d" % (M, 1 + M))
print("  D = %d - %d = %d" % (weakest, 1 + M, weakest - (1 + M)))
print()
ok = (weakest - (1 + M)) == len(claimed)
print("the claimed string is %d decimals long, so the rule %s it"
      % (len(claimed), "reproduces" if ok else "DOES NOT reproduce"))
print()
print("Highest-licensing pair that contradicts the claimed string, among those measured:")
bad = [r for r in rowsout if r[5] is not None]
if bad:
    top = max(bad, key=lambda r: r[2])
    print("  %s, licensing %d, wrong at decimal %d" % (top[0], top[2], top[5]))
    print("  the weakest (a) witness licenses %d, which is %s" %
          (weakest, "MORE" if weakest > top[2] else "NOT more"))
else:
    print("  none among these")
print()

# ---- does condition (c) survive on the pairs that contradict? ------------------------------
# The step rule is the claim's own, stated so it can be checked rather than trusted: raise each
# block's OWN largest n by 20%, rounding up, and leave the lowest n of the design alone. For an
# adjacent pair the new high block starts one past the new split. For a gapped pair the gap's
# lower edge is scaled too, so the two blocks stay disjoint.


def step20(A, B):
    adjacent = B[0] == A[1] + 1
    a2 = (A[0], -(-A[1] * 6 // 5))
    if adjacent:
        b2 = (a2[1] + 1, -(-B[1] * 6 // 5))
    else:
        b2 = (-(-B[0] * 6 // 5), -(-B[1] * 6 // 5))
    return a2, b2


top_n = max(rows)
# Self-check: the rule must reproduce the claim's own three condition (c) witnesses.
CHECK = [
    (((10, 214), (215, 333)), ((10, 257), (258, 400))),
    (((40, 220), (221, 333)), ((40, 264), (265, 400))),
    (((80, 230), (231, 333)), ((80, 276), (277, 400))),
]
print("Self-check of the +20% rule against the claim's own three condition (c) witnesses:")
for (A, B), want in CHECK:
    got = step20(A, B)
    print("  %d-%d | %d-%d  ->  %d-%d | %d-%d   %s"
          % (A[0], A[1], B[0], B[1], got[0][0], got[0][1], got[1][0], got[1][1],
             "as documented" if got == want else "*** MISMATCH, rule is not the claim's ***"))
print()

print("Condition (c) applied to every named pair above that contradicts the claimed string:")
print("(the question is whether any design can satisfy (a) and (c) and still contradict)")
print()
any_survives = False
for label, A, B, kind in NAMED:
    lic, dg = pair_digits(A, B)
    clash = next((i + 1 for i in range(min(lic, len(claimed))) if dg[i] != claimed[i]), None)
    if clash is None:
        continue
    a2, b2 = step20(A, B)
    if max(a2[1], b2[1]) > top_n:
        print("  %-20s wrong at %3d  ->  +20%% needs rows to n = %d, which do not exist here:"
              " condition (c) CANNOT BE TESTED on it"
              % (label, clash, max(a2[1], b2[1])))
        continue
    lic2, dg2 = pair_digits(a2, b2)
    clash2 = next((i + 1 for i in range(min(lic2, len(claimed))) if dg2[i] != claimed[i]), None)
    if clash2 is None:
        verdict = ("licenses %d and now agrees with every claimed decimal" % lic2
                   if lic2 >= len(claimed)
                   else "licenses only %d, no longer reaching the clash" % lic2)
    else:
        verdict = "STILL CONTRADICTS, at decimal %d" % clash2
        any_survives = True
    print("  %-20s wrong at %3d  ->  %d-%d | %d-%d: %s"
          % (label, clash, a2[0], a2[1], b2[0], b2[1], verdict))
print()
if any_survives:
    print("  *** at least one contradicting design survives the +20% step ***")
else:
    print("  No contradicting design among these survives the +20% step. Note what this does")
    print("  and does not show: it is the named pairs only, and for the ones already reaching")
    print("  n = 400 condition (c) cannot be tested at all, because the rows it would need do")
    print("  not exist. A reviewer searching 16,950 adjacent pairs with both ends <= 333 found")
    print("  sixteen that contradict and reported that none survived the step; that search is")
    print("  not reproduced here and is not this program's result.")
print()
print("None of this is a proof. It is a measurement over named designs, and the claim's own")
print("documentation lists what is and is not reproducible from the code shipped with it.")
