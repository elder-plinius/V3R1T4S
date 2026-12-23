"""Standalone checker for the claim: 334 decimals of Bernstein's constant.

    python3 verify-it-yourself/verify.py          (run from the package folder)

Python standard library only - no numpy, no mpmath, no flint.

What it checks, in order:

  0  object integrity: every object/ file matches SHA256SUMS.
  1  the de la Vallee Poussin bracket of each checked sample certificate, both bounds, from
     the definition. This is a SAMPLE and is labelled as such, with the rows it skips named.
  2  the 334 claimed decimals, re-derived in EXACT rational arithmetic from
     object/certs_bounds_1-486_dps600.jsonl over DISJOINT node blocks (condition a).
  3  condition (b): the first 50 decimals against the published value recorded in
     the-record-we-beat/RECORD.md.
  4  condition (c): all three strict witnesses, each block's largest n raised by >= 20%.
  5  the claim rule arithmetic, re-applied: D = min over all six determinations - (1 + M).
  6  the regime this claim lives in, measured: precision-limited against disagreement-limited.
  7  the margin, re-derived against the claim's own interest.
  8  every design found to contradict the claim, and what condition (c) does to each. There
     are six. This checker FAILS if any of them survives.
  9  the limits of this claim, demonstrated rather than asserted.

The last line printed is PASS or FAIL.

Why the precision is 900 and not less
-------------------------------------
Section 1's precision was measured, not chosen. At 800 digits the lower bound of the largest
sample row, n = 344, CANNOT be certified - the check reports it as not certified, correctly,
because 800 digits do not resolve the gap between min|g| and the certified L. At 900 it is
certified. Cost is quadratic in precision, so the temptation is to go lower; the measurement is
the reason not to.

Why section 1 skips six of the nineteen shipped rows
---------------------------------------------------
check_run.py allows a package checker 900 seconds and runs it twice. Section 1 costs about n^2
per row. So section 1 checks, by a rule and not by taste, every shipped row with n <= 128 plus
the largest shipped row: thirteen of the nineteen. Whole-run cost measured on the build machine
was 403 to 458 s over three runs, nearly all of it section 1.

The six it skips are n = 260, 268, 280, 312, 322 and 336, and the arithmetic of skipping them is
worth writing down because it is not a close call. Summing n^2 over the thirteen checked rows
gives 199,678; over all nineteen it gives 731,426. Interval-checking all nineteen therefore costs
about 3.66x section 1's time - roughly 1,400 s on this machine, against an allowance of 900 s per
run that the kit spends twice. The skip is not prudence, it is arithmetic.

Those six rows are shipped in full precisely so that a reader can check them independently at
their own pace, and the certifier that produced them is in how-we-built-it/. The skip is a budget
decision about this checker and is not a statement that those rows are less certain.

The rule is written as a rule, not a list, so it tracks the shipped set: see SECTION1_SMALL_MAX
below. An earlier version of this docstring said "all fifteen shipped certificates" and named
"the two it skips - n = 260 and n = 280". Both figures were from the previous package, which
shipped fifteen certificates; this one ships nineteen and skips six. The code was right and the
comment was stale, which is the more dangerous way round, because a reader checks the comment.

Two different kinds of arithmetic are used, on purpose
------------------------------------------------------
Sections 2 and 4 to 8 are **exact rational** arithmetic (`fractions`). That is the claim itself;
it is cheap and nothing about it is approximate.

Section 1 uses **rigorous interval arithmetic** built on `decimal` with directed rounding
(ROUND_FLOOR for every lower end, ROUND_CEILING for every upper end), evaluating the Chebyshev
series by Clenshaw's recurrence. It is rigorous - every reported bound encloses the true value -
but it is not exact: exact rational evaluation at these inputs needs intermediate integers of
hundreds of thousands of digits per evaluation, which cannot fit a 15-minute budget. Where a
bound cannot be certified at this precision the check reports it as NOT CERTIFIED rather than
passing.

The one place exact integers are kept is the Descartes sign count, where only the signs of
integer coefficients matter and the conversion is cheap.

Definition
----------
E_m(|x|) = min over polynomials p of degree <= m of max over x in [-1,1] of |p(x) - |x||,
and beta = lim_{n->inf} 2n E_2n(|x|).

|x| is even, so the best approximation is even and, with t = x^2,
E_2n(|x|) = E_n(sqrt t) on [0,1]. A row labelled n is about E_2n(|x|). With s = sqrt(t) the
row's error function is

    g(s) = p(s^2) - s          on s in [0,1],

which is exactly p(x^2) - |x| at x = s. The polynomial is given in the shifted Chebyshev
basis: p(t) = sum_k c_k T_k(2t - 1).

Lower bound (de la Vallee Poussin). If g alternates in sign at n+2 points in [0,1] then
E_n(sqrt t) >= min_i |g(s_i)|. This holds for EVERY polynomial of degree <= n, so it needs
no optimality claim about p - that is what makes the row a certificate.

Upper bound. E_n(sqrt t) <= max_[0,1] |g| because p is a competitor. g' has at most n
positive roots by Descartes' rule of signs; the row supplies n disjoint intervals each
containing one, so those are all of them and g has no other critical point in (0,1). Each
critical value is bounded by Taylor about the root with any upper bound M2 on |g''|; a
loose M2 makes the bound loose, never wrong.

Three field conventions that are easy to misread
------------------------------------------------
`coefficients` are shifted-Chebyshev, p(t) = sum_k c_k T_k(2t - 1), not a monomial expansion.
`points` are in s = sqrt(t), not in t. `root_intervals` enclose the roots of g', the derivative,
not the alternation points and not the roots of g.
"""
import hashlib
import json
import math
import os
import re
import sys
from decimal import (Context, Decimal, getcontext, ROUND_CEILING, ROUND_FLOOR)
from fractions import Fraction

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
OBJ = os.path.join(PKG, "object")

PREC = 900
CLO = Context(prec=PREC, rounding=ROUND_FLOOR, Emin=-99999999, Emax=99999999)
CHI = Context(prec=PREC, rounding=ROUND_CEILING, Emin=-99999999, Emax=99999999)

# Any Decimal operation written with a plain operator - abs(), unary minus, * - uses the
# THREAD-DEFAULT context, whose precision is 28 digits, not the contexts above. That silently
# truncates a 900-digit value to 28 digits and rounds it, which moves values across bracket
# endpoints and produces false failures. Everything below either uses CLO/CHI explicitly or uses
# the context-free copy_abs(); the default context is widened too, so that an operation
# overlooked in future degrades precision rather than wrecking it.
getcontext().prec = PREC
getcontext().Emin = -99999999
getcontext().Emax = 99999999

# How many decimals are extracted from a bracket before two of them are compared. Blocks here
# pin up to 500, so 700 leaves headroom and never truncates a comparison.
DIG = 700

# The margin, from PREREG_precision_2026-12-05.md section 5. MARGIN = 1 + M with M measured;
# where M is not established from above, the pre-registration fixes the fallback at 5, one more
# than the largest overclaim ever measured on this target. Section 7 re-derives why 5 holds.
MARGIN = 5

SECTION1_SMALL_MAX = 128   # the rule for which rows section 1 interval-checks; see the docstring

problems = []
notes = []
ZERO = Decimal(0)


def say(ok, label, detail=""):
    print("  %-5s %s%s" % ("ok" if ok else "FAIL", label,
                           ("  " + detail) if detail else ""))
    sys.stdout.flush()
    if not ok:
        problems.append(label)


# ------------------------------------------------- rigorous intervals on decimal
class Iv(object):
    """[lo, hi] with every operation rounded outward, so it always encloses."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    def __add__(self, o):
        return Iv(CLO.add(self.lo, o.lo), CHI.add(self.hi, o.hi))

    def __sub__(self, o):
        return Iv(CLO.subtract(self.lo, o.hi), CHI.subtract(self.hi, o.lo))

    def __mul__(self, o):
        a, b, c, d = self.lo, self.hi, o.lo, o.hi
        los = (CLO.multiply(a, c), CLO.multiply(a, d),
               CLO.multiply(b, c), CLO.multiply(b, d))
        his = (CHI.multiply(a, c), CHI.multiply(a, d),
               CHI.multiply(b, c), CHI.multiply(b, d))
        return Iv(min(los), max(his))

    def straddles_zero(self):
        return self.lo <= ZERO <= self.hi

    def abs_lower(self):
        """A rigorous lower bound on |value|; 0 if the interval straddles zero.

        copy_abs(), not abs(): abs() would round to the default context's 28 digits.
        """
        if self.straddles_zero():
            return ZERO
        return min(self.lo.copy_abs(), self.hi.copy_abs())

    def abs_upper(self):
        """A rigorous upper bound on |value|. copy_abs() for the same reason."""
        return max(self.lo.copy_abs(), self.hi.copy_abs())


def exact_iv(text):
    """An interval for an exact decimal string (a point interval)."""
    d = Decimal(text)
    return Iv(d, d)


def dyadic_iv(pair):
    """An interval enclosing mantissa * 2**exponent."""
    m = int(pair[0])
    e = int(pair[1])
    if e >= 0:
        v = Decimal(m << e)
        return Iv(v, v)
    den = Decimal(1 << (-e))
    return Iv(CLO.divide(Decimal(m), den), CHI.divide(Decimal(m), den))


def clenshaw(c, x):
    """(p, dp/dx) for p = sum_k c[k] T_k(x), by Clenshaw and its derivative.

    b_k   = c_k + 2x b_{k+1} - b_{k+2}
    b'_k  = 2 b_{k+1} + 2x b'_{k+1} - b'_{k+2}
    p     = c_0 + x b_1 - b_2 ;  dp/dx = b_1 + x b'_1 - b'_2
    """
    two = Iv(Decimal(2))
    n = len(c) - 1
    b1 = Iv(ZERO)
    b2 = Iv(ZERO)
    d1 = Iv(ZERO)
    d2 = Iv(ZERO)
    for k in range(n, 0, -1):
        bk = c[k] + two * x * b1 - b2
        dk = two * b1 + two * x * d1 - d2
        b2, b1 = b1, bk
        d2, d1 = d1, dk
    p = c[0] + x * b1 - b2
    dp = b1 + x * d1 - d2
    return p, dp


# ------------------------------------------------------------- helpers (exact)
def man_exp_frac(pair):
    m, e = int(pair[0]), int(pair[1])
    return Fraction(m) * (Fraction(1, 1 << -e) if e < 0 else Fraction(1 << e))


def dec_to_scaled_int(text, scale):
    text = text.strip()
    neg = text.startswith("-")
    if neg:
        text = text[1:]
    whole, frac = text.split(".", 1) if "." in text else (text, "")
    if len(frac) > scale:
        raise ValueError("scale too small")
    v = int((whole or "0") + frac + "0" * (scale - len(frac)))
    return -v if neg else v


def decimals_of(frac, k):
    num, den = frac.numerator, frac.denominator
    num %= den
    out = []
    for _ in range(k):
        num *= 10
        out.append(str(num // den))
        num %= den
    return "".join(out)


# ------------------------------------------------------- 0. object integrity
print("0. object integrity against SHA256SUMS")
sums_path = os.path.join(PKG, "SHA256SUMS")
if not os.path.exists(sums_path):
    say(False, "SHA256SUMS missing")
else:
    checked = bad = 0
    for line in open(sums_path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        digest, rel = line.split(None, 1)
        rel = rel.strip()
        if not rel.startswith("object/"):
            continue
        p = os.path.join(PKG, rel)
        if not os.path.exists(p):
            bad += 1
            print("        missing: %s" % rel)
            continue
        h = hashlib.sha256()
        with open(p, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        checked += 1
        if h.hexdigest() != digest:
            bad += 1
            print("        differs: %s" % rel)
    say(bad == 0, "every object/ file matches its recorded sha256",
        "%d files checked, %d differ" % (checked, bad))

# ------------------------------------------ 1. the sample brackets, rigorously
print()
sample_dir = os.path.join(OBJ, "certs_full_sample")
all_files = sorted(f for f in os.listdir(sample_dir) if f.endswith(".json"))
all_ns = sorted(int(re.search(r"(\d+)", f).group(1)) for f in all_files)
largest = max(all_ns)
check_ns = [n for n in all_ns if n <= SECTION1_SMALL_MAX or n == largest]
skip_ns = [n for n in all_ns if n not in check_ns]
print("1. de la Vallee Poussin brackets of the sample certificates, from the definition")
print("   shipped: %d rows, n = %s" % (len(all_ns), ", ".join(str(n) for n in all_ns)))
print("   checked here: %d (every n <= %d, plus the largest shipped row n = %d)"
      % (len(check_ns), SECTION1_SMALL_MAX, largest))
if skip_ns:
    print("   NOT checked here, for the time budget stated in the docstring: n = %s"
          % ", ".join(str(n) for n in skip_ns))
rows_ok = 0
not_certified = []

for n in check_ns:
    rec = json.load(open(os.path.join(sample_dir, "cert_n%03d.json" % n), encoding="utf-8"))
    co = rec["coefficients"]
    pts = rec["points"]
    Lf = man_exp_frac(rec["L_man_exp"])
    Uf = man_exp_frac(rec["U_man_exp"])
    # one-sided rigorous bounds: L_dn <= L and U_up >= U, so comparing against them is
    # conservative in the direction that matters for each test
    L_dn = CLO.divide(Decimal(Lf.numerator), Decimal(Lf.denominator))
    U_up = CHI.divide(Decimal(Uf.numerator), Decimal(Uf.denominator))

    bad = []
    if len(co) != n + 1:
        bad.append("expected %d coefficients, got %d" % (n + 1, len(co)))
    if len(pts) != n + 2:
        bad.append("expected %d points, got %d" % (n + 2, len(pts)))
    if bad:
        say(False, "n=%d" % n, "; ".join(bad))
        continue

    C = [exact_iv(s) for s in co]
    one = Iv(Decimal(1))
    two = Iv(Decimal(2))

    def g_and_gp(s_iv, C=C, one=one, two=two):
        """g(s) = p(s^2) - s and g'(s) = 2s p'(s^2) - 1, as enclosing intervals."""
        t = s_iv * s_iv
        x = two * t - one
        p, dpdx = clenshaw(C, x)
        g = p - s_iv
        gp = two * s_iv * (two * dpdx) - one
        return g, gp

    # ---- lower bound: ordering, range, strict alternation, min|g| >= L
    inc_ok = True
    rng_ok = True
    prev = None
    gvals = []
    for text in pts:
        d = Decimal(text)
        if d < 0 or d > 1:
            rng_ok = False
        if prev is not None and not (d > prev):
            inc_ok = False
        prev = d
        g, _ = g_and_gp(exact_iv(text))
        gvals.append(g)

    alt_ok = True
    for g in gvals:
        if g.straddles_zero():
            alt_ok = False
            break
    if alt_ok:
        for i in range(len(gvals) - 1):
            if (gvals[i].lo > ZERO) == (gvals[i + 1].lo > ZERO):
                alt_ok = False
                break
    minabs = min(g.abs_lower() for g in gvals) if gvals else ZERO
    lower_ok = inc_ok and rng_ok and alt_ok and (minabs >= L_dn)

    # ---- Descartes sign count, in exact integers (signs are what matter)
    E = max(max(len(c.split(".")[1]) if "." in c else 0 for c in co),
            max(len(s.split(".")[1]) if "." in s else 0 for s in pts))
    Ci = [dec_to_scaled_int(c, E) for c in co]
    S = 10 ** E

    def mul_by_x(poly):
        out = [0] * (len(poly) + 1)
        for i, a in enumerate(poly):
            out[i + 1] += 2 * a
            out[i] -= a
        return out

    Tkm1 = [1]
    Tk = [-1, 2]
    P = [Ci[0]] + [0] * n
    if n >= 1:
        for i, a in enumerate(Tk):
            P[i] += Ci[1] * a
    for k in range(2, n + 1):
        T1 = [2 * v for v in mul_by_x(Tk)]
        for i, a in enumerate(Tkm1):
            T1[i] -= a
        Tkm1, Tk = Tk, T1
        for i, a in enumerate(Tk):
            P[i] += Ci[k] * a
    deg = 2 * n
    Gi = [0] * (deg + 1)
    for i, a in enumerate(P):
        Gi[2 * i] += a
    Gi[1] -= S
    Gpi = [j * Gi[j] for j in range(1, deg + 1)]
    nz = [v for v in Gpi if v != 0]
    sign_changes = sum(1 for i in range(len(nz) - 1)
                       if (nz[i] > 0) != (nz[i + 1] > 0))

    # ---- root intervals: ordered, disjoint, each bracketing a root of g'
    ivs = [(dyadic_iv(pr[0]), dyadic_iv(pr[1])) for pr in rec["root_intervals"]]
    count_ok = (sign_changes == n) and (len(ivs) == n)
    order_ok = True
    for j, (a, b) in enumerate(ivs):
        if not (a.lo > ZERO and b.hi <= Decimal(1) and a.hi <= b.hi):
            order_ok = False
        if j and not (ivs[j - 1][1].hi < a.lo):
            order_ok = False

    roots_ok = True
    exact_root_cases = 0
    for a, b in ivs:
        _, ga = g_and_gp(a)
        _, gb = g_and_gp(b)
        if a.lo == a.hi and b.lo == b.hi and a.lo == b.lo:
            exact_root_cases += 1
            if not ga.straddles_zero():
                roots_ok = False
        else:
            if ga.straddles_zero() or gb.straddles_zero():
                roots_ok = False
                break
            if (ga.lo > ZERO) == (gb.lo > ZERO):
                roots_ok = False
                break

    # ---- M2 >= sup|g''|, the Markov bound, computed with upward rounding
    M2 = ZERO
    for k, c in enumerate(co):
        w = CHI.multiply(Decimal(c).copy_abs(),
                         Decimal((2 * k) ** 2 * ((2 * k) ** 2 - 1)))
        M2 = CHI.add(M2, w)
    M2 = CHI.divide(M2, Decimal(3))

    g0, _ = g_and_gp(Iv(ZERO))
    g1, _ = g_and_gp(Iv(Decimal(1)))
    upper_ok = (g0.abs_upper() <= U_up) and (g1.abs_upper() <= U_up)
    if upper_ok:
        for a, b in ivs:
            ga, _ = g_and_gp(a)
            width = CHI.subtract(b.hi, a.lo)
            term = CHI.divide(CHI.multiply(M2, CHI.multiply(width, width)),
                              Decimal(2))
            if CHI.add(ga.abs_upper(), term) > U_up:
                upper_ok = False
                break

    ok = (lower_ok and count_ok and order_ok and roots_ok and upper_ok
          and L_dn <= U_up)
    if ok:
        rows_ok += 1
    else:
        not_certified.append(n)
    detail = "" if ok else ("lower=%s descartes=%s order=%s roots=%s upper=%s"
                            % (lower_ok, count_ok, order_ok, roots_ok, upper_ok))
    say(ok, "n=%-4d both bounds certified from the definition" % n, detail)

say(rows_ok == len(check_ns), "checked sample rows certified",
    "%d of %d%s" % (rows_ok, len(check_ns),
                    "" if not not_certified else "; not certified: %s" % not_certified))
notes.append("Section 1 is a SAMPLE: %d rows interval-checked here out of 486 in the ladder. It "
             "is not a proof that all 486 rows hold. The certifier that produced all of them is "
             "in how-we-built-it/, and panel/reproduce.md records what a reviewer ran."
             % len(check_ns))
notes.append("Section 1 is rigorous but not exact: every bound is rounded outward, so a pass is "
             "sound, and a bound that cannot be resolved at %d digits is reported as not "
             "certified rather than passed. %d digits is not a round number chosen for comfort - "
             "at 800 the largest sample row's lower bound cannot be certified." % (PREC, PREC))
if skip_ns:
    notes.append("Section 1 did not interval-check n = %s. That is this checker's time budget "
                 "(check_run.py allows 900 s and runs it twice; those rows cost about n^2 each), "
                 "not a statement that they are less certain. They ship in full so they can be "
                 "checked independently." % ", ".join(str(n) for n in skip_ns))

# ------------------------------------------- 2. re-derive the claimed decimals
print()
print("2. the claimed decimals, re-derived in exact rational arithmetic")
EXTRACT = "certs_bounds_1-486_dps600.jsonl"
bounds = {}
flags = {}
with open(os.path.join(OBJ, EXTRACT), encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)
        bounds[int(r["n"])] = (man_exp_frac(r["L_man_exp"]), man_exp_frac(r["U_man_exp"]))
        flags[int(r["n"])] = (r.get("verdict"), bool(r.get("clears_1e-60")),
                              r.get("exact_recheck"), r.get("dps"))
say(len(bounds) == 486, "bounds file holds 486 rows",
    "n=%d..%d" % (min(bounds), max(bounds)))
say(not [n for n in range(min(bounds), max(bounds) + 1) if n not in bounds],
    "the bounds file has no gaps")
say(all(flags[n][0] == "PASS" and flags[n][1] for n in bounds),
    "every row carries verdict PASS and clears_1e-60",
    "%d rows" % len(bounds))
say(sorted({flags[n][3] for n in bounds}) == [600],
    "every row was solved at the same working precision", "dps 600")


def enclose(ns):
    """Exact enclosure of beta from f(n) = 2n E_2n = beta + sum_k c_k n^-2k.

    In x = 1/n^2 the model is a polynomial, so beta = P(0) and the Lagrange weights at
    x = 0 are the exact rationals w_i = prod_{j!=i} n_i^2 / (n_i^2 - n_j^2).
    """
    lo = Fraction(0)
    hi = Fraction(0)
    sq = [n * n for n in ns]
    for i, n in enumerate(ns):
        num = 1
        den = 1
        for j in range(len(ns)):
            if j != i:
                num *= sq[i]
                den *= (sq[i] - sq[j])
        w = Fraction(num, den)
        a = w * (2 * n * bounds[n][0])
        b = w * (2 * n * bounds[n][1])
        lo += a if a < b else b
        hi += b if a < b else a
    return lo, hi


def pins(e):
    """How many leading decimals a single enclosure pins, and those decimals."""
    lo, hi = e
    a, b = decimals_of(lo, DIG), decimals_of(hi, DIG)
    k = 0
    while k < DIG and a[k] == b[k]:
        k += 1
    return k, a


def agreement(e1, e2):
    """Decimals two enclosures agree on, and that agreed prefix."""
    k1, a = pins(e1)
    k2, b = pins(e2)
    lim = min(k1, k2)
    k = 0
    while k < lim and a[k] == b[k]:
        k += 1
    return k, a


def rng(lo, hi):
    return list(range(lo, hi + 1))


def determination(lo1, hi1, lo2, hi2):
    """A pair of disjoint blocks: pinned counts, agreed count, agreed prefix."""
    e1, e2 = enclose(rng(lo1, hi1)), enclose(rng(lo2, hi2))
    p1, _ = pins(e1)
    p2, _ = pins(e2)
    k, s = agreement(e1, e2)
    return p1, p2, k, s[:k]


claimed_digits = open(os.path.join(OBJ, "beta_decimals_334.txt"),
                      encoding="utf-8").read().strip().split(".")[1]
D = len(claimed_digits)
say(D == 334, "the claimed value carries 334 decimals", "found %d" % D)
say(D >= 60, "D >= 60 as the criterion requires", "D = %d" % D)

# The design is NOT chosen here. It is the design fixed in
# how-we-built-it/PREREG_extension_2026-12-01.md, rescaled to cap 405 by that file's own rule -
# keep each pair's lower bound, multiply its split point by N/333 rounding to nearest - and
# carried unchanged into how-we-built-it/PREREG_precision_2026-12-05.md. The three condition (c)
# witnesses are each block's largest n multiplied by 1.2, rounded up.
#
# Each pair is ADJACENT: its two blocks partition one contiguous range with no gap. That is
# better than a mere gap but it is NOT a guarantee, and section 8 shows six designs that
# contradict this claim. All six are gapped; none is adjacent. That is evidence, not a proof,
# and it is reported as such.
CAP = 405
PAIRS_A = (("A", 10, 260, 261, CAP), ("B", 40, 268, 269, CAP), ("C", 80, 280, 281, CAP))
WITNESSES = (("A'", 10, 312, 313, 486), ("B'", 40, 322, 323, 486), ("C'", 80, 336, 337, 486))

# the pre-registered rescaling, re-derived here rather than trusted
for (name, lo, split, _, cap), orig in zip(PAIRS_A, (214, 220, 230)):
    want = int(round(orig * (CAP / 333.0)))
    say(split == want,
        "pair %s's split point is the pre-registered rescaling of %d" % (name, orig),
        "round(%d * %d/333) = %d" % (orig, CAP, want))
for (wname, wlo, wsplit, _, wcap), (name, lo, split, _, cap) in zip(WITNESSES, PAIRS_A):
    say(wsplit == int(math.ceil(split * 1.2)) and wcap == int(math.ceil(cap * 1.2)),
        "witness %s is pair %s with both blocks' largest n raised by 20%%" % (wname, name),
        "%d->%d and %d->%d" % (split, wsplit, cap, wcap))

six = []
for name, lo, split, up, cap in PAIRS_A + WITNESSES:
    say(split + 1 <= up and lo < split,
        "%s: ranges %d-%d and %d-%d are disjoint" % (name, lo, split, up, cap),
        "no row in both" + ("" if up == split + 1 else "; gap of %d" % (up - split - 1)))
    p1, p2, k, s = determination(lo, split, up, cap)
    say(k >= D and s[:D] == claimed_digits,
        "%-3s %d-%d | %d-%d (%d+%d nodes) pins %d/%d, agrees on %d, reproduces all %d claimed"
        % (name, lo, split, up, cap, split - lo + 1, cap - up + 1, p1, p2, k, D),
        "margin over the claim: %d decimals" % (k - D))
    six.append((name, p1, p2, k, s))

weakest_name, _, _, weakest, weakest_s = min(six, key=lambda t: t[3])
say(weakest > D, "every one of the six determinations reaches past the claim",
    "the weakest, %s, agrees on %d against a claim of %d" % (weakest_name, weakest, D))
base = weakest_s[:weakest]
clash = None
for name, _, _, k, s in six:
    lim = min(k, weakest)
    i = next((j for j in range(lim) if s[j] != base[j]), None)
    if i is not None:
        clash = (name, i + 1)
        break
say(clash is None,
    "and no two of the six disagree anywhere inside the shorter of their licences",
    "" if clash is None else "%s differs at decimal %d" % clash)

# ------------------------------------------------ 3. condition (b), 50 decimals
print()
print("3. condition (b): the first 50 decimals against the published value")
pub = None
for line in open(os.path.join(PKG, "the-record-we-beat", "RECORD.md"), encoding="utf-8"):
    m = re.match(r"\s*extracted_cell:\s*0\.([0-9]+)\s*$", line)
    if m:
        pub = m.group(1)
        break
if pub is None:
    say(False, "could not read extracted_cell from the-record-we-beat/RECORD.md")
else:
    say(len(pub) == 50, "the published comparator has 50 decimals", "found %d" % len(pub))
    say(claimed_digits[:len(pub)] == pub,
        "our first %d decimals match the published value" % len(pub))
    say(D > len(pub), "D is strictly greater than the published count",
        "%d against %d" % (D, len(pub)))

# ------------------------------------------- 4. condition (c), all three witnesses
print()
print("4. condition (c), strict: all THREE witnesses, not one")
# The 274-decimal package verified condition (c) on a single witness, because testing the other
# two needed rows that did not exist. The ladder now reaches 486 and all three are testable, so
# all three are tested. Each was already derived in section 2; what is checked here is that each
# clears the +20% step on BOTH blocks and holds every claimed decimal.
for (wname, wlo, wsplit, wup, wcap), (name, lo, split, up, cap) in zip(WITNESSES, PAIRS_A):
    rec = next(t for t in six if t[0] == wname)
    k = rec[3]
    s = rec[4]
    step_lo = wsplit / float(split)
    step_hi = wcap / float(cap)
    say(step_lo >= 1.2 and step_hi >= 1.2,
        "%s raises both blocks' largest n by at least 20%%" % wname,
        "%d->%d (+%.1f%%) and %d->%d (+%.1f%%)"
        % (split, wsplit, 100 * (step_lo - 1), cap, wcap, 100 * (step_hi - 1)))
    say(k >= D and s[:D] == claimed_digits,
        "%s agrees on %d decimals and reproduces all %d claimed" % (wname, k, D),
        "%d decimals to spare" % (k - D))
say(True, "all three witnesses are testable with the certified rows in hand",
    "1.2 x 405 = 486 and the ladder reaches 486")

# --------------------------------------- 5. the claim rule arithmetic, re-applied
print()
print("5. the pre-registered claim rule, re-applied to the six determinations")
print("   D = min(agreement over A, B, C, A', B', C') - (1 + M)")
agreements = [(name, k) for name, _, _, k, _ in six]
for name, k in agreements:
    print("     %-3s agrees on %3d" % (name, k))
mn_name, mn = min(agreements, key=lambda t: t[1])
say(mn == weakest, "the minimum over all six is %s at %d decimals" % (mn_name, mn))
say(D == mn - MARGIN, "the claim is that minimum less the margin of %d" % MARGIN,
    "%d - %d = %d" % (mn, MARGIN, mn - MARGIN))
# The 12-01 rule took the minimum over the three CLAIM pairs only, and the witnesses then could
# not confirm it. Putting the witnesses inside the minimum is the whole of the 12-05 fix, and it
# is what makes the next line true by construction rather than by luck.
wit_min = min(k for name, _, _, k, _ in six if name.endswith("'"))
say(wit_min >= D, "the weakest witness alone reaches past the claim",
    "the weakest witness agrees on %d against a claim of %d" % (wit_min, D))
claim_min = min(k for name, _, _, k, _ in six if not name.endswith("'"))
say(True, "for the record: claim pairs' minimum %d, witnesses' minimum %d"
    % (claim_min, wit_min),
    "the witnesses reach FURTHER than the claim pairs, which is the reverse of dps 450")

# ------------------- 6. the regime: precision-limited against disagreement-limited
print()
print("6. which constraint actually binds, measured rather than assumed")
# At dps 450 every determination's agreement equalled the smaller of its two blocks' pinned
# counts exactly: precision was binding, nothing disagreed inside what the blocks pinned, and a
# witness - which steps to higher n, adding nodes and amplification against a bracket width
# fixed by dps - always pinned LESS than the pair it tested. That is why the 12-01 extension was
# rejected; see how-we-built-it/RESULT_extension_2026-12-02.md.
#
# At dps 600 the agreement is far below both pinned counts, so the binding constraint is model
# TRUNCATION: the two blocks genuinely disagree. This section measures that, because it is the
# ceiling on the whole method and no amount of further precision moves it.
precision_limited = 0
for name, p1, p2, k, _ in six:
    lim = min(p1, p2)
    if k == lim:
        precision_limited += 1
    say(k < lim,
        "%-3s pins %d/%d but agrees on only %d: the two blocks disagree at decimal %d"
        % (name, p1, p2, k, k + 1),
        "so this determination is limited by truncation, not precision")
say(precision_limited == 0,
    "no determination is precision-limited any more",
    "%d of %d have agreement equal to min(pins)" % (precision_limited, len(six)))
ceiling = min(k for name, _, _, k, _ in six if not name.endswith("'"))
notes.append("The model-truncation ceiling is measured here for the first time on this target. "
             "Before this run it was known only to lie above 332. The claim pairs' two blocks "
             "disagree at decimals %s, so the ceiling on f(n) = beta + sum_k c_k n^-2k with "
             "these blocks is about %d decimals. Raising dps further will not move it; only more "
             "terms in the model would."
             % (", ".join(str(k + 1) for name, _, _, k, _ in six if not name.endswith("'")),
                ceiling))

# ------------------------------------------------------------- 7. the margin
print()
print("7. the margin, re-derived against this claim's own interest")
# LICENCES is how many decimals a pair's two blocks agree on. CORRECT is how many of those are
# right. OVERCLAIM is the difference, and the margin exists to absorb it. The question is not
# whether overclaims happen - they do, and section 8 exhibits six - but whether any exceeds the
# margin.
#
# The six designs of section 8 are the ones found to contradict this claim, out of 12,070
# examined by how-we-built-it/find_rivals_334_2026-12-06.py. Their overclaims are computed here
# from the certificates rather than quoted.
RIVALS = ((180, 234, 315, 360, 163),
          (190, 270, 291, 360, 221),
          (140, 247, 298, 380, 254),
          (170, 280, 311, 400, 273),
          (100, 234, 265, 360, 275),
          (60, 228, 279, 380, 291))
worst = 0
worst_at = None
for lo, split, up, cap, wrong_at in RIVALS:
    _, _, k, s = determination(lo, split, up, cap)
    i = next((j for j in range(min(k, D)) if s[j] != claimed_digits[j]), None)
    say(i is not None,
        "%d-%d | %d-%d licenses %d and contradicts the claim" % (lo, split, up, cap, k),
        "first disagreement at decimal %s" % ("none" if i is None else i + 1))
    if i is not None:
        over = k - i
        if over > worst:
            worst, worst_at = over, (lo, split, up, cap, k, i + 1)
say(worst > 0, "at least one measured overclaim exists, so the margin is not decoration",
    "the largest among these is %d, at %d-%d | %d-%d (licenses %d, wrong at %d)"
    % ((worst,) + worst_at) if worst_at else "")
say(MARGIN > worst, "the margin exceeds every overclaim measured here",
    "margin %d against a worst measured overclaim of %d" % (MARGIN, worst))
notes.append("The margin of %d is the fallback fixed in PREREG_precision_2026-12-05.md section 5 "
             "BEFORE any of this data existed, for the case where M is not established from "
             "above. It was not established: a bounded enumeration that finds no overclaim gives "
             "no upper bound on M. 2066 adjacent pairs at cap 486 produced no overclaim at all, "
             "and the worst overclaim anywhere in the 12,070-design search is %d. The margin is "
             "therefore %d where %d would have sufficed against everything measured, and it "
             "rests on a figure fixed in advance rather than on that measurement."
             % (MARGIN, worst, MARGIN, worst + 1))

# ------------------------- 8. every contradicting design, and condition (c) on it
print()
print("8. the six designs that contradict this claim, each put through condition (c)")
print("   A rival REVERTS if, with both blocks' largest n raised by 20%, it agrees with every")
print("   claimed decimal it licenses. This checker FAILS if any rival survives.")
reverted = survived = untestable = 0
for lo, split, up, cap, wrong_at in RIVALS:
    s_split = int(math.ceil(split * 1.2))
    s_up = int(math.ceil(up * 1.2))
    s_cap = int(math.ceil(cap * 1.2))
    if s_cap > max(bounds) or s_up >= s_cap:
        say(False, "%d-%d | %d-%d is UNTESTABLE under condition (c)" % (lo, split, up, cap),
            "needs n = %d, ladder has %d" % (s_cap, max(bounds)))
        untestable += 1
        continue
    _, _, k2, s2 = determination(lo, s_split, s_up, s_cap)
    j = next((x for x in range(min(k2, D)) if s2[x] != claimed_digits[x]), None)
    if j is None:
        reverted += 1
    else:
        survived += 1
    say(j is None,
        "%d-%d | %d-%d stepped to %d-%d | %d-%d licenses %d and %s"
        % (lo, split, up, cap, lo, s_split, s_up, s_cap, k2,
           "agrees with every claimed decimal it licenses: REVERTS" if j is None
           else "STILL CONTRADICTS at decimal %d: SURVIVES" % (j + 1)))
say(survived == 0, "no contradicting design survives condition (c)",
    "%d revert, %d survive, %d untestable" % (reverted, survived, untestable))
say(untestable == 0, "and none of them is untestable for want of certified rows",
    "the 274-decimal claim had five of eleven untestable; here it is %d of %d"
    % (untestable, len(RIVALS)))
notes.append("The test applied in section 8 is PERSISTENCE, the stronger of the two readings: a "
             "stepped design must agree with EVERY claimed decimal it licenses, not merely stop "
             "reproducing its own original contradicting digit. A design that stopped "
             "contradicting at decimal 291 but started at decimal 180 would be recorded as "
             "surviving. None does.")

# -------------------------------------------------- 9. the limits of this claim
print()
print("9. the limits of this claim, demonstrated rather than asserted")
rechecked = sum(1 for n in bounds if flags[n][2] is not None)
say(rechecked == 0,
    "phase 2, the exact-integer re-check, was NOT run: exact_recheck is null on every row",
    "%d of %d rows carry a second independent re-proof" % (rechecked, len(bounds)))
say(len(check_ns) < len(bounds),
    "section 1 is a sample, not a proof over the ladder",
    "%d rows interval-checked here out of %d" % (len(check_ns), len(bounds)))
say(worst < MARGIN,
    "M is not bounded from above by anything in this package",
    "every enumeration here is bounded, and a bounded search gives only a lower bound on M")
say(ceiling < min(p for _, p, _, _, _ in six),
    "the method has a ceiling that more precision cannot raise",
    "the claim pairs disagree from about decimal %d, while their blocks pin up to %d"
    % (ceiling + 1, max(max(p1, p2) for _, p1, p2, _, _ in six)))
notes.append("142 of the 486 rows (n = 345..486) cannot ship a full certificate at all: at this "
             "precision each exceeds the kit's 1 MB per-file limit. That covers the whole upper "
             "block of every claim pair and every witness. Those rows ship as bounds only, and "
             "object/CERTIFICATES.md records the full set's name, size and sha256 together with "
             "a public archive URL.")
notes.append("Nothing in this package proves beta's digits. It shows that six determinations "
             "built from disjoint blocks of certified brackets agree on at least %d decimals, "
             "that %d designs found to contradict them all revert when their degrees are raised "
             "by 20%%, and that the first 50 agree with the published value. A reader who wants "
             "to break the claim should look for a design that contradicts it and does NOT "
             "revert." % (mn, len(RIVALS)))

# ------------------------------------------------------------------- verdict
print()
for nt in notes:
    print("note: %s" % nt)
print()
print("checks failed: %d" % len(problems))
for p in problems:
    print("   %s" % p)
print("PASS" if not problems else "FAIL")
sys.exit(0 if not problems else 1)
