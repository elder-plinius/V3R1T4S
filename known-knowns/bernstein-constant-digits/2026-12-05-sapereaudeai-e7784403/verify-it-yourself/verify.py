"""Standalone checker for the claim: 274 decimals of Bernstein's constant.

    python3 verify-it-yourself/verify.py          (run from the package folder)

Python standard library only - no numpy, no mpmath, no flint.

What it checks, in order:

  0  object integrity: every object/ file matches SHA256SUMS.
  1  the de la Vallee Poussin bracket of each full sample certificate, both bounds, from
     the definition. This is a SAMPLE of 12 rows out of 400 and is labelled as such.
  2  the 274 claimed decimals, re-derived in EXACT rational arithmetic from
     object/certs_bounds_1-400_dps450.jsonl over two DISJOINT node blocks (condition a).
  3  condition (b): the first 50 decimals against the published value recorded in
     the-record-we-beat/RECORD.md.
  4  condition (c): the determination with n <= 400 reproduces all 274 decimals.
  5  the design-provenance evidence, including three designs that CONTRADICT this claim.
  6  enclosure width is not accuracy, measured both ways.
  7  the limits of the method: a gapped design that overclaims and contradicts.
  8  the margin, re-derived against the claim's own interest.
  9  what condition (c) does to a contradicting design, and the boundary of that argument.
 10  every adjacent design that licenses EXACTLY as many decimals as this claim and
     disagrees with it. There are eleven. Six are removed by condition (c) and five
     cannot be tested by it at all.

The last line printed is PASS or FAIL.

What changed in this file after its results were first seen, and why
--------------------------------------------------------------------
This file was revised on 2026-12-04, after the 2026-12-03 staging of this package had been
built and run. The claim, the object and every digit are unchanged; what changed is this
file, and all four changes run AGAINST the claim or correct a figure that flattered it:

  - Three lines of this docstring said the claim was 247 decimals, the figure this target
    carried before, while the code below asserted 274 and the package claimed 274. Prose
    only: the three lines above are the correction.
  - A comment in section 2 and a note in section 5 said the exhaustive enumeration found
    935 adjacent pairs contradicting "these digits". 935 is the count against the
    superseded 276-decimal string. Against the 274 decimals claimed here the count is
    907, which is the figure now used. Prose only.
  - Section 9 said condition (c) cannot be tested on designs that "already reach n = 400".
    The real boundary is a largest n above 333, because 333 * 1.2 = 399.6 rounds up to the
    certified row 400 while 334 * 1.2 = 400.8 rounds up to 401, which does not exist here.
    The old wording was true of the two particular pairs named there and wrong as a rule,
    and it understated how many designs escape the test. Prose, plus two arithmetic
    assertions that need no certificates.
  - Section 10 is new. It measures the eleven adjacent designs that license exactly 274 and
    contradict the claim - the designs that satisfy condition (a) at exactly the claimed
    length and disagree - and it FAILS this checker if any of them survives condition (c).
    An earlier draft of this package did not measure them at all, and a reader who wants to
    break the claim should start there.
  - One line of section 9 changed from printing `" and ".join(... for _, n in needs)` to
    doing the same over `sorted(set(...))`, because both designs there need the same row and
    the line printed "to n = 480 and 480". Cosmetic, and listed because it is a code change
    outside section 10 and the sentence below would otherwise be false.

Everything else in this file is byte-identical to the 2026-12-03 staging, which was never
submitted, published or sent anywhere. A reader who wants to confirm that the first two
changes moved no code can diff the two files, or parse both and compare, since that prose
lives in a module docstring and in comments.

Two different kinds of arithmetic are used, on purpose
------------------------------------------------------
Section 2 is **exact rational** arithmetic (`fractions`). It is the claim itself, it is
cheap, and nothing about it is approximate.

Section 1 uses **rigorous interval arithmetic** built on `decimal` with directed rounding
(ROUND_FLOOR for every lower end, ROUND_CEILING for every upper end), evaluating the
Chebyshev series by Clenshaw's recurrence. It is rigorous - every reported bound encloses
the true value - but it is not exact, and the reason is measured rather than assumed:
exact rational evaluation at these inputs needs intermediate integers of about 119,000
digits per evaluation, and in pure Python that takes roughly 20 minutes for six rows,
which cannot fit the 15-minute budget the kit allows a package checker. Interval
arithmetic in `decimal` is C-accelerated and gives the same guarantee. Where a bound
cannot be certified at this precision the check reports INCONCLUSIVE rather than passing.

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
"""
import hashlib
import json
import os
import re
import sys
from decimal import (Context, Decimal, getcontext, ROUND_CEILING, ROUND_FLOOR)
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
OBJ = os.path.join(PKG, "object")

PREC = 900
CLO = Context(prec=PREC, rounding=ROUND_FLOOR, Emin=-99999999, Emax=99999999)
CHI = Context(prec=PREC, rounding=ROUND_CEILING, Emin=-99999999, Emax=99999999)

# Any Decimal operation written with a plain operator - abs(), unary minus, * - uses the
# THREAD-DEFAULT context, whose precision is 28 digits, not the contexts above. That
# silently truncates a 447-digit value to 28 digits and rounds it, which here moved values
# across the bracket endpoints and produced false failures. Everything below either uses
# CLO/CHI explicitly or uses the context-free copy_abs(); the default context is widened
# too, so that an operation overlooked in future degrades precision rather than wrecking it.
getcontext().prec = PREC
getcontext().Emin = -99999999
getcontext().Emax = 99999999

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
    b1 = Iv(ZERO)          # b_{k+1}
    b2 = Iv(ZERO)          # b_{k+2}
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
print("1. de la Vallee Poussin brackets of the sample certificates (a SAMPLE of 12/400)")
sample_dir = os.path.join(OBJ, "certs_full_sample")
files = sorted(f for f in os.listdir(sample_dir) if f.endswith(".json"))
rows_ok = 0
inconclusive = []

for fname in files:
    rec = json.load(open(os.path.join(sample_dir, fname), encoding="utf-8"))
    n = int(rec["n"])
    co = rec["coefficients"]
    pts = rec["points"]
    Lf = man_exp_frac(rec["L_man_exp"])
    Uf = man_exp_frac(rec["U_man_exp"])
    # one-sided rigorous bounds: L_dn <= L and U_up >= U, so comparing against them
    # is conservative in the direction that matters for each test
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

    def g_and_gp(s_iv):
        """g(s) = p(s^2) - s and g'(s) = 2s p'(s^2) - 1, as enclosing intervals."""
        t = s_iv * s_iv
        x = two * t - one                      # x = 2t - 1
        p, dpdx = clenshaw(C, x)
        g = p - s_iv
        gp = two * s_iv * (two * dpdx) - one   # dp/dt = 2 dp/dx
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
    for i, g in enumerate(gvals):
        if g.straddles_zero():
            alt_ok = False                     # sign not certified at this precision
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
        inconclusive.append(n)
    detail = "" if ok else ("lower=%s descartes=%s order=%s roots=%s upper=%s"
                            % (lower_ok, count_ok, order_ok, roots_ok, upper_ok))
    say(ok, "n=%-4d both bounds certified from the definition" % n, detail)

say(rows_ok == len(files), "sample rows certified",
    "%d of %d%s" % (rows_ok, len(files),
                    "" if not inconclusive else "; not certified: %s" % inconclusive))
notes.append("Section 1 is a SAMPLE of %d rows out of 400 - the target bank's prescribed "
             "10-row method plus the two exactly-known anchor rows. It is not a proof that "
             "all 400 rows hold; panel/reproduce.md records a reviewer doing all 400."
             % len(files))
notes.append("Section 1 is rigorous but not exact: every bound is rounded outward, so a "
             "pass is sound, and a bound that cannot be resolved at %d digits is reported "
             "as not certified rather than passed." % PREC)

# ------------------------------------------- 2. re-derive the claimed decimals
print()
print("2. the claimed decimals, re-derived in exact rational arithmetic")
bounds = {}
with open(os.path.join(OBJ, "certs_bounds_1-400_dps450.jsonl"), encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)
        bounds[int(r["n"])] = (man_exp_frac(r["L_man_exp"]),
                               man_exp_frac(r["U_man_exp"]))
say(len(bounds) == 400, "bounds file holds 400 rows",
    "n=%d..%d" % (min(bounds), max(bounds)))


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


def agreement(e1, e2, cap=400):
    out = []
    for lo, hi in (e1, e2):
        a, b = decimals_of(lo, cap), decimals_of(hi, cap)
        k = 0
        while k < cap and a[k] == b[k]:
            k += 1
        out.append((k, a))
    lim = min(out[0][0], out[1][0])
    k = 0
    while k < lim and out[0][1][k] == out[1][1][k]:
        k += 1
    return k, out[0][1]


def rng(lo, hi):
    return list(range(lo, hi + 1))


def split_half(lo, hi):
    """The SUPERSEDED design: the parity classes of n in [lo, hi].

    Kept because the claim's figure originated here and because section 6 measures why it is
    no longer offered for condition (a).
    """
    odd = [n for n in range(lo, hi + 1) if n % 2]
    even = [n for n in range(lo, hi + 1) if n % 2 == 0]
    k = min(len(odd), len(even))
    return odd[:k], even[:k]


claimed_digits = open(os.path.join(OBJ, "beta_decimals_274.txt"),
                      encoding="utf-8").read().strip().split(".")[1]
D = len(claimed_digits)
say(D == 274, "the claimed value carries 274 decimals", "found %d" % D)
say(D >= 60, "D >= 60 as the criterion requires", "D = %d" % D)

# Condition (a) rests on pairs of disjoint ranges of n - the criterion's own first example.
#
# Each pair here is ADJACENT: its two blocks partition one contiguous range, with no gap. That
# is better than a mere gap, but it is NOT a guarantee, and two earlier versions of this file
# claimed more for it than is true. One asserted that blocks covering different n "do not share
# a model-truncation error"; another called adjacency "the class that held up in testing" on the
# strength of a 509-pair sample. An exhaustive enumeration of 1,126,409 adjacent pairs found
# 2,454 that overclaim and 907 that contradict these digits, so both statements are withdrawn.
# (An earlier version of this comment gave that second count as 935. 935 is the count against
# the superseded 276-decimal string; against the 274 claimed here it is 907. The overclaim count
# is a reviewer's; a second reviewer counting the 27 pairs that license past the reference
# differently got 2,481, and the contradiction count is unaffected by that choice.)
# Section 7 demonstrates a gapped pair that contradicts the claim, section 8 demonstrates
# ADJACENT pairs that do, including one that licenses as much as our weakest pair, and section
# 10 measures every adjacent pair that licenses exactly as much as the claim and contradicts it.
#
# Three adjacent pairs are checked; each licenses MORE than is claimed, and that margin - not
# any property of the method - is where the claim's extra decimals come from.
PAIRS_A = [((10, 214), (215, 333)), ((40, 220), (221, 333)), ((80, 230), (231, 333))]
licensed = []
for A, B in PAIRS_A:
    say(not (set(rng(*A)) & set(rng(*B))) and B[0] == A[1] + 1,
        "ranges %d-%d and %d-%d are disjoint AND adjacent" % (A[0], A[1], B[0], B[1]),
        "no row in both, and no gap between them")
    a, s = agreement(enclose(rng(*A)), enclose(rng(*B)))
    say(a >= D and s[:D] == claimed_digits,
        "%d-%d | %d-%d (%d+%d nodes) licenses %d decimals and reproduces all %d claimed"
        % (A[0], A[1], B[0], B[1], A[1] - A[0] + 1, B[1] - B[0] + 1, a, D),
        "margin over the claim: %d decimals" % (a - D))
    licensed.append((a, s))

weakest = min(a for a, _ in licensed)
say(weakest > D, "every pair offered for condition (a) reaches past the claim",
    "the weakest licenses %d against a claim of %d" % (weakest, D))
base = licensed[0][1][:weakest]
say(all(s[:weakest] == base for _, s in licensed),
    "and the three pairs agree with each other on all %d decimals of the weakest" % weakest)
digits333 = base

# ------------------------------------------------ 3. condition (b), 50 decimals
print()
print("3. condition (b): the first 50 decimals against the published value")
pub = None
for line in open(os.path.join(PKG, "the-record-we-beat", "RECORD.md"),
                 encoding="utf-8"):
    m = re.match(r"\s*extracted_cell:\s*0\.([0-9]+)\s*$", line)
    if m:
        pub = m.group(1)
        break
if pub is None:
    say(False, "could not read extracted_cell from the-record-we-beat/RECORD.md")
else:
    say(len(pub) == 50, "the published comparator has 50 decimals",
        "found %d" % len(pub))
    say(claimed_digits[:len(pub)] == pub,
        "our first %d decimals match the published value" % len(pub))
    say(D > len(pub), "D is strictly greater than the published count",
        "%d against %d" % (D, len(pub)))

# ------------------------------------------- 4. condition (c), +20% in n_max
print()
print("4. condition (c): the STRICT reading - every block's own largest n raised by >= 20%")
# 333 * 1.2 = 399.6, so 400 is the smallest cap the certified set allows that clears +20%.
# The strict reading raises the largest n of BOTH blocks, not just the larger of the two. One
# witness is verified here; the other two are in the output of
# how-we-built-it/extrapolate_disjoint_2026-12-01.py and in CLAIM.md.
WIT = ((80, 276), (277, 400))
wa, wb = WIT
say(wa[1] / 230.0 >= 1.2 and wb[1] / 333.0 >= 1.2,
    "both blocks' largest n rise by at least 20%",
    "230->%d (+%.1f%%) and 333->%d (+%.1f%%)"
    % (wa[1], 100 * (wa[1] / 230.0 - 1), wb[1], 100 * (wb[1] / 333.0 - 1)))
agree400, digits400 = agreement(enclose(rng(*wa)), enclose(rng(*wb)))
say(agree400 >= D and digits400[:D] == claimed_digits,
    "%d-%d | %d-%d (%d+%d nodes) licenses %d decimals and reproduces all %d claimed"
    % (wa[0], wa[1], wb[0], wb[1], wa[1] - wa[0] + 1, wb[1] - wb[0] + 1, agree400, D),
    "the raised determination holds the claim with %d decimals to spare" % (agree400 - D))
notes.append("Condition (c) is verified here on one of the three witnesses in CLAIM.md, the "
             "cheapest to compute. The three license 326, 328 and 334 decimals of their own; "
             "only the first %d are claimed, because testing +20%% on them in turn would need "
             "certified rows beyond n=480, which do not exist here." % D)

# -------------------------------- 5. the design-provenance evidence, re-checked
print()
print("5. the design-provenance evidence of DESIGN_PROVENANCE.md, re-checked here")
print("   This claim's figure was reached by a design chosen after the counts were known, and")
print("   earlier drafts defended it with seven arguments that were then refuted. These are")
print("   the checks that replaced them, including the evidence against this claim.")

ag_c, dg_c = agreement(enclose(rng(96, 214)), enclose(rng(215, 333)))
say(ag_c == 247, "the pre-registered contiguous halves 96-214 | 215-333 license 247 decimals",
    "they license %d" % ag_c)
say(dg_c[:ag_c] == claimed_digits[:ag_c],
    "and all %d are a prefix of this claim, not in conflict with it" % ag_c)

# The split-half pair the figure 276 came from, and which is NO LONGER offered for (a).
oddA, evenA = split_half(96, 333)
ag_p, dg_p = agreement(enclose(oddA), enclose(evenA))
say(ag_p >= D and dg_p[:D] == claimed_digits,
    "the superseded split-half pair of [96,333] licenses %d and reproduces all %d claimed" % (ag_p, D),
    "%d+%d nodes - this is where the figure 276 came from, before the margin was corrected"
    % (len(oddA), len(evenA)))

# A split-half pair with ample nodes that CONTRADICTS the claim. This is the reason the claim
# no longer rests on a split-half pair, and it is evidence against us.
badA, badB = split_half(114, 333)
ag_b, dg_b = agreement(enclose(badA), enclose(badB))
clash = next((i + 1 for i in range(min(ag_b, D)) if dg_b[i] != claimed_digits[i]), None)
say(clash is not None,
    "a split-half pair of [114,333] with %d nodes per block CONTRADICTS this claim" % len(badA),
    "it licenses %d decimals and first disagrees at decimal %s - so a split-half pair can be "
    "wrong inside its own licensed prefix even with ample nodes" % (ag_b, clash))
notes.append("Evidence against this claim, kept in: a split-half pair of [114,333] with %d "
             "nodes per block licenses %d decimals and contradicts the claim at decimal %s. "
             "Two more do the same ([122,333] at 263, [130,333] at 258). That is why condition "
             "(a) here rests on ADJACENT pairs of disjoint n-ranges, which overclaim at a far "
             "lower RATE - 2,454 of 1,126,409 enumerated pairs, 0.22%% - but are not clean: 907 "
             "of them contradict these digits, and the highest licence among those 907 is 274, "
             "exactly the claimed length. An earlier version of this note claimed '0 of 509' and "
             "is withdrawn, and a later one gave the count as 935, which is the count against "
             "the superseded 276-decimal string. See sections 7, 8 and 10."
             % (len(badA), ag_b, clash))

# The surveyed design that reached one decimal further than this claim, and was wrong there.
m4A = [n for n in range(96, 334) if n % 4 in (0, 3)]
m4B = [n for n in range(96, 334) if n % 4 in (1, 2)]
ag_m, dg_m = agreement(enclose(m4A), enclose(m4B))
say(ag_m == 277, "the mod-4 split licenses 277 decimals, three more than this claim",
    "it licenses %d against a claim of %d" % (ag_m, D))
say(dg_m[:D] == claimed_digits, "its first %d decimals agree with this claim" % D)
# Its 277th decimal is the wrong one, NOT its (D+1)th: at D = 274 mod-4 is still correct. The
# index is therefore pinned to the absolute decimal 277 rather than to D, which is the kind of
# off-by-D slip that reducing the claim from 276 to 274 would otherwise have hidden.
say(ag_m >= 277 and dg_m[276] != digits400[276],
    "but its decimal 277 is contradicted by the raised determination of section 4",
    "mod-4 gives '%s' there, the raised determination gives '%s' - so a design can license "
    "three decimals past this claim and be wrong at the furthest one"
    % (dg_m[276], digits400[276]))

# ---------------- 6. enclosure width is not accuracy, measured both ways
print()
print("6. two things an earlier draft of this package asserted, measured here instead")

ref_n, ref_d = agreement(enclose(rng(97, 248)), enclose(rng(249, 400)))
say(ref_n > D, "the reference (disjoint ranges 97-248 | 249-400) reaches past the claim",
    "it reaches %d decimals" % ref_n)
say(ref_d[:D] == claimed_digits, "and agrees with all %d claimed decimals" % D)


def accuracy(ns):
    """(decimals this block alone gets right against the reference, decimals it pins).

    The pin count is taken over a window wider than the reference, or it would be clipped to
    the reference's length and would understate exactly the gap this is here to measure.
    Accuracy itself can only be measured as far as the reference reaches.
    """
    lo, hi = enclose(ns)
    W = 420
    a, b = decimals_of(lo, W), decimals_of(hi, W)
    p = next((i for i in range(W) if a[i] != b[i]), W)
    k = 0
    lim = min(p, ref_n)
    while k < lim and a[k] == ref_d[k]:
        k += 1
    return k, p


accO, pinO = accuracy(oddA)
accH, pinH = accuracy(rng(215, 333))
# Accuracy can only be measured as far as the reference reaches, so a value equal to the
# reference's own length is a lower bound and is printed as such.
def acc_str(k):
    return (">=%d" % k) if k >= ref_n else "%d" % k


say(pinO > pinH and accO < accH,
    "enclosure width does not measure accuracy - it runs the OTHER WAY here",
    "a split-half block pins %d and is correct to %s; the contiguous high block pins %d and is "
    "correct to %s. The draft that inferred quality from the enclosure had it backwards"
    % (pinO, acc_str(accO), pinH, acc_str(accH)))
notes.append("Enclosure width is used nowhere in this claim to set D. It is reported, not "
             "relied on. (An earlier version of this file stated that as a 'check' whose "
             "condition was vacuously true; it is a statement, so it is stated.)")
accB, _ = accuracy(badA)
say(ag_b > accB,
    "and the [114,333] pair of section 5 licenses more than it gets right",
    "licenses %d, correct to %d: overclaim of %d decimal(s)" % (ag_b, accB, ag_b - accB))

# -------- 7. the limits of this claim's own method, demonstrated not asserted
print()
print("7. two more statements earlier drafts got wrong, re-derived here as corrections")

# (i) Disjointness alone is NOT sufficient. A disjoint pair with a GAP between its blocks can
# overclaim and even contradict the claim. This is evidence against the claim, kept in.
gapA, gapB = rng(100, 228), rng(239, 333)
ag_g, dg_g = agreement(enclose(gapA), enclose(gapB))
acc_g, _ = accuracy(gapA)
clash_g = next((i + 1 for i in range(min(ag_g, D)) if dg_g[i] != claimed_digits[i]), None)
say(clash_g is not None and ag_g > acc_g,
    "a GAPPED disjoint pair 100-228 | 239-333 overclaims AND contradicts this claim",
    "licenses %d, correct to %d, first disagrees at decimal %s - INSIDE this claim's prefix. So "
    "disjointness alone is not the safe property. Adjacency is better but is not safe either: "
    "see section 8. All three condition (a) pairs are adjacent, and the margin does the rest"
    % (ag_g, acc_g, clash_g))
notes.append("Evidence against the method, kept in: the gapped disjoint pair 100-228 | 239-333 "
             "licenses %d decimals, is correct to %d, and contradicts the claim at decimal %s - "
             "which is INSIDE the claimed prefix. Disjointness is not sufficient, and neither is "
             "adjacency; see section 8. The claim's 5-decimal margin is 1 + M where M = 4 is the "
             "largest overclaim measured in an exhaustive enumeration. An earlier version of "
             "this note said the margin was 3 because 'the worst overclaim found among disjoint "
             "pairs is 2'; that was false, and correcting it is why this claim is 274 and not "
             "276." % (ag_g, acc_g, clash_g))

# (ii) The best adjacent pair confined to n >= 96 at this cap. An earlier draft reported 269,
# from a search that stepped the split by ten and so missed the maximum; the exhaustive sweep
# over every split is in DESIGN_PROVENANCE.md and is NOT repeated here, because it costs about
# 200 large extrapolations and would take hours. The single best split it found is checked:
best_lic, best_dig = agreement(enclose(rng(96, 232)), enclose(rng(233, 333)))
say(best_lic >= D and best_dig[:D] == claimed_digits,
    "this claim needs NO row below n = 96, contrary to an earlier draft",
    "the best adjacent pair confined to n >= 96 at the cap n <= 333 is 96-232 | 233-333, which "
    "licenses %d and reproduces all %d claimed decimals. Earlier drafts said reaching the claim "
    "required rows below 96, and before that reported this pair as 269 from a search that "
    "stepped the split by ten and missed the maximum. Both are withdrawn. The three pairs "
    "offered do reach lower, because they license more"
    % (best_lic, D))

# -------- 8. the margin, re-derived against this claim's own interest
print()
print("8. why the claim stops at 274 and not at 276 - the margin, measured")
print("   Earlier drafts held a 3-decimal margin and justified it by 'the worst overclaim found")
print("   among disjoint pairs is 2'. Both named pairs below refute that, and both would have")
print("   been admitted by the old margin. This is the evidence that reduced the claim.")


def overclaim_of(ns_a, ns_b, label, gapped=False):
    lic, dig = agreement(enclose(ns_a), enclose(ns_b))
    # A reference of length ref_n cannot score more than ref_n decimals of anything, so a pair
    # licensing past it would have its accuracy CLIPPED and its overclaim inflated by the
    # clipping. Both pairs below license less than the reference, so the figures are real; the
    # check is here because measuring an overclaim against too short a reference is the mistake
    # that was made while repairing DESIGN_PROVENANCE.md section 2, and it would silently
    # inflate M - and so inflate the margin - if anyone added a higher-licensing pair here.
    say(lic <= ref_n,
        "%s licenses %d, which the %d-decimal reference is long enough to score"
        % (label, lic, ref_n),
        "if this ever fails, the overclaim below is an artefact of the reference's length and "
        "not a measurement of the pair; DESIGN_PROVENANCE.md section 2 gives the 334-decimal "
        "determination to use instead")
    k = 0
    lim = min(lic, ref_n)
    while k < lim and dig[k] == ref_d[k]:
        k += 1
    clash_at = next((i + 1 for i in range(lim) if dig[i] != ref_d[i]), None)
    say(lic > 276 and clash_at is not None and clash_at <= 276,
        "%s (%s) licenses %d, is correct to %d, and is WRONG at decimal %s"
        % (label, "gapped" if gapped else "adjacent", lic, k, clash_at),
        "overclaim of %d decimal(s) - more than the 2 an earlier draft called the worst case"
        % (lic - k))
    return lic, k, clash_at


# Adjacent, licensing two past 276, and wrong at 276 itself.
oc1 = overclaim_of(rng(75, 222), rng(223, 324), "75-222 | 223-324")
# Gapped, licensing 279 - exactly as much as this claim's WEAKEST condition (a) pair - and
# wrong at 276. This is the pair that sets M = 4.
oc2 = overclaim_of(rng(118, 245), rng(293, 385), "118-245 | 293-385", gapped=True)

worst_oc = max(oc1[0] - oc1[1], oc2[0] - oc2[1])
say(worst_oc >= 4,
    "the largest overclaim measured here is %d, so the margin 1 + M is at least %d"
    % (worst_oc, worst_oc + 1),
    "the weakest condition (a) pair licenses %d, so D = %d - %d = %d"
    % (weakest, weakest, worst_oc + 1, weakest - worst_oc - 1))
say(weakest - worst_oc - 1 == D,
    "and that is exactly the claimed D",
    "%d - %d = %d = D" % (weakest, worst_oc + 1, weakest - worst_oc - 1))
say(oc2[0] >= weakest,
    "a pair licensing as much as our weakest pair is wrong at decimal 276",
    "118-245 | 293-385 licenses %d, the same as 80-230 | 231-333, and is wrong at 276. That is "
    "why decimal 276 is not claimed even though the pairs offered here reach it"
    % oc2[0])
notes.append("The margin is the whole basis of the extra decimals, so it is re-derived here "
             "rather than asserted: two pairs that license past 276 are wrong at or before it, "
             "the largest overclaim is %d, and 279 - (1 + %d) = %d is the claim. A reader who "
             "wants the figure the old 3-decimal margin would have given should note that it "
             "would have admitted both of these pairs."
             % (worst_oc, worst_oc, weakest - worst_oc - 1))

# -------- 9. condition (c) as the filter, and the limit of that argument
print()
print("9. what happens to a CONTRADICTING design under condition (c), and where that stops")
print("   Section 7 found a determination that contradicts this claim. The question the claim")
print("   stands or falls on is whether any design can satisfy condition (a) AND condition (c)")
print("   and still contradict it. That is tested here on the one contradicting design named in")
print("   this package that the certified set is long enough to step - and the two it is not.")


def step20(a, b):
    """The claim's own condition (c) step: raise each block's OWN largest n by 20%, rounding
    up, and leave the lowest n of the design alone. An adjacent pair stays adjacent; a gapped
    pair has its gap scaled too, so the blocks stay disjoint."""
    adjacent = b[0] == a[1] + 1
    a2 = (a[0], -(-a[1] * 6 // 5))
    b2 = ((a2[1] + 1) if adjacent else -(-b[0] * 6 // 5), -(-b[1] * 6 // 5))
    return a2, b2


# The rule is worth nothing unless it reproduces the claim's OWN three condition (c) witnesses.
WITNESS_RULE = [((10, 214), (215, 333), (10, 257), (258, 400)),
                ((40, 220), (221, 333), (40, 264), (265, 400)),
                ((80, 230), (231, 333), (80, 276), (277, 400))]
say(all(step20(a, b) == (wa, wb) for a, b, wa, wb in WITNESS_RULE),
    "the +20% step used below is the claim's own rule, not one invented for this check",
    "applied to the three condition (a) pairs it reproduces exactly the three condition (c) "
    "witnesses documented in section 4 - 10-257 | 258-400, 40-264 | 265-400 and "
    "80-276 | 277-400 - so the same rule is being used for and against the claim")

step_a, step_b = step20((100, 228), (239, 333))
lic9, dig9 = agreement(enclose(rng(*step_a)), enclose(rng(*step_b)))
say(lic9 >= D and dig9[:D] == claimed_digits,
    "the contradicting pair 100-228 | 239-333 REVERTS under the +20% step",
    "stepped to %d-%d | %d-%d it licenses %d and agrees with every one of the %d claimed "
    "decimals, decimal 266 included - the decimal at which the unstepped pair was wrong. So "
    "that design contradicts the claim only while condition (c) is not applied to it"
    % (step_a[0], step_a[1], step_b[0], step_b[1], lic9, D))

top_n = max(bounds)

# Where the test stops, stated as arithmetic rather than as a figure to be trusted. An earlier
# version of this section said condition (c) cannot be tested on designs that "already reach
# n = 400". That was true of the two pairs below, whose second block ends at 400, and wrong as a
# rule: the boundary is a largest n above 333, which is 67 rows lower, so far more designs escape
# the test than that wording implied.
say(-(-333 * 6 // 5) == 400 and 400 <= top_n,
    "a design whose largest n is 333 CAN be stepped",
    "333 * 1.2 = 399.6, which rounds up to 400, and the ladder reaches %d" % top_n)
say(-(-334 * 6 // 5) == 401 and 401 > top_n,
    "a design whose largest n is 334 CANNOT",
    "334 * 1.2 = 400.8, which rounds up to 401, and the ladder stops at %d. So the boundary of "
    "condition (c) is a largest n of 333, not of 400" % top_n)

HARD = [("215-313 | 314-400", (215, 313), (314, 400)),
        ("9-207 | 311-400", (9, 207), (311, 400))]
needs = []
for label, a, b in HARD:
    a2, b2 = step20(a, b)
    needs.append((label, max(a2[1], b2[1])))
say(all(n > top_n for _, n in needs),
    "and condition (c) CANNOT be tested on the other two contradicting pairs named here",
    "%s have a largest n above 333, so stepping them needs certified rows to n = %s while the "
    "ladder stops at %d. For those two designs condition (c) is UNTESTED, not passed. This "
    "package does not claim otherwise, and a reader weighing the argument above should weigh "
    "this with it"
    % (" and ".join(l for l, _ in needs),
       " and ".join(str(n) for n in sorted(set(n for _, n in needs))), top_n))
notes.append("Condition (c) is the filter that removes the contradicting design this checker "
             "can step: 100-228 | 239-333 is wrong at decimal 266 and its +20%% version "
             "reproduces all %d claimed decimals. The limit is equally real - a design whose "
             "largest n is above 333 cannot be stepped at all, because the rows that step would "
             "need do not exist, so for those designs condition (c) is untested rather than "
             "passed. Over the whole 1,126,409-pair enumeration a reviewer measured 283 of the "
             "907 contradicting pairs - 31%% - as untestable for exactly that reason, and all "
             "624 that can be stepped revert. Section 10 measures the eleven that matter most."
             % D)

# -------- 10. every adjacent design that licenses EXACTLY D and contradicts the claim
print()
print("10. the designs that satisfy condition (a) at exactly %d decimals and DISAGREE" % D)
print("    Condition (a) is satisfied by any pair of disjoint blocks whose determinations agree")
print("    on at least %d decimals, so the question the claim turns on is not whether SOME" % D)
print("    design agrees - section 2 offers three - but whether a design that satisfies (a) at")
print("    exactly %d disagrees. Eleven do. They are the highest-licensing contradicting" % D)
print("    adjacent pairs that exist here: of the 907 that contradict, none licenses more.")

# The reference is the 334-decimal determination of section 4, already computed there. A
# reference of length R cannot score more than R decimals of anything, so a pair licensing past
# it would have its accuracy clipped and its overclaim inflated by the clipping; every licence
# below is asserted against the reference's length before its overclaim is reported.
say(agree400 >= 334,
    "the reference used to score the designs below reaches %d decimals" % agree400,
    "it is the condition (c) witness of section 4, %d-%d | %d-%d, and it is the longest "
    "determination this package ships" % (wa[0], wa[1], wb[0], wb[1]))

CONTRA = [((36, 209), (210, 312)), ((44, 211), (212, 314)), ((48, 212), (213, 315)),
          ((65, 217), (218, 319)), ((67, 218), (219, 320)), ((80, 223), (224, 324)),
          ((118, 244), (245, 342)), ((129, 251), (252, 348)), ((142, 260), (261, 356)),
          ((152, 267), (268, 362)), ((164, 276), (277, 370))]
print()
print("    %-20s %4s %5s %4s %5s %4s  %-20s %5s %s"
      % ("pair", "LIC", "CORR", "OC", "CLASH", "d%d" % D, "+20% version", "LIC2", "verdict"))
n_revert = n_untestable = n_survive = 0
lics = []
clashes = []
for A, B in CONTRA:
    lic, dig = agreement(enclose(rng(*A)), enclose(rng(*B)))
    corr = 0
    while corr < min(lic, agree400) and dig[corr] == digits400[corr]:
        corr += 1
    clash = next((i + 1 for i in range(min(lic, D)) if dig[i] != claimed_digits[i]), None)
    a2, b2 = step20(A, B)
    need = max(a2[1], b2[1])
    if need > top_n:
        verdict, lic2 = "UNTESTABLE needs n=%d" % need, "-"
        n_untestable += 1
    else:
        l2, d2 = agreement(enclose(rng(*a2)), enclose(rng(*b2)))
        c2 = next((i + 1 for i in range(min(l2, D)) if d2[i] != claimed_digits[i]), None)
        lic2 = str(l2)
        if c2 is None:
            verdict = "reverts" if l2 >= D else "no longer reaches %d" % D
            n_revert += 1
        else:
            verdict = "STILL CONTRADICTS at %d" % c2
            n_survive += 1
    lics.append(lic)
    clashes.append(clash)
    print("    %-20s %4d %5d %4d %5s %4s  %-20s %5s %s"
          % ("%d-%d | %d-%d" % (A[0], A[1], B[0], B[1]), lic, corr, lic - corr,
             "-" if clash is None else clash, dig[D - 1] if lic >= D else "-",
             "%d-%d | %d-%d" % (a2[0], a2[1], b2[0], b2[1]), lic2, verdict))
print()
say(max(lics) <= agree400,
    "every licence above is within the reference's own length, so no overclaim is clipped",
    "the largest is %d against a reference of %d; if this ever fails, the CORR and OC columns "
    "are artefacts of the reference's length and not measurements of the designs"
    % (max(lics), agree400))
say(all(x == D for x in lics),
    "all %d of them license exactly %d, the claimed length" % (len(CONTRA), D),
    "not one licenses more, which is why %d is the claim and %d is not" % (D, D + 1))
say(all(c is not None for c in clashes),
    "and every one of them disagrees with the claim inside its own licensed prefix",
    "first disagreement at decimal %s" % ", ".join(str(c) for c in sorted(set(clashes))))
say(n_survive == 0,
    "NO design here satisfies condition (a) at %d and survives condition (c)" % D,
    "%d revert under the +20%% step and %d cannot be stepped at all" % (n_revert, n_untestable))
say(n_untestable > 0,
    "but %d of the %d are UNTESTABLE, which is untested and NOT passed"
    % (n_untestable, len(CONTRA)),
    "their +20%% versions need certified rows beyond n = %d, which do not exist here. That is "
    "the weakest point of this claim and it is not hidden" % top_n)
notes.append("The eleven adjacent designs that license exactly %d and contradict this claim are "
             "measured in section 10, not merely named: %d of them revert under condition (c) "
             "and %d cannot be stepped at all, so for those %d condition (c) is untested rather "
             "than passed. None survives. If any did, this checker would FAIL, which is the "
             "point of putting them in it."
             % (D, n_revert, n_untestable, n_untestable))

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
