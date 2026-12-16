"""Measure the largest overclaim M over adjacent pairs of disjoint ranges, at dps = 600.

    python -I -B -u measure_overclaims_2026-12-06b.py CERTS B_FILE [--budget=SECONDS]

WHAT THIS IS, AND WHEN IT WAS WRITTEN. PREREG_precision_2026-12-05.md section 5 says M is "to be
measured, not chosen": enumerate adjacent pairs of disjoint ranges over the certified set at cap
486, score each pair's licensed count against the determinations that reach furthest, and take
the largest excess. It also says, in advance, that any enumerator written for it "is a program
written after results are seen and will be a new dated file, reported as such". This is that
file. It was written 2026-12-06, after the dps = 600 derivation printed D = 334.

WHY THERE IS A `b` VERSION. The first run of `measure_overclaims_2026-12-06.py` enumerated 99
pairs on a coarse grid and measured its own cost on the way: 120 distinct blocks in 54 seconds,
about 0.45 s per block. The estimate that grid had been sized against - tens of seconds per
block, making a dense enumeration unaffordable - was wrong by roughly fifty-fold. This file is
the same program with the grid it should have had from the start: low bounds every 5 from 10 to
200, split points every 5 from 200 to 460, which is 2067 adjacent pairs instead of 99.

Nothing else is changed, and the DIRECTION of the change is what makes it legitimate to make
after seeing a result. A denser search can only find a LARGER overclaim; a larger overclaim can
only widen the margin and shrink the claim. Strengthening this search therefore cannot flatter
the outcome. A change that could only have helped the claim would not have been made here.

WHAT IT STILL CANNOT DO. Even 2067 pairs is not every pair; and more importantly the reference
cannot see past its own licence. The furthest-reaching determination licenses 423 decimals, so an
overclaim is detectable only where it falls inside that: a pair licensing 422 can be convicted
only of being wrong before decimal 423. The 1,126,409-pair enumeration on record for this target
was a reviewer's work at a lower cap and is not ours.

So this program enumerates a DECLARED GRID and says exactly what it covered. The consequence is
not a detail:

    a bounded enumeration can only ever establish a LOWER BOUND on M.

Finding nothing worse than 4 does not license "M = 4". It licenses "no overclaim above 4 among
the N pairs examined", and the margin must therefore stay at the pre-registered fallback of 5
unless this program finds something WORSE, in which case the margin must grow. That asymmetry is
the whole point: this measurement can only hurt the claim, never help it.

THE REFERENCE. "Correct" needs something to be correct against, and no external value of beta
reaches past 50 decimals, so the reference is the determination that reaches furthest: the
condition (c) witness with the largest licensed count. Every other determination is checked
against it as far as its own licence first; if any disagrees, the reference is not trustworthy
and this program refuses to report an M at all. Digits beyond the reference's licence are not
used, and a pair licensing more than the reference is reported as UNMEASURABLE rather than as an
overclaim of zero.

Digits are TRUNCATED, never rounded.
"""
import io
import json
import re
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

argv, BUDGET = [], 2700.0
for a in sys.argv[1:]:
    if a.startswith("--budget="):
        BUDGET = float(a.split("=", 1)[1])
    else:
        argv.append(a)
CERTS, BFILE = argv[0], argv[1]

CAP_N = 486          # the cap the pre-registration names for this enumeration
DIGITS = 800         # decimals extracted from a bracket before comparing

# The declared grid. Stated here, printed at run time, and reported with the result.
LOWS = tuple(range(10, 201, 5))
SPLITS = tuple(range(200, 461, 5))

# The six pre-registered determinations, from PREREG_precision_2026-12-05.md section 3.
SIX = (
    ("A", 10, 260, 405), ("B", 40, 268, 405), ("C", 80, 280, 405),
    ("A'", 10, 312, 486), ("B'", 40, 322, 486), ("C'", 80, 336, 486),
)


def val(pair):
    m, e = int(pair[0]), int(pair[1])
    return F(m) * (F(1, 1 << -e) if e < 0 else F(1 << e))


rows = {}
flags = {}
with io.open(CERTS, encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)
        n = int(r["n"])
        rows[n] = (val(r["L_man_exp"]), val(r["U_man_exp"]))
        flags[n] = (r.get("verdict"), bool(r.get("clears_1e-60")))

nmax = max(rows)
print("certificates: %d rows, n = %d..%d" % (len(rows), min(rows), nmax))
if nmax < CAP_N:
    raise SystemExit("need rows to %d, have %d" % (CAP_N, nmax))
bad = [n for n in range(min(rows), CAP_N + 1) if flags.get(n, (None, False)) != ("PASS", True)]
if bad:
    raise SystemExit("rows lacking PASS/clears_1e-60: %r" % bad[:10])
print("every row to %d carries PASS and clears_1e-60." % CAP_N)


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


_cache = {}


def block(lo_n, hi_n):
    """Pinned-decimal count and pinned prefix for the extrapolation over [lo_n, hi_n]."""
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


def licence(lo1, hi1, lo2, hi2):
    """Decimals the two blocks of an adjacent pair agree on, and that agreed prefix."""
    _, da = block(lo1, hi1)
    _, db = block(lo2, hi2)
    lim = min(len(da), len(db))
    k = next((i for i in range(lim) if da[i] != db[i]), lim)
    return k, da[:k]


# ---- the reference: the determination that reaches furthest, cross-checked by the other five
print()
print("THE REFERENCE")
det = []
for name, lo, split, cap in SIX:
    k, s = licence(lo, split, split + 1, cap)
    det.append((name, lo, split, cap, k, s))
    print("  %-3s %3d-%-3d | %3d-%-3d  licenses %3d" % (name, lo, split, split + 1, cap, k))

ref_name, _, _, _, ref_k, ref_s = max(det, key=lambda t: t[4])
print("  furthest-reaching: %s at %d decimals" % (ref_name, ref_k))

conflict = None
for name, _, _, _, k, s in det:
    lim = min(k, ref_k)
    i = next((j for j in range(lim) if s[j] != ref_s[j]), None)
    if i is not None:
        conflict = (name, i + 1)
        break
if conflict:
    print("  REFUSING to report M: %s disagrees with %s at decimal %d"
          % (conflict[0], ref_name, conflict[1]))
    sys.exit(1)
print("  all six agree with it as far as each one's own licence.")

# ---- pairwise agreement among the six, which the derivation did not print
print()
print("PAIRWISE AGREEMENT AMONG THE SIX DETERMINATIONS (decimals, '=' means no disagreement")
print("inside the shorter licence)")
hdr = "     " + "".join("%6s" % n for n, _, _, _, _, _ in det)
print(hdr)
for na, _, _, _, ka, sa in det:
    cells = []
    for nb, _, _, _, kb, sb in det:
        lim = min(ka, kb)
        i = next((j for j in range(lim) if sa[j] != sb[j]), None)
        cells.append("%6s" % ("=%d" % lim if i is None else str(i + 1)))
    print("  %-3s%s" % (na, "".join(cells)))

# ---- the enumeration
print()
print("THE ENUMERATION, declared in advance in this file")
print("  cap            : %d (fixed)" % CAP_N)
print("  low bounds     : %r" % (LOWS,))
print("  split points   : %r" % (SPLITS,))
print("  adjacent pairs : %d" % (len(LOWS) * len(SPLITS)))
print("  wall budget    : %.0f s" % BUDGET)
print()

t0 = time.time()
examined = 0
skipped = 0
worst = -1
worst_at = None
unmeasurable = []
contradicting = []

for split in SPLITS:
    for lo in LOWS:
        if lo >= split:
            skipped += 1
            continue
        if time.time() - t0 > BUDGET:
            skipped += 1
            continue
        k, s = licence(lo, split, split + 1, CAP_N)
        examined += 1
        lim = min(k, ref_k)
        i = next((j for j in range(lim) if s[j] != ref_s[j]), None)
        if i is None:
            if k > ref_k:
                unmeasurable.append((lo, split, k))
                tag = "UNMEASURABLE licenses %d > reference %d" % (k, ref_k)
            else:
                tag = "no overclaim found"
            over = None
        else:
            correct = i
            over = k - correct
            contradicting.append((lo, split, k, correct, over))
            tag = "correct %d, OVERCLAIM %d" % (correct, over)
            if over > worst:
                worst, worst_at = over, (lo, split, k, correct)
        print("  %3d-%-3d | %3d-%-3d  licenses %3d  %s  [%.0fs]"
              % (lo, split, split + 1, CAP_N, k, tag, time.time() - t0))

print()
print("RESULT")
print("  pairs in the declared grid : %d" % (len(LOWS) * len(SPLITS)))
print("  examined                   : %d" % examined)
print("  skipped (lo >= split, or out of budget) : %d" % skipped)
print("  pairs that contradict the reference     : %d" % len(contradicting))
print("  pairs licensing past the reference      : %d" % len(unmeasurable))
for lo, split, k, correct, over in sorted(contradicting, key=lambda t: -t[4]):
    print("    %3d-%-3d | %3d-%-3d  licenses %3d, correct %3d, overclaim %2d"
          % (lo, split, split + 1, CAP_N, k, correct, over))
print()
if worst < 0:
    print("  largest overclaim found: NONE in the examined set")
    print()
    print("M IS NOT ESTABLISHED BY THIS RUN. A bounded enumeration that finds no overclaim")
    print("gives no upper bound on M, so the pre-registered fallback applies: MARGIN = 5.")
else:
    print("  largest overclaim found: %d, at %d-%d | %d-%d (licenses %d, correct %d)"
          % (worst, worst_at[0], worst_at[1], worst_at[1] + 1, CAP_N, worst_at[2], worst_at[3]))
    print()
    print("This is a LOWER BOUND on M over the declared grid only, not a measurement of M over")
    print("all adjacent pairs. Per the pre-registration the margin is 1 + M, and per the")
    print("asymmetry stated at the top of this file the margin used must be")
    print("    MARGIN = max(5, 1 + %d) = %d" % (worst, max(5, 1 + worst)))
print()
print("elapsed %.0f s, distinct blocks computed %d" % (time.time() - t0, len(_cache)))
