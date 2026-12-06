"""The design survey (version d): what each design LICENSES and what it actually GETS RIGHT.

Version d differs from version c in its closing paragraph ONLY. No computation, node set,
or printed number changes. Version c ended by generalising from the table - saying
overclaiming is about node count "not of interleaving as such" - which its own mod-4 row
and a separate interleaving null both refute. That sentence is withdrawn here rather than
shipped alongside a package that contradicts it.

    python -I -u design_survey_2026-12-01d.py CERTS CLAIMED_DIGITS_FILE

Both arguments are required: the certificates (the bounds extract is enough) and the file
holding the claimed decimal string.

This supersedes design_dependence_2026-12-01.py and design_consensus_2026-12-01.py, which
both had the same two faults. It is a new dated file rather than an edit of either, because
their results were already seen.

FAULT 1, an outright bug. Both older scripts forced the two blocks to equal length with
`A[:k], B[:k]`, which silently discards nodes from the END of the longer block - its highest
and most informative n. For the "shells" design that quietly dropped n = 332 and 333 and cost
four decimals, so the figure 270 in the earlier table belongs to a design two nodes smaller
than the one the label describes. Equal length was never required: two independent
determinations need not share a model order. No trimming is done here, and both block sizes
are printed.

FAULT 2, worse, because it was a false reassurance rather than a wrong number. The earlier
scripts compared each design only against the CLAIMED digits, and concluded that "designs
differ in how many decimals they license, not which". That is false. A design can agree with
itself further than it is correct, because two blocks with similar node distributions carry
similar model-truncation errors and so err in the same direction. Comparing a design only
against the claim cannot detect this; it needs an external reference.

So this script measures, for every design, both:

  LICENSES - how many leading decimals the two blocks agree on. This is what condition (a)
             would license from that pair, and it is what the earlier scripts reported.
  CORRECT  - how many leading decimals each block alone actually gets right, against a
             reference the design did not produce.

Where LICENSES exceeds CORRECT, the design OVERCLAIMS, and by how much. That column is the
one that matters, and it did not exist before.

THE REFERENCE is the pair of disjoint ranges 97-248 | 249-400: two blocks with different
n-ranges, hence no shared node distribution, at the highest cap the certified set allows. It
is a determination and not a theorem - nothing here is - but it is as geometry-independent as
this data can make it, and it is checked against an unrelated design before being used.
"""
import json
import sys
from fractions import Fraction as F

CERTS = sys.argv[1]
CAP = 700

rows = {}
with open(CERTS, encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)

        def v(pair):
            m, e = int(pair[0]), int(pair[1])
            return F(m) * (F(1, 1 << -e) if e < 0 else F(1 << e))

        rows[int(r["n"])] = (v(r["L_man_exp"]), v(r["U_man_exp"]))


def digits_of(frac, k):
    num, den = frac.numerator, frac.denominator
    num = num % den if num >= den else num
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


CACHE = {}


def determined(ns):
    """(pinned count, pinned digits) for one block, memoised."""
    key = (ns[0], ns[-1], len(ns), ns[1] - ns[0] if len(ns) > 1 else 0, tuple(ns[:3]))
    if key not in CACHE:
        lo, hi = enclose(ns)
        dl, dh = digits_of(lo, CAP), digits_of(hi, CAP)
        p = next((i for i in range(CAP) if dl[i] != dh[i]), CAP)
        CACHE[key] = (p, dl[:p])
    return CACHE[key]


def common(a, b):
    lim = min(len(a), len(b))
    return next((i for i in range(lim) if a[i] != b[i]), lim)


def rng(a, b):
    return list(range(a, b + 1))


def parity(lo, hi):
    return [n for n in rng(lo, hi) if n % 2], [n for n in rng(lo, hi) if n % 2 == 0]


def comb(lo, hi, w):
    A, B = [], []
    for n in rng(lo, hi):
        (A if ((n - lo) // w) % 2 == 0 else B).append(n)
    return A, B


claimed = open(sys.argv[2], encoding="utf-8").read().strip().split(".")[1]
D = len(claimed)

# ------------------------------------------------------------- the reference
pA, refA = determined(rng(97, 248))
pB, refB = determined(rng(249, 400))
REF_N = common(refA, refB)
REF = refA[:REF_N]
po, pe = parity(97, 400)
_, d1 = determined(po)
_, d2 = determined(pe)
alt = common(d1, d2)
cross = common(REF, d1[:alt])
print("REFERENCE  disjoint ranges 97-248 | 249-400   pins %d/%d  reaches %d decimals"
      % (pA, pB, REF_N))
print("  cross-checked against the parity split of [97,400] (reaches %d): they agree on %d, "
      "%s" % (alt, cross, "which is the shorter of the two, so the reference stands"
              if cross >= min(REF_N, alt) else "DIVERGING - the reference is unsafe"))
print("  the reference agrees with the claimed %d decimals on %d of them"
      % (D, common(REF, claimed)))
print()

HDR = ("%-38s %9s %6s %8s %8s %9s  %s"
       % ("design", "nodes", "pins", "LICENSES", "CORRECT", "overclaim", "vs the claim"))
print(HDR)
print("-" * len(HDR))


def report(label, A, B):
    assert not (set(A) & set(B)), "blocks overlap: " + label
    pa, da = determined(sorted(A))
    pb, db = determined(sorted(B))
    lic = common(da, db)
    acc = min(common(da, REF), common(db, REF))
    lim = min(lic, D)
    bad = next((i + 1 for i in range(lim) if da[i] != claimed[i]), None)
    if bad:
        verdict = "CONTRADICTS at %d" % bad
    elif lic >= D:
        verdict = "reaches it, +%d" % (lic - D)
    else:
        verdict = "short by %d, consistent" % (D - lic)
    # Accuracy can only be measured as far as the reference itself reaches. Where a design
    # licenses MORE than the reference determines, the overclaim column is not computable and
    # has to say so. Version b of this script printed lic - 298 in those rows, which read as
    # a large overclaim and was only the reference running out; the rows affected are the
    # condition (c) witnesses, which license up to 339 against a 298-decimal reference.
    if lic > REF_N:
        acc_s, over_s = ">=%d" % acc, "n/a"
    else:
        over = lic - acc
        acc_s, over_s = "%d" % acc, (("+%d" % over) if over > 0 else "0")
    print("%-38s %4d+%-4d %6d %8d %8s %9s  %s"
          % (label, len(A), len(B), min(pa, pb), lic, acc_s, over_s, verdict))
    return lic, acc, over_s


print("== same-span designs: both blocks cover the whole n-range (shared distribution) ==")
report("parity odd|even 96-333  <- THE CLAIM", *parity(96, 333))
report("mod-4 {0,3}|{1,2} 96-333", [n for n in rng(96, 333) if n % 4 in (0, 3)],
       [n for n in rng(96, 333) if n % 4 in (1, 2)])
report("mod-3 {0}|{1} 96-333", [n for n in rng(96, 333) if n % 3 == 0],
       [n for n in rng(96, 333) if n % 3 == 1])
report("comb runs of 7, 96-333", *comb(96, 333, 7))
report("comb runs of 20, 96-333", *comb(96, 333, 20))

print()
print("== different-span designs: the blocks cover different n-ranges (no shared one) ==")
report("contiguous halves 96-214|215-333", rng(96, 214), rng(215, 333))
report("shells 96-155+274-333|156-273", rng(96, 155) + rng(274, 333), rng(156, 273))
report("shells 96-170+290-333|171-289", rng(96, 170) + rng(290, 333), rng(171, 289))
report("disjoint ranges 10-214|215-333", rng(10, 214), rng(215, 333))
report("disjoint ranges 40-220|221-333", rng(40, 220), rng(221, 333))
report("disjoint ranges 80-230|231-333", rng(80, 230), rng(231, 333))
report("disjoint ranges 120-240|241-333", rng(120, 240), rng(241, 333))

print()
print("== designs with too few nodes: where overclaiming actually bites ==")
for lo in (217, 241, 261, 281):
    report("parity odd|even %d-400" % lo, *parity(lo, 400))

print()
print("== the condition (c) witnesses of the claim, same instrument ==")
for lo in (97, 99, 111, 151, 201):
    report("parity odd|even %d-400" % lo, *parity(lo, 400))

print()
print("=" * 78)
print("How to read this. OVERCLAIM is LICENSES minus CORRECT; where it is positive the design")
print("agrees with itself further than it is right. Version c of this script closed by calling")
print("that 'a property of designs with too few nodes per block, not of interleaving as such'.")
print("Its own output refutes that, which is why this version does not say it: mod-4 overclaims")
print("at a full 119 nodes per block, and a separate interleaving null gives 239 overclaims in")
print("300 randomised interleavings of [96,333] against 0 in 509 pairs of disjoint ranges. The")
print("honest reading is the narrow one - this table reports what each listed design did, and")
print("nothing about designs not listed.")
print()
print("Note also that CORRECT is measured against a reference of finite length (298 decimals),")
print("so a CORRECT value equal to it is a lower bound, printed as >=, and OVERCLAIM is n/a")
print("for any design licensing more than the reference determines.")
