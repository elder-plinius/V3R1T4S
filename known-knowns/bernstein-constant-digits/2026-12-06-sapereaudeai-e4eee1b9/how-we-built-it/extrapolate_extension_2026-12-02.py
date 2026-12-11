"""The pre-registered extension claim, implemented BEFORE the data exists.

    python -I -u extrapolate_extension_2026-12-02.py CERTS_LIST PUBLISHED_B_FILE [OUT_TXT]

CERTS_LIST is one or more certificate .jsonl paths, comma-separated; rows are merged and a
duplicate n with conflicting bounds is a hard error.

WHY THIS FILE EXISTS NOW. It implements PREREG_extension_2026-12-01.md, written 2026-12-01T22:55Z
before any row above n = 400 had been solved. Writing the derivation before the rows exist is
the point: there is then no room to adjust a design, a cap or a margin after seeing a digit
count. Every rule below is transcribed from that file and nothing is chosen at run time.

THE PRE-REGISTERED RULES, transcribed

  Design. Keep each pair's lower bound; multiply its split point by N/333, rounding to NEAREST;
  the upper block runs from split+1 to N. The three pairs are the rescaled versions of the three
  used at 276:

      A  n_lo 10, original split 214
      B  n_lo 40, original split 220
      C  n_lo 80, original split 230

  Cap. N = 405 when rows reach 486. Contingency, also pre-registered: if the ladder reaches only
  N_max < 486 then N = floor(N_max / 1.2) and the same rescaling applies. If N <= 333 the claim
  stays at 276 and this run is reported as not having reached far enough.

  Claim.  D = (minimum agreement across A, B and C) - 3.
  The minus 3 is the margin convention already used at 276, where the pairs licensed 279, 281
  and 285 and the claim was the weakest minus three.

  Condition (c), strict. Every block's own largest n multiplied by 1.2, rounded UP.

  Acceptance, all required:
    1. every row used has verdict PASS and clears_1e-60 true
    2. A, B and C do not contradict each other inside the prefix all three determine
    3. all three condition (c) witnesses reproduce every one of the D claimed decimals
    4. the first 50 decimals match the published b-file
    5. D > 276
  If any fails, the claim stays at 276 and the failure is reported AS a failure. This program
  prints ACCEPTED or REJECTED on its last line and never silently falls back to a better design.

Digits are TRUNCATED, never rounded.
"""
import json
import math
import sys
from fractions import Fraction as F

CERTS_LIST = sys.argv[1].split(",")
PUBLISHED = sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else None

CURRENT_CLAIM = 276          # the standing claim this run must beat to be worth anything
ORIG_CAP = 333               # the cap the three designs were defined at
DESIGNS = (("A", 10, 214), ("B", 40, 220), ("C", 80, 230))
MARGIN = 3
CAP = 800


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


# ---- acceptance condition 1, before anything else is computed
print()
print("ACCEPTANCE 1: every row that will be used carries PASS and clears_1e-60")
used = set()
built = []
for name, n_lo, orig_split in DESIGNS:
    split = int(round(orig_split * scale))
    w_split = int(math.ceil(split * 1.2))
    w_cap = int(math.ceil(N * 1.2))
    built.append((name, n_lo, split, w_split, w_cap))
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

# ---- condition (a)
print()
print("CONDITION (a): the three pre-registered pairs of disjoint ranges, cap N = %d" % N)
lics = []
for name, n_lo, split, _, _ in built:
    lic, s = pair(n_lo, split, split + 1, N,
                  "%s  %d-%d | %d-%d" % (name, n_lo, split, split + 1, N))
    lics.append((lic, s))

weakest = min(l for l, _ in lics)
base = lics[0][1][:weakest]
clash = None
for l, s in lics[1:]:
    i = next((k for k in range(weakest) if s[k] != base[k]), None)
    if i is not None:
        clash = i + 1
        break
print()
print("ACCEPTANCE 2: the three pairs do not contradict each other")
if clash:
    print("  FAILED: they disagree at decimal %d" % clash)
    print("Per the pre-registration the claim stays at %d." % CURRENT_CLAIM)
    print("REJECTED")
    sys.exit(1)
print("  they agree on all %d decimals of the weakest" % weakest)

D = weakest - MARGIN
digits = base[:D]
print()
print("THE CLAIM, by the pre-registered rule  D = min(agreements) - %d" % MARGIN)
print("  weakest pair licenses %d, so D = %d" % (weakest, D))

# ---- condition (c), strict
print()
print("CONDITION (c), strict: every block's own largest n raised by >= 20%")
held = True
for name, n_lo, split, w_split, w_cap in built:
    if w_cap > n_max_avail:
        print("  %s  needs rows to %d, have %d - WITNESS UNAVAILABLE" % (name, w_cap, n_max_avail))
        held = False
        continue
    lic, s = pair(n_lo, w_split, w_split + 1, w_cap,
                  "%s' %d-%d | %d-%d" % (name, n_lo, w_split, w_split + 1, w_cap))
    ok = lic >= D and s[:D] == digits
    print("       raises %d->%d (+%.1f%%) and %d->%d (+%.1f%%): %s"
          % (split, w_split, 100 * (w_split / split - 1), N, w_cap,
             100 * (w_cap / N - 1),
             "holds, all %d claimed decimals reproduced" % D if ok else "FAILS"))
    held = held and ok and (w_split / split >= 1.2) and (w_cap / N >= 1.2)
print()
print("ACCEPTANCE 3: all three strict witnesses reproduce the claim")
print("  %s" % ("all three hold" if held else "FAILED"))

# ---- condition (b)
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
bmatch = pub[:50] == digits[:len(pub[:50])]
print("  b-file supplies %d decimals; first %d: %s"
      % (len(pub), min(50, len(pub)), "match" if bmatch else "MISMATCH"))

print()
print("ACCEPTANCE 5: D beats the standing claim of %d" % CURRENT_CLAIM)
beats = D > CURRENT_CLAIM
print("  D = %d, %s" % (D, "beats it by %d" % (D - CURRENT_CLAIM) if beats else "does NOT beat it"))

print()
print("THE VALUE (%d decimals, truncated not rounded)" % D)
value = "0." + digits
print(value)
print()
print("continuation past the claim, from the weakest pair: %s" % base[D:D + 8])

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
