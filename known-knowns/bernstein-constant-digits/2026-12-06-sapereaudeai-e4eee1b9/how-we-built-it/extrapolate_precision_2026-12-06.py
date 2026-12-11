"""The pre-registered precision claim, implemented BEFORE the data it will be applied to exists.

    python -I -B -u extrapolate_precision_2026-12-06.py CERTS_LIST PUBLISHED_B_FILE [--margin=K] [OUT_TXT]

CERTS_LIST is one or more certificate .jsonl paths, comma-separated; rows are merged and a
duplicate n with conflicting bounds is a hard error.

WHY THIS FILE EXISTS, AND WHEN IT WAS WRITTEN

It implements PREREG_precision_2026-12-05.md, written 2026-12-05T19:12:51Z. This program was
written 2026-12-06T13:15Z, while the dps = 600 ladder was at row 466 of 486 and still running.
No determination of beta at dps = 600 existed in any form at that moment, and none had been
computed from the 466 rows that did exist. The rules below are transcribed from the
pre-registration and nothing is chosen at run time.

It is a sibling of extrapolate_extension_2026-12-02.py, not a revision of it. That program
implements the 12-01 rule and is left exactly as it is, because it is the program that produced
the REJECTED verdict in RESULT_extension_2026-12-02.md. The arithmetic kernel here - val,
digits_of, enclose, block, common - is transcribed from it UNCHANGED, so the only differences
between the two programs are the three the pre-registration actually changed.

WHAT THE 12-05 PRE-REGISTRATION CHANGED, and nothing else

  1. The claim rule. 12-01 said  D = min(agreement over A, B, C) - 3.
     12-05 says:

         D = (the minimum agreement across all six determinations A, B, C, A', B', C') - (1 + M)

     The witnesses are INSIDE the minimum. That is the whole fix for the 12-02 failure: a
     witness always pins less than the pair it tests, so a rule that ignores the witnesses can
     put the claim above what the witnesses can confirm. It did, by 21 decimals, and acceptance
     condition 3 failed.

  2. The margin. MARGIN = 1 + M, where M is the largest overclaim MEASURED on this target, not
     chosen. Supplied here by --margin=K so that the enumerator that measures it is a separate,
     separately dated program whose output is visible in the command line. If --margin is not
     given, MARGIN falls back to 5 - the value the pre-registration fixed in advance for the
     case where M cannot be measured, one more than the largest overclaim ever measured here.

  3. The standing claim to beat. 274, filed 2026-12-05 as draft pull request #1354. Not 276:
     the 276 claim was withdrawn, and 274 is what a new claim has to improve on.

THE RULES THAT DID NOT CHANGE, transcribed from the 12-05 file

  Design. Keep each pair's lower bound; multiply its split point by N/333, rounding to NEAREST;
  the upper block runs from split+1 to N. The three pairs:

      A  n_lo 10, original split 214
      B  n_lo 40, original split 220
      C  n_lo 80, original split 230

  Cap. N = 405 when rows reach 486. Contingency, also pre-registered: if the ladder reaches only
  N_max < 486 then N = floor(N_max / 1.2) and the same rescaling applies. If N <= 333 the claim
  stays at 274 and this run is reported as not having reached far enough.

  Condition (c), strict. Every block's own largest n multiplied by 1.2, rounded UP.

  Acceptance, all required:
    1. every row used has verdict PASS and clears_1e-60 true
    2. A, B and C do not contradict each other inside the prefix all three determine
    3. all three condition (c) witnesses reproduce every one of the D claimed decimals
    4. the first 50 decimals match the published b-file
    5. D > 274
  If any fails, the claim stays at 274 and the failure is reported AS a failure. This program
  prints ACCEPTED or REJECTED on its last line and never silently falls back to a better design.

  The reverted A073001 digits a(50)-a(106) are not a target, a seed or a check. Only the first
  50 decimals of the b-file are read, and acceptance 4 compares only those.

Digits are TRUNCATED, never rounded.
"""
import json
import math
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True

argv = [a for a in sys.argv[1:]]
MARGIN_ARG = None
rest = []
for a in argv:
    if a.startswith("--margin="):
        MARGIN_ARG = int(a.split("=", 1)[1])
    else:
        rest.append(a)
if len(rest) < 2:
    raise SystemExit(__doc__.strip().splitlines()[2].strip())

CERTS_LIST = rest[0].split(",")
PUBLISHED = rest[1]
OUT = rest[2] if len(rest) > 2 else None

CURRENT_CLAIM = 274          # the standing claim this run must beat to be worth anything
ORIG_CAP = 333               # the cap the three designs were defined at
DESIGNS = (("A", 10, 214), ("B", 40, 220), ("C", 80, 230))
MARGIN_FALLBACK = 5          # fixed by the pre-registration for the case where M is unmeasured
CAP = 800                    # how many decimals are extracted from a bracket before comparing

# The six determinations the pre-registration tabulates. The rescaling rule below must reproduce
# these exactly; if it does not, this program refuses to run rather than claim anything.
PREREG_TABLE = {
    "A": (10, 260, 405, 312, 486),
    "B": (40, 268, 405, 322, 486),
    "C": (80, 280, 405, 336, 486),
}

if MARGIN_ARG is None:
    MARGIN = MARGIN_FALLBACK
    MARGIN_SRC = "pre-registered fallback (M not supplied)"
else:
    MARGIN = 1 + MARGIN_ARG
    MARGIN_SRC = "1 + M, M = %d measured" % MARGIN_ARG


def val(pair):
    m, e = int(pair[0]), int(pair[1])
    return F(m) * (F(1, 1 << -e) if e < 0 else F(1 << e))


rows, flags = {}, {}
for path in CERTS_LIST:
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            n = int(r["n"])
            lo, hi = val(r["L_man_exp"]), val(r["U_man_exp"])
            if n in rows and rows[n] != (lo, hi):
                raise SystemExit("row n=%d appears twice with different bounds" % n)
            rows[n] = (lo, hi)
            flags[n] = (r.get("verdict"), bool(r.get("clears_1e-60")))

n_max_avail = max(rows)
print("certificates: %d rows, n = %d..%d, from %d file(s)"
      % (len(rows), min(rows), n_max_avail, len(CERTS_LIST)))
gaps = [n for n in range(min(rows), n_max_avail + 1) if n not in rows]
if gaps:
    raise SystemExit("gaps in the certificate set: %r" % gaps[:20])
print("no gaps.")
print("margin: %d  (%s)" % (MARGIN, MARGIN_SRC))

# ---- the cap, by the pre-registered rule and its contingency
N = 405 if n_max_avail >= 486 else int(math.floor(n_max_avail / 1.2))
print()
print("CAP, by the pre-registered rule")
print("  highest certified row : %d" % n_max_avail)
print("  claim cap N           : %d  (%s)"
      % (N, "pre-registered 405" if n_max_avail >= 486
         else "contingency: floor(%d/1.2)" % n_max_avail))
if N <= ORIG_CAP:
    print()
    print("N = %d does not exceed the cap the standing claim already uses (%d)." % (N, ORIG_CAP))
    print("Per the pre-registration the claim stays at %d." % CURRENT_CLAIM)
    print("REJECTED")
    sys.exit(1)
scale = N / ORIG_CAP
print("  rescaling factor N/%d : %.6f" % (ORIG_CAP, scale))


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


def enclose(lo_n, hi_n):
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
    return lo, hi


def block(lo_n, hi_n):
    a, b = enclose(lo_n, hi_n)
    da, db = digits_of(a, CAP), digits_of(b, CAP)
    p = next((i for i in range(CAP) if da[i] != db[i]), CAP)
    return p, da[:p]


def common(a, b):
    lim = min(len(a), len(b))
    return next((i for i in range(lim) if a[i] != b[i]), lim)


def pair(lo1, hi1, lo2, hi2, label):
    pa, da = block(lo1, hi1)
    pb, db = block(lo2, hi2)
    lic = common(da, db)
    print("  %-30s %4d+%-4d nodes  n_max %3d/%3d  pins %3d/%3d  AGREE %3d"
          % (label, hi1 - lo1 + 1, hi2 - lo2 + 1, hi1, hi2, pa, pb, lic))
    return lic, da[:lic]


# ---- the six determinations, by the pre-registered rescaling rule
built = []
for name, n_lo, orig_split in DESIGNS:
    split = int(round(orig_split * scale))
    w_split = int(math.ceil(split * 1.2))
    w_cap = int(math.ceil(N * 1.2))
    built.append((name, n_lo, split, w_split, w_cap))

if n_max_avail >= 486:
    got = {name: (n_lo, split, N, w_split, w_cap)
           for name, n_lo, split, w_split, w_cap in built}
    if got != PREREG_TABLE:
        raise SystemExit("the rescaling rule did not reproduce the pre-registered table:\n"
                         "  computed %r\n  expected %r" % (got, PREREG_TABLE))
    print("  the six determinations match the pre-registered table exactly.")

# ---- acceptance condition 1, before anything else is computed
print()
print("ACCEPTANCE 1: every row that will be used carries PASS and clears_1e-60")
used = set()
for name, n_lo, split, w_split, w_cap in built:
    used |= set(range(n_lo, N + 1))
    if w_cap <= n_max_avail:
        used |= set(range(n_lo, w_cap + 1))
bad = [n for n in sorted(used) if flags.get(n, (None, False)) != ("PASS", True)]
print("  rows used: %d (n = %d..%d)" % (len(used), min(used), max(used)))
if bad:
    print("  FAILED: %d row(s) lack PASS/clears_1e-60, first few: %r" % (len(bad), bad[:10]))
    print("Per the pre-registration the claim stays at %d." % CURRENT_CLAIM)
    print("REJECTED")
    sys.exit(1)
print("  all %d rows PASS and clear 1e-60" % len(used))

# ---- condition (a): the three claim pairs
print()
print("CONDITION (a): the three pre-registered pairs of disjoint ranges, cap N = %d" % N)
lics = []
for name, n_lo, split, _, _ in built:
    lic, s = pair(n_lo, split, split + 1, N,
                  "%s  %d-%d | %d-%d" % (name, n_lo, split, split + 1, N))
    lics.append((lic, s))

# ---- condition (c), strict: the three witnesses. Computed BEFORE D, because under the 12-05
# rule the witnesses are inside the minimum that sets D.
print()
print("CONDITION (c), strict: every block's own largest n raised by >= 20%")
wit = []
unavailable = []
for name, n_lo, split, w_split, w_cap in built:
    if w_cap > n_max_avail:
        print("  %s  needs rows to %d, have %d - WITNESS UNAVAILABLE" % (name, w_cap, n_max_avail))
        unavailable.append(name)
        continue
    lic, s = pair(n_lo, w_split, w_split + 1, w_cap,
                  "%s' %d-%d | %d-%d" % (name, n_lo, w_split, w_split + 1, w_cap))
    step_ok = (w_split / split >= 1.2) and (w_cap / N >= 1.2)
    print("       raises %d->%d (+%.1f%%) and %d->%d (+%.1f%%)%s"
          % (split, w_split, 100 * (w_split / split - 1), N, w_cap,
             100 * (w_cap / N - 1), "" if step_ok else "  - STEP TOO SMALL"))
    wit.append((name, lic, s, step_ok))

if unavailable:
    print()
    print("A strict witness is unavailable for %s, so condition (c) cannot be tested as"
          % ", ".join(unavailable))
    print("pre-registered and acceptance condition 3 cannot hold.")
    print("Per the pre-registration the claim stays at %d." % CURRENT_CLAIM)
    print("REJECTED")
    sys.exit(1)

# ---- the claim: minimum over ALL SIX, which is the 12-05 change
print()
print("THE CLAIM, by the pre-registered rule  D = min(agreement over A,B,C,A',B',C') - %d"
      % MARGIN)
six = [(name, l) for (name, _, _, _, _), (l, _) in zip(built, lics)] \
    + [(name + "'", l) for name, l, _, _ in wit]
for name, l in six:
    print("  %-3s agrees on %3d" % (name, l))
weakest_name, weakest = min(six, key=lambda t: t[1])
print("  minimum is %s at %d, so D = %d - %d = %d"
      % (weakest_name, weakest, weakest, MARGIN, weakest - MARGIN))
D = weakest - MARGIN

# base prefix: take it from the weakest determination, whichever of the six that is
allsix = [(name, l, s) for (name, _, _, _, _), (l, s) in zip(built, lics)] \
    + [(name + "'", l, s) for name, l, s, _ in wit]
base = next(s for name, l, s in allsix if name == weakest_name)[:weakest]

# ---- acceptance 2: the three claim pairs must not contradict each other
print()
print("ACCEPTANCE 2: the three claim pairs A, B, C do not contradict each other")
pref = min(l for l, _ in lics)
ref = lics[0][1][:pref]
clash = None
for l, s in lics[1:]:
    i = next((k for k in range(pref) if s[k] != ref[k]), None)
    if i is not None:
        clash = i + 1
        break
if clash:
    print("  FAILED: they disagree at decimal %d" % clash)
    print("Per the pre-registration the claim stays at %d." % CURRENT_CLAIM)
    print("REJECTED")
    sys.exit(1)
print("  they agree on all %d decimals of the weakest of the three" % pref)

# ---- acceptance 3: every witness reproduces every claimed decimal
print()
print("ACCEPTANCE 3: all three strict witnesses reproduce the claim")
held = True
for name, l, s, step_ok in wit:
    ok = step_ok and l >= D and s[:D] == base[:D]
    where = None
    if l >= D and s[:D] != base[:D]:
        where = next(k for k in range(D) if s[k] != base[k]) + 1
    print("  %s' licenses %d, needs %d: %s%s"
          % (name, l, D,
             "holds, all %d claimed decimals reproduced" % D if ok else "FAILS",
             "" if where is None else " - disagrees at decimal %d" % where))
    held = held and ok
print("  %s" % ("all three hold" if held else "FAILED"))

# ---- condition (b) / acceptance 4
print()
print("CONDITION (b) / ACCEPTANCE 4: the first 50 decimals against the published value")
pairs_pub = []
for line in open(PUBLISHED, encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    idx, d = line.split()
    pairs_pub.append((int(idx), d))
if [i for i, _ in pairs_pub] != list(range(len(pairs_pub))):
    raise SystemExit("b-file indices are not 0,1,2,...")
pub = "".join(d for _, d in pairs_pub)
# A073001 has offset 0,1: a(0) = 2 is the FIRST DECIMAL DIGIT, not an integer part.
# Only the first 50 are read. a(50)-a(106) were reverted upstream and are not used here.
bmatch = pub[:50] == base[:50]
print("  b-file supplies %d decimals; first 50: %s"
      % (len(pub), "match" if bmatch else "MISMATCH"))

print()
print("ACCEPTANCE 5: D beats the standing claim of %d" % CURRENT_CLAIM)
beats = D > CURRENT_CLAIM
print("  D = %d, %s" % (D, "beats it by %d" % (D - CURRENT_CLAIM) if beats else "does NOT beat it"))

digits = base[:D]
print()
print("THE VALUE (%d decimals, truncated not rounded)" % D)
value = "0." + digits
print(value)
print()
print("continuation past the claim, from the weakest determination: %s" % base[D:D + 8])

ok_all = (not clash) and held and bmatch and beats
print()
if ok_all:
    if OUT:
        with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(value + "\n")
        print("wrote %s" % OUT)
    print("ACCEPTED")
else:
    print("One or more pre-registered acceptance conditions failed.")
    print("Per the pre-registration the claim stays at %d and this is reported as a failure."
          % CURRENT_CLAIM)
    print("REJECTED")
sys.exit(0 if ok_all else 1)
