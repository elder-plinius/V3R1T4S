"""Find every rival design in a declared grid that contradicts the 334-decimal claim.

    python -I -B -u find_rivals_334_2026-12-06.py EXTRACT CLAIM_TXT [--budget=SECONDS]

WHY. The 274-decimal package devotes two sections of its own checker to designs that compete with
its claim: adjacent pairs of disjoint ranges that license exactly D decimals and yet disagree
with the claimed digits. Eleven such designs exist for 274, and the claim's `confirmed_scope`
hangs on one of them. A 334-decimal claim has to answer the same question about itself, and
answer it before it is written up rather than after a reviewer asks.

A design here is a pair of ranges of degrees with no shared n. Two families are enumerated,
because the 274 work found rivals in both:

  * ADJACENT - the upper block starts one past the lower block's end.
  * GAPPED   - the two blocks are disjoint but a stretch of degrees between them is unused. The
               274 package's worst rival, `177-286 | 316-405`, is of this kind, so leaving the
               family out would be choosing not to look where the trouble was last time.

A rival CONTRADICTS the claim if, inside the decimals it licenses, it disagrees with a claimed
decimal. A rival that merely stops early is not a rival; a rival that licenses past the claim and
agrees throughout is corroboration, and is counted as such.

The grid is declared in this file and printed at run time. It is not exhaustive, and the count of
what was examined is reported with the result, so "none found" cannot be read as "none exists".
Searching harder can only find more rivals, which can only weaken the claim - so this search is
safe to strengthen and unsafe to weaken, and it was written to be run before the claim text.
"""
import io
import json
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

argv, BUDGET = [], 3300.0
for a in sys.argv[1:]:
    if a.startswith("--budget="):
        BUDGET = float(a.split("=", 1)[1])
    else:
        argv.append(a)
EXTRACT, CLAIMTXT = argv[0], argv[1]

DIGITS = 900

# ---- the declared grid
CAPS = (333, 360, 380, 400, 405, 430, 450, 470, 486)
LOWS = tuple(range(10, 221, 10))
# split points are taken as fractions of the cap so every cap gets a comparable sweep
SPLIT_FRACS = tuple(i / 100.0 for i in range(40, 96, 5))
# gapped designs: the upper block starts this many degrees past the split
GAPS = (0, 10, 20, 30, 50, 80)

claim = io.open(CLAIMTXT, encoding="utf-8").read().strip()
if claim.startswith("0."):
    claim = claim[2:]
D = len(claim)
print("claim under test: %d decimals" % D)


def val(pair):
    m, e = int(pair[0]), int(pair[1])
    return F(m) * (F(1, 1 << -e) if e < 0 else F(1 << e))


rows, flags = {}, {}
with io.open(EXTRACT, encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)
        n = int(r["n"])
        rows[n] = (val(r["L_man_exp"]), val(r["U_man_exp"]))
        flags[n] = (r.get("verdict"), bool(r.get("clears_1e-60")))
nmax = max(rows)
print("extract: %d rows, n = %d..%d" % (len(rows), min(rows), nmax))
bad = [n for n in rows if flags[n] != ("PASS", True)]
if bad:
    raise SystemExit("rows lacking PASS/clears_1e-60: %r" % bad[:10])


def digits_of(frac, k):
    num, den = frac.numerator, frac.denominator
    if num >= den:
        raise SystemExit("value is not below 1")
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


print()
print("THE GRID, declared in this file")
print("  caps              : %r" % (CAPS,))
print("  low bounds        : %r" % (LOWS,))
print("  split fractions   : %r" % (SPLIT_FRACS,))
print("  gaps (0 = adjacent): %r" % (GAPS,))

designs = []
for cap in CAPS:
    for lo in LOWS:
        for fr in SPLIT_FRACS:
            split = int(round(cap * fr))
            for g in GAPS:
                up_lo = split + 1 + g
                if lo + 1 >= split or up_lo + 1 > cap:
                    continue
                designs.append((lo, split, up_lo, cap, g))
designs = sorted(set(designs))
print("  designs in the grid: %d" % len(designs))
print()

t0 = time.time()
examined = 0
contradicting = []
corroborating = 0
licensing_short = 0
budget_hit = False

for lo, split, up_lo, cap, g in designs:
    if time.time() - t0 > BUDGET:
        budget_hit = True
        break
    _, da = block(lo, split)
    _, db = block(up_lo, cap)
    lim = min(len(da), len(db))
    lic = next((i for i in range(lim) if da[i] != db[i]), lim)
    s = da[:lic]
    examined += 1
    inside = min(lic, D)
    i = next((j for j in range(inside) if s[j] != claim[j]), None)
    if i is not None:
        contradicting.append((lo, split, up_lo, cap, g, lic, i + 1))
        print("  CONTRADICTS  %3d-%-3d | %3d-%-3d (gap %2d)  licenses %3d, disagrees at decimal %d"
              % (lo, split, up_lo, cap, g, lic, i + 1))
    elif lic >= D:
        corroborating += 1
    else:
        licensing_short += 1

el = time.time() - t0
print()
print("RESULT")
print("  designs in the grid        : %d" % len(designs))
print("  examined                   : %d%s" % (examined, " (BUDGET HIT, grid not finished)"
                                                if budget_hit else ""))
print("  CONTRADICTING the claim    : %d" % len(contradicting))
print("  licensing >= %d and agreeing throughout (corroborating) : %d" % (D, corroborating))
print("  licensing fewer than %d (no opinion on the claim)       : %d" % (D, licensing_short))
print("  distinct blocks computed   : %d in %.0f s" % (len(_cache), el))
print()
if contradicting:
    print("  worst by earliest disagreement:")
    for lo, split, up_lo, cap, g, lic, at in sorted(contradicting, key=lambda t: t[6])[:10]:
        print("    %3d-%-3d | %3d-%-3d (gap %2d) licenses %3d, wrong at %d"
              % (lo, split, up_lo, cap, g, lic, at))
    print()
    print("EVERY ONE OF THESE MUST BE ANSWERED IN THE CLAIM TEXT.")
else:
    print("  No design in this grid contradicts the claim.")
    print("  That is a statement about %d designs, not about all designs." % examined)
sys.exit(0)
