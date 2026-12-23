"""Certified de la Vallee Poussin bracket, v2: point evaluations and a ROOT COUNT.

Replaces certify_extrema.py (v1), which is left untouched. Same call, same return shape:

    L, U, report = certified_bracket(coeff_strs, alt_points_s, prec=...)

with L <= E_n(sqrt t on [0,1]) <= U, or (None, None, {"error": reason, ...}) when any step
of the proof below cannot be established. v2 never returns a bracket it has not proved; it
refuses instead.

A second, independent function re-proves a row in exact integer arithmetic, without Arb:

    check = recheck_exact(coeff_strs, alt_points_s, report)

Setting
-------
p(t) = sum_k c_k T_k(2t-1) has degree <= n, where n = len(coeff_strs) - 1, and
g(s) = s - p(s^2), so e(t) = sqrt(t) - p(t) = g(sqrt t) and sup_[0,1]|e| = sup_[0,1]|g|.

The proof v2 checks, step by step
---------------------------------
Every comparison below is a CERTAIN Arb comparison (true for every number in the balls
involved) or a comparison between exact dyadic numbers.

LOWER BOUND (de la Vallee Poussin). All hypotheses of the theorem are verified, not only
the sign pattern:
  (L1) there are exactly n+2 points;
  (L2) they lie in [0,1]: first >= 0 and last <= 1 (g(s) equals e(s^2) only for s >= 0,
       and t = s^2 must stay in [0,1]);
  (L3) they are strictly increasing;
  (L4) g is nonzero at each and its sign alternates along the list.
Then E_n >= min_i |g(s_i)| >= L.

UPPER BOUND. E_n <= sup_[0,1]|g| for the p given, and that sup is bounded as follows.
  (U1) ROOT COUNT. g'(s) = 1 - sum_{k=1..n} 2k a_k s^(2k-1), with a_k the monomial
       coefficients of p, has at most n+1 nonzero monomials, whatever the coefficients
       are. By Descartes' rule of signs it has at most n positive roots, counted with
       multiplicity.
  (U2) EXISTENCE. v2 exhibits n pairs of EXACT dyadic numbers a_j <= b_j such that either
       a_j = b_j and g'(a_j) is exactly 0, or g'(a_j) and g'(b_j) have certainly opposite
       strict signs. Either way [a_j, b_j] holds a root z_j of g' (intermediate value
       theorem). Only point evaluations are used.
  (U3) DISJOINTNESS. 0 < a_1 <= b_1 < a_2 <= b_2 < ... < a_n <= b_n < 1, compared exactly.
  From (U1)-(U3): the z_j are n distinct positive roots, so they are ALL the positive
  roots of g'. g therefore has no other critical point in (0,1), and
        sup_[0,1]|g| = max(|g(0)|, |g(1)|, |g(z_1)|, ..., |g(z_n)|).
  (U4) CRITICAL VALUES. z_j is not known exactly, only z_j in [a_j, b_j]. Taylor's theorem
       about z_j, where g'(z_j) = 0, gives for any x in [a_j, b_j]
            g(x) = g(z_j) + g''(xi) (x - z_j)^2 / 2,     xi in [a_j, b_j],
       hence |g(z_j)| <= |g(x)| + M2 * (b_j - a_j)^2 / 2 with M2 >= sup_[a_j,b_j] |g''|.
       M2 is the upper bound of the ball enclosure of g'' over a ball containing
       [a_j, b_j]. No sign condition on g or g'' is needed; a loose M2 is harmless because
       b_j - a_j is tiny (at a working precision too low for the degree it is not, and U
       comes out loose, never wrong). When a_j = b_j the root is known exactly and the
       bound is |g(a_j)| itself.
  (U5) |g(0)| and |g(1)| always enter U, unconditionally.

Search and proof are kept apart. locate_critical_point() only PROPOSES (a_j, x_j, b_j); it
walks from the supplied point to the root (Newton, with a bisection that the alternation
makes monotone) and is free to use heuristics. _bracket() then reads the signs for (U2)
from the proposed numbers themselves and checks a_j <= x_j <= b_j and the chain (U3)
exactly. A wrong proposal can only cause a refusal.

A remark that explains refusals: once (L4) holds, g changes sign n+1 times, so by Rolle g'
has at least n roots in (0,1), and by (U1) exactly n. A row that passes the lower bound
therefore always HAS the n roots (U2) asks for, one between each pair of consecutive zeros
of g. If the upper bound is refused after the lower bound passed, the search could not pin
a root down at this working precision; it is never the case that the count is short.

What v1 got wrong, and how each item is closed here
---------------------------------------------------
* Point list not validated (wrong L on short / unordered / out-of-domain lists): (L1)-(L3).
* One-sided concavity bound used as a bound on |g| over the whole root interval, and a
  root interval that reached s=0 or s=1 silently dropped |g(0)| or |g(1)|: v2 has no bound
  "over a root interval" at all. It bounds the critical VALUE (U4), which is two-sided,
  and (U5) always includes both ends of [0,1]. Root intervals must lie strictly inside
  (0,1) and be pairwise disjoint, compared exactly (U3).
* Half-ulp strip between a root ball and the adjacent gap; ball end points fuzzy at 2^-30
  relative: v2 has no gaps and no decomposition of [0,1]. Coverage comes from the count
  (U1), so there is nothing to tile. Interval ends are exact numbers, never ball edges.
* Gap sign test needing a number of bisections that doubles with the degree (the n=5
  failure, and n=4): removed. The only ball wider than rounding is the tiny one in (U4),
  whose looseness is multiplied by (b_j - a_j)^2.
* Sign of g'' on a root ball (failed from n=18): not needed any more.
If any of the n roots cannot be isolated, the count in (U1)-(U3) is incomplete and v2
REFUSES; it does not fall back to an unproved or partial bound.

The independent re-check
------------------------
recheck_exact() shares no arithmetic with the above: no Arb, no floats, no jets. It parses
the decimal strings itself and works on Python integers (optionally GMP integers through
flint.fmpz, for speed at high degree). It takes the root intervals from the report as
hints, and L and U as claims to test, and proves its own bracket:
  * (L1)-(L4) exactly; L_exact = min_i |g(s_i)| rounded down to a dyadic grid;
  * the chain (U3) and the sign changes (U2) exactly, by evaluating g' at a_j and b_j;
  * the critical values by Taylor with the GLOBAL bound
        |g''(s)| <= M2 = sum_k |c_k| (2k)^2 ((2k)^2 - 1) / 3      on [-1,1],
    which follows from T_k(2s^2-1) = T_2k(s) and |T_m''| <= T_m''(1) = m^2 (m^2-1)/3;
  * U_exact = max(|g(0)|, |g(1)|, |g(a_j)| + M2 (b_j-a_j)^2/2), rounded up to the grid.
It also tests the Arb result against exact values: L <= |g(s_i)| for every i, and
U >= |g(0)|, |g(1)|, |g(a_j)|, |g(b_j)| (each is a value of |g| on [0,1], so each must be
below a true upper bound). The count (U1) is the one step both paths take from the same
theorem; it involves no arithmetic.

Rigour notes
------------
* Coefficients and points must be plain decimal literals. Each is loaded as an Arb ball
  containing the exact decimal, so every statement holds for the exact polynomial and the
  exact points written in the strings. Rational strings, "+/-" balls, nan and inf are
  refused rather than interpreted.
* g, g', g'' come from 2nd-order jet arithmetic on the Chebyshev recurrence (unchanged
  from v1), so there is no conversion to the monomial basis.
* Ball arithmetic on that recurrence is rigorous at any precision but loses about 0.38
  decimal digits per degree near s=0 and s=1 (the radius grows like (1+sqrt 2)^n). Point
  evaluations cure this with precision alone: use recommended_prec(n, digits).
* Bounds are carried as exact dyadic numbers and combined with exact comparisons. Python's
  max()/min() are never applied to balls with a radius (their result depends on argument
  order when balls overlap), and every candidate is checked to be finite first (a nan
  would lose every comparison and vanish from a maximum). A sign is read only from a
  finite ball.
* L depends on the points supplied (it is min |g| at exactly those points). U does not:
  the points only start the search, and U is sup|g| of the polynomial up to rounding.
* certified_bracket sets flint's global ctx.prec, as v1 did.
"""
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from flint import arb, ctx                                              # noqa: E402

VERSION = "certify_extrema_v2 2026-11-26 r3"

_DECIMAL = re.compile(r"^[+-]?([0-9]+\.?[0-9]*|\.[0-9]+)([eE][+-]?[0-9]+)?$")
_DECIMAL_PARTS = re.compile(r"^([+-]?)([0-9]*)\.?([0-9]*)(?:[eE]([+-]?[0-9]+))?$")


class Refusal(Exception):
    """A step of the proof could not be established. Never a bracket."""


# ---------------------------------------------------------------- jets (a0 + a1 e + a2 e^2)
def jmul(a, b):
    return (a[0] * b[0],
            a[0] * b[1] + a[1] * b[0],
            a[0] * b[2] + a[1] * b[1] + a[2] * b[0])


def jadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def jscale(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def jconst(c):
    return (arb(c), arb(0), arb(0))


def g_jet(coeffs, s_ball):
    """g(s) = s - p(s^2) as a jet in s, giving (g, g', g''/2).

    p(t) = sum_k c_k T_k(2t-1), evaluated by the Chebyshev recurrence on jets.
    """
    s = (s_ball, arb(1), arb(0))
    t = jmul(s, s)
    u = jadd(jscale(t, 2), jconst(-1))                 # u = 2t - 1
    two_u = jscale(u, 2)

    Tprev2 = jconst(1)                                 # T_0
    acc = jscale(Tprev2, coeffs[0])
    if len(coeffs) > 1:
        Tprev1 = u                                     # T_1
        acc = jadd(acc, jscale(Tprev1, coeffs[1]))
        for k in range(2, len(coeffs)):
            Tk = jadd(jmul(two_u, Tprev1), jscale(Tprev2, -1))
            acc = jadd(acc, jscale(Tk, coeffs[k]))
            Tprev2, Tprev1 = Tprev1, Tk
    return jadd(s, jscale(acc, -1))                    # s - p(s^2)


def gvals(coeffs, s_ball):
    """Ball enclosures of g, g', g'' over s_ball."""
    j = g_jet(coeffs, s_ball)
    return j[0], j[1], j[2] * 2


# ---------------------------------------------------------------- exact-number helpers
def _exact(x, what):
    """x must be an exact, finite dyadic number (is_exact() alone is True for an exact nan)."""
    if not (x.is_finite() and x.is_exact()):
        raise Refusal(f"internal: {what} is not an exact finite number")
    return x


def _up(x, what):
    """An exact number >= |v| for every v in the ball x."""
    return _exact(x.abs_upper(), what)


def _down(x, what):
    """An exact number <= |v| for every v in the ball x."""
    return _exact(x.abs_lower(), what)


def _sign(x):
    """+1 / -1 when the whole ball is finite and has that strict sign, else 0 (undecided)."""
    if not x.is_finite():
        return 0
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def _parse(text, what):
    if isinstance(text, bool) or not isinstance(text, (str, int)):
        raise Refusal(f"{what} must be a decimal string, got {type(text).__name__}")
    text = str(text).strip()
    if not _DECIMAL.match(text):
        raise Refusal(f"{what} is not a plain decimal literal: {text[:40]!r}")
    x = arb(text)
    if not x.is_finite():
        raise Refusal(f"{what} did not parse to a finite number")
    return x


def recommended_prec(n, digits=120):
    """Working precision in bits for a degree-n row whose strings carry `digits` digits.

    The jet recurrence in ball arithmetic loses up to log2(1+sqrt 2) = 1.27 bits per
    degree; 2 bits per degree plus a 64-bit margin keeps the evaluation radius below the
    last digit of the input.
    """
    return max(256, int(digits * 3.33) + 64 + 2 * n)


def dyadic_fraction(x):
    """Exact rational value of an exact arb."""
    man, exp = _exact(x, "value").man_exp()
    return Fraction(int(man)) * Fraction(2) ** int(exp)


def _outward(lo_fr, hi_fr, digits):
    scale = 10 ** digits
    lo = (lo_fr * scale).__floor__()
    hi = (hi_fr * scale).__ceil__()

    def fmt(v):
        sgn = "-" if v < 0 else ""
        q, r = divmod(abs(v), scale)
        return f"{sgn}{q}.{r:0{digits}d}"
    return fmt(lo), fmt(hi)


def outward_decimals(L, U, digits=70):
    """(L rounded DOWN, U rounded UP) as decimal strings with `digits` decimals.

    For publishing a bracket: nearest rounding of a certified bound can move it to the
    wrong side of the truth. Exact integer arithmetic, no floating point. L and U may be
    exact arb numbers or Fractions.
    """
    lo = L if isinstance(L, Fraction) else dyadic_fraction(L)
    hi = U if isinstance(U, Fraction) else dyadic_fraction(U)
    return _outward(lo, hi, digits)


# ---------------------------------------------------------------- root search (NOT trusted)
MAX_SEARCH = 160             # jet evaluations spent approaching one root before giving up


def locate_critical_point(coeffs, c, sigma, lo_lim, hi_lim, prec):
    """Propose exact a <= x <= b with a root of g' in [a, b]. A SEARCH, not a proof.

    Nothing returned from here is believed: _bracket re-reads the signs of g' at a and b
    and re-checks the order of a, x, b before using them. So this function may use
    heuristics freely; a mistake here can only cost a refusal.

    c is the exact centre of alternation point i, sigma the sign of g there, and
    lo_lim < c < hi_lim are exact numbers between the neighbouring points. Returns
    (a, b, x, evaluations) or (None, reason).

    Why the search always succeeds on a row that passed the lower bound (precision
    permitting): g alternates at n+2 points and, by Descartes, has at most n+1 positive
    zeros, so exactly one in each gap between consecutive points. Between the two zeros
    either side of point i, g keeps the sign sigma and |g| has exactly one critical point
    z: g' has the sign sigma to the left of z and -sigma to the right. For a probe x
    between the neighbouring points this gives a monotone test:
        sign g(x) == sigma   ->  x is between those two zeros; sign g'(x) says which
                                 side of z it is on;
        otherwise            ->  x is outside them, on the side of c it lies on.
    Stage 1 walks to z with that test: Newton steps while they keep halving, bisection
    otherwise. Stage 2 puts a symmetric interval around the point reached, narrowest
    candidate first: 4|g'|/|g''| (a Newton estimate of the distance left, x16 a few
    times), then a geometric ladder from the smallest half-width the precision resolves.
    Last resort: the closest pair of probes at which g' was read with opposite signs.
    """
    floor = _exact((c * arb((1, 16 - prec))).abs_upper(), "resolution floor")
    evals = 0
    left, right = lo_lim, hi_lim          # z is believed to lie strictly between them
    seen_left = seen_right = None         # probes where g' was read as sigma / -sigma
    x = c
    last_step = None
    for it in range(MAX_SEARCH):
        gx, g1x, g2x = gvals(coeffs, x)
        evals += 1
        in_gap = _sign(gx) == sigma
        if not in_gap and it == 0:
            break                          # cannot even place c: let stage 2 try around it
        s1 = _sign(g1x) if in_gap else 0
        if in_gap and s1 == 0:
            break                          # g'(x) is 0 or below the noise: x is at the root
        if in_gap:
            is_left = s1 == sigma
            if is_left:
                seen_left = x
            else:
                seen_right = x
        else:
            is_left = bool(x < c)
        if is_left:
            left = x
        else:
            right = x
        nxt = None
        if in_gap:
            g2m = g2x.mid()
            if g2m.is_finite() and not g2m.is_zero():
                cand = (x - g1x.mid() / g2m).mid()
                if cand.is_finite() and left < cand and cand < right:
                    step = abs(cand - x).abs_upper()
                    if last_step is None or step * 2 < last_step:
                        nxt, last_step = cand, step
                        if step <= floor:
                            x = nxt
                            break          # Newton has converged to the resolution
        if nxt is None:
            nxt = ((left + right) / 2).mid()
            last_step = None
            if not (nxt.is_finite() and left < nxt and nxt < right):
                break                      # the search bracket cannot be split further
        x = nxt

    g_x, g1_x, g2_x = gvals(coeffs, x)
    evals += 1
    if g1_x.is_zero():                     # the ball is exactly {0}: x IS a critical point
        return x, x, x, evals
    halfwidths = []
    den = g2_x.abs_lower()
    if den.is_finite() and den > 0:
        d = (4 * g1_x.abs_upper() / den).abs_upper()
        if d.is_finite() and d.is_exact() and d > 0:
            if d < floor:
                d = floor
            for _ in range(12):
                halfwidths.append(d)
                d = _exact((d * 16).abs_upper(), "search half-width")
    d = floor
    for _ in range(prec // 32 + 2):
        halfwidths.append(d)
        d = _exact((d * arb((1, 32))).abs_upper(), "search half-width")
    for d in halfwidths:
        a = (x - d).mid()
        b = (x + d).mid()
        if not (a.is_exact() and b.is_exact() and a.is_finite() and b.is_finite()):
            continue
        if not (lo_lim < a and a < x and x < b and b < hi_lim):
            continue                       # leaves the neighbours' span, or not resolved
        evals += 2
        if _sign(gvals(coeffs, a)[1]) == sigma and _sign(gvals(coeffs, b)[1]) == -sigma:
            return a, b, x, evals
    if seen_left is not None and seen_right is not None and seen_left < seen_right:
        return seen_left, seen_right, seen_left, evals      # valid, but probably loose
    return None, f"no sign change of g' found around the point ({evals} evaluations)"


def critical_value_bound(coeffs, a, b, g_c):
    """(U4): an exact number >= |g(z)| for every root z of g' in [a, b].

    g_c is a ball containing g(x) for some x in [a, b]; the caller has checked a <= x <= b.
    """
    if a == b:
        return _up(g_c, "g at an exact critical point"), arb(0)
    m = (a + b) / 2
    r = (b - a) / 2
    S = arb(m.mid(), r.abs_upper() + m.rad())
    if not (S.is_finite() and S.contains(a) and S.contains(b)):
        raise Refusal("internal: the enclosing ball does not contain its interval")
    m2 = _up(gvals(coeffs, S)[2], "bound on g'' over a root interval")
    w = _exact((b - a).upper(), "root interval width")
    rem = _exact((m2 * w * w / 2).upper(), "Taylor remainder")
    return _exact((_up(g_c, "g at an interval centre") + rem).upper(), "critical value bound"), w


# ---------------------------------------------------------------- the certificate
def _bracket(coeff_strs, alt_points_s, prec, report):
    coeffs = [_parse(c, f"coefficient {k}") for k, c in enumerate(coeff_strs)]
    pts = [_parse(p, f"point {i}") for i, p in enumerate(alt_points_s)]
    n = len(coeffs) - 1
    report["n"] = n
    report["points"] = len(pts)
    if n < 0:
        raise Refusal("no coefficients given")

    # ---- (L1)-(L3): the hypotheses of de la Vallee Poussin's theorem on the point list
    if len(pts) != n + 2:
        raise Refusal(f"degree n = {n} needs exactly n+2 = {n + 2} alternation points,"
                      f" got {len(pts)}")
    if not (pts[0] >= 0):
        raise Refusal("first alternation point is not certainly >= 0")
    if not (pts[-1] <= 1):
        raise Refusal("last alternation point is not certainly <= 1")
    for i in range(n + 1):
        if not (pts[i] < pts[i + 1]):
            raise Refusal(f"points {i} and {i + 1} are not certainly strictly increasing")

    # ---- (L4): strict alternation, then L
    vals = [gvals(coeffs, p)[0] for p in pts]
    signs = []
    for i, v in enumerate(vals):
        if not v.is_finite():
            raise Refusal(f"g at alternation point {i} is not finite")
        sg = _sign(v)
        if sg == 0:
            raise Refusal(f"g at alternation point {i} could not be separated from zero")
        signs.append(sg)
    for i in range(1, len(signs)):
        if signs[i] == signs[i - 1]:
            raise Refusal(f"no sign change between points {i - 1} and {i}")
    lows = [_down(v, f"|g| at alternation point {i}") for i, v in enumerate(vals)]
    L = lows[0]
    for x in lows[1:]:
        if x < L:
            L = x
    if not (L > 0):
        raise Refusal("internal: lower bound is not positive")

    # ---- (U5): both ends of [0,1], always
    cands = [("s=0", _up(gvals(coeffs, arb(0))[0], "|g(0)|")),
             ("s=1", _up(gvals(coeffs, arb(1))[0], "|g(1)|"))]

    # ---- search (untrusted): propose an interval for each of the n critical points
    report["roots_expected"] = n
    proposals, failures = [], []
    for i in range(1, n + 1):
        c = _exact(pts[i].mid(), "point centre")
        lo_lim = _exact(pts[i - 1].upper(), "left neighbour")
        hi_lim = _exact(pts[i + 1].lower(), "right neighbour")
        if not (lo_lim < c and c < hi_lim):
            failures.append((i, "point is not strictly between its neighbours"))
            continue
        res = locate_critical_point(coeffs, c, signs[i], lo_lim, hi_lim, prec)
        if res[0] is None:
            failures.append((i, res[1]))
            continue
        proposals.append((i,) + res)
    report["failures"] = failures
    if failures:
        raise Refusal(f"upper bound not certified: {len(failures)} of {n} critical points of g"
                      f" could not be isolated (first: point {failures[0][0]},"
                      f" {failures[0][1]}); the root count is incomplete")

    # ---- (U2): existence, read HERE from the final exact numbers, whatever proposed them
    intervals = []
    for i, a, b, x, k in proposals:
        _exact(a, f"left end of root interval {i}")
        _exact(b, f"right end of root interval {i}")
        _exact(x, f"centre of root interval {i}")
        if not (a <= x and x <= b):
            raise Refusal(f"internal: the centre of root interval {i} is outside it")
        if a == b:
            if not gvals(coeffs, a)[1].is_zero():
                raise Refusal(f"internal: root interval {i} is a point but g' is not"
                              f" exactly zero there")
        elif _sign(gvals(coeffs, a)[1]) * _sign(gvals(coeffs, b)[1]) != -1:
            raise Refusal(f"g' has no certain sign change across root interval {i}")
        intervals.append((i, a, b, x, k))
    report["roots_certified"] = len(intervals)

    # ---- (U3): exact disjointness and strict containment in (0,1)
    prev = arb(0)
    for j, a, b, _, _ in intervals:
        if not (prev < a and a <= b):
            raise Refusal(f"root interval {j} is not disjoint from its predecessor")
        prev = b
    if not (prev < 1):
        raise Refusal("last root interval is not strictly below 1")
    if len(intervals) != n:
        raise Refusal("internal: the number of root intervals is not n")

    # ---- (U4): bound the critical values
    widths, tries, exact_roots, cert = [], [], 0, []
    for j, a, b, x, k in intervals:
        bound, w = critical_value_bound(coeffs, a, b, gvals(coeffs, x)[0])
        cands.append((f"root {j}", bound))
        widths.append(w)
        tries.append(k)
        exact_roots += 1 if a == b else 0
        cert.append((tuple(int(v) for v in a.man_exp()), tuple(int(v) for v in b.man_exp())))

    # ---- U: exact maximum of exact, finite candidates
    where, U = cands[0]
    for name, x in cands:
        _exact(x, f"upper-bound candidate {name}")
        if x > U:
            where, U = name, x

    # ---- tripwires: both follow from the proof, so a failure means a bug, not a row
    for i, low in enumerate(lows):
        if not (low <= U):
            raise Refusal(f"internal: U is below |g| at alternation point {i}")
    if not (L <= U):
        raise Refusal("internal: L > U")

    wmax = arb(0)
    for w in widths:
        if w > wmax:
            wmax = w
    report["exact_roots"] = exact_roots
    report["max_root_width"] = float(wmax)                   # underflows to 0.0 below 1e-308
    report["max_root_width_str"] = "0" if wmax.is_zero() else wmax.str(2, radius=False)
    report["max_search_evaluations"] = max(tries) if tries else 0
    report["max_isolation_tries"] = report["max_search_evaluations"]     # older name
    report["U_attained_at"] = where
    report["root_intervals"] = cert          # exact (mantissa, exponent) pairs for a_j, b_j
    return L, U


def certified_bracket(coeff_strs, alt_points_s, prec=400, verbose=False):
    """Return (L, U, report) with L <= E_n <= U, both proved, or (None, None, report).

    coeff_strs    : Chebyshev coefficients of p (in t on [0,1]) as decimal strings
    alt_points_s  : n+2 alternation points in s = sqrt(t), increasing, inside [0,1]

    L and U are exact dyadic arb numbers. report["clears_1e-60"] is the rigorous verdict
    (U - L) < 1e-60 * L; report["relative_width"] is a float for display only. When no
    bracket is returned, report["error"] says which step failed.
    """
    prec = int(prec)
    if prec < 64:
        raise ValueError("prec must be at least 64 bits")
    ctx.prec = prec
    report = {
        "version": VERSION,
        "method": "Descartes root count + point sign changes + Taylor remainder",
        "n": None, "points": None,
        "roots_certified": 0, "roots_expected": None,
        "failures": [],
        "gap_bisections": 0,              # v1 keys, kept so v1-style printers still work;
        "concavity_failures": [],         # v2 has no gaps and no concavity step
        "prec_bits": prec,
    }
    try:
        L, U = _bracket(coeff_strs, alt_points_s, prec, report)
        if U == L:
            rel = 0.0
        else:
            rel = float(((U - L) / L).upper())
        clears = bool((U - L) * (arb(10) ** 60) < L)
        L_me = tuple(int(v) for v in L.man_exp())
        U_me = tuple(int(v) for v in U.man_exp())
    except Refusal as why:
        report["error"] = str(why)
        if verbose:
            print(f"    refused: {why}")
        return None, None, report
    except Exception as exc:              # anything unexpected is a refusal, never a bracket
        report["error"] = f"internal error, no bracket: {type(exc).__name__}: {exc}"
        if verbose:
            print(f"    refused: {report['error']}")
        return None, None, report

    report["relative_width"] = rel
    report["clears_1e-60"] = clears
    report["L_man_exp"] = L_me
    report["U_man_exp"] = U_me
    if verbose:
        print(f"    n={report['n']}  roots {report['roots_certified']}/{report['roots_expected']}"
              f"  max root width {report['max_root_width']:.1e}  rel width {rel:.3e}")
    return L, U, report


# ---------------------------------------------------------------- independent exact re-check
def _dec_fraction(text):
    """Exact Fraction of a plain decimal literal, parsed by hand: no Arb, no float."""
    if isinstance(text, bool) or not isinstance(text, (str, int)):
        raise ValueError(f"not a decimal string: {type(text).__name__}")
    text = str(text).strip()
    if not _DECIMAL.match(text):
        raise ValueError(f"not a plain decimal literal: {text[:40]!r}")
    sign, ip, fp, ex = _DECIMAL_PARTS.match(text).groups()
    e = int(ex) if ex else 0
    if abs(e) > 100000:
        raise ValueError("decimal exponent out of range for the exact re-check")
    num = int((ip + fp) or "0")
    e -= len(fp)
    val = Fraction(num * 10 ** e) if e >= 0 else Fraction(num, 10 ** (-e))
    return -val if sign == "-" else val


def _me_fraction(me):
    """Exact Fraction of a (mantissa, exponent) pair."""
    man, exp = int(me[0]), int(me[1])
    return Fraction(man) * Fraction(2) ** exp


def _exact_g(C, Cden, P, Q, Z, need_g1=True):
    """g(s) and g'(s) at the rational s = P/Q (Q > 0), in integers only.

    c_k = C[k] / Cden. Returns (G, G1, Den) with g = G/Den, g' = G1/Den and Den > 0
    (G1 is None when need_g1 is False). Z is the integer type: int, or flint.fmpz.

    With u = 2 s^2 - 1 = A/B, A = 2P^2 - Q^2, B = Q^2:
        T_k(u) = N_k / B^k     N_0 = 1, N_1 = A,   N_k = 2A N_{k-1} - B^2 N_{k-2}
        U_k(u) = M_k / B^k     M_0 = 1, M_1 = 2A,  M_k = 2A M_{k-1} - B^2 M_{k-2}
    and d/ds T_k(2s^2-1) = 4 s k U_{k-1}(u). So
        p(s^2)             = S / (Cden B^n),      S = sum_k C_k N_k B^(n-k)
        sum k c_k U_{k-1}  = R / (Cden B^(n-1)),  R = sum_{k>=1} k C_k M_{k-1} B^(n-k)
        g  = s - p(s^2)          = (P Cden B^n - Q S)       / (Q Cden B^n)
        g' = 1 - 4 s R/(Cden B^(n-1)) = (Q Cden B^n - 4 P R B) / (Q Cden B^n).
    """
    n = len(C) - 1
    P, Q, Cden = Z(P), Z(Q), Z(Cden)
    A = 2 * P * P - Q * Q
    B = Q * Q
    BB = B * B
    twoA = 2 * A
    S = Z(C[0])
    R = Z(0)
    Bn = Z(1)
    Nkm2 = Nkm1 = Z(1)                      # N_0 (the k-2 slot is unused at k = 1)
    Mkm2 = Mkm1 = Z(1)                      # M_0
    for k in range(1, n + 1):
        Nk = A if k == 1 else twoA * Nkm1 - BB * Nkm2
        S = S * B + C[k] * Nk
        Bn = Bn * B
        Nkm2, Nkm1 = Nkm1, Nk
        if need_g1:
            R = R * B + (k * C[k]) * Mkm1   # Mkm1 is M_{k-1}
            Mk = twoA if k == 1 else twoA * Mkm1 - BB * Mkm2
            Mkm2, Mkm1 = Mkm1, Mk
    Den = Q * Cden * Bn
    G = P * Cden * Bn - Q * S
    G1 = (Den - 4 * P * R * B) if need_g1 else None
    return G, G1, Den


def _sgn(x):
    return (x > 0) - (x < 0)


def _me_le_ratio(me, num, den):
    """man * 2^exp <= num / den, exactly (den > 0)."""
    man, exp = int(me[0]), int(me[1])
    if exp >= 0:
        return (man << exp) * den <= num
    return man * den <= (num << (-exp))


def _me_ge_ratio(me, num, den):
    """man * 2^exp >= num / den, exactly (den > 0)."""
    man, exp = int(me[0]), int(me[1])
    if exp >= 0:
        return (man << exp) * den >= num
    return man * den >= (num << (-exp))


def recheck_exact(coeff_strs, alt_points_s, report, backend="int", grid_bits=None):
    """Re-prove a bracket for the row in exact integer arithmetic. No Arb, no floats.

    report is what certified_bracket returned for the same strings (or its JSON round
    trip). Used from it: "root_intervals" (hints: where to look for the sign changes of
    g'), "L_man_exp" and "U_man_exp" (claims to test).

    backend "int" uses Python integers only; "fmpz" uses GMP integers through flint.fmpz
    (same algorithm, same exact results, much faster at high degree).

    Returns a dict:
      ok              every check passed: this function proved L_exact <= E_n <= U_exact
                      on its own, and the Arb L and U are consistent with exact values
      problems        list of strings; empty exactly when ok
      L_exact, U_exact  Fractions (None when the proof could not be completed)
      clears_1e-60    (U_exact - L_exact) < 1e-60 * L_exact, decided exactly
      relative_width  float, display only
      L_gap, U_gap    floats, display only: (L_exact - L)/L and (U - U_exact)/U
    """
    out = {"ok": False, "problems": [], "L_exact": None, "U_exact": None,
           "clears_1e-60": False, "relative_width": None, "backend": backend}
    bad = out["problems"]

    def fail(msg):
        bad.append(msg)
        return out

    if backend == "fmpz":
        from flint import fmpz as Z
    elif backend == "int":
        Z = int
    else:
        raise ValueError("backend must be 'int' or 'fmpz'")
    try:
        cs = [_dec_fraction(c) for c in coeff_strs]
        ps = [_dec_fraction(p) for p in alt_points_s]
    except ValueError as why:
        return fail(f"input: {why}")
    n = len(cs) - 1
    if n < 0:
        return fail("no coefficients")
    for key in ("root_intervals", "L_man_exp", "U_man_exp"):
        if key not in report:
            return fail(f"the report has no {key!r} (no bracket to re-check)")
    K = int(grid_bits) if grid_bits else max(4096, 4 * int(report.get("prec_bits", 0)))

    # ---- (L1)-(L3)
    if len(ps) != n + 2:
        return fail(f"need n+2 = {n + 2} points, got {len(ps)}")
    if not (ps[0] >= 0 and ps[-1] <= 1):
        return fail("points are not inside [0,1]")
    if not all(ps[i] < ps[i + 1] for i in range(n + 1)):
        return fail("points are not strictly increasing")

    Cden = 1
    for c in cs:
        Cden = Cden // math.gcd(Cden, c.denominator) * c.denominator      # lcm
    C = [Z(int(c * Cden)) for c in cs]

    # ---- (L4) exactly, and the claim L
    L_me = report["L_man_exp"]
    U_me = report["U_man_exp"]
    if not (int(L_me[0]) > 0 and int(U_me[0]) > 0):
        return fail("claimed L or U is not positive")
    low_scaled = None
    prev_sign = 0
    for i, s in enumerate(ps):
        G, _, Den = _exact_g(C, Cden, s.numerator, s.denominator, Z, need_g1=False)
        sg = _sgn(G)
        if sg == 0:
            return fail(f"g is exactly zero at point {i}")
        if i and sg == prev_sign:
            return fail(f"no sign change between points {i - 1} and {i}")
        prev_sign = sg
        absG = abs(G)
        if not _me_le_ratio(L_me, absG, Den):
            bad.append(f"claimed L exceeds the exact |g| at point {i}")
        fl = int((absG << K) // Den)       # |g(s_i)| rounded DOWN to the grid 2^-K
        if low_scaled is None or fl < low_scaled:
            low_scaled = fl
    L_exact = Fraction(low_scaled, 1 << K)
    if not (L_exact > 0):
        return fail("exact lower bound is not positive at this grid")

    # ---- ends of [0,1], and the claim U there
    ups = []
    for name, (P, Q) in (("s=0", (0, 1)), ("s=1", (1, 1))):
        G, _, Den = _exact_g(C, Cden, P, Q, Z, need_g1=False)
        absG = abs(G)
        if not _me_ge_ratio(U_me, absG, Den):
            bad.append(f"claimed U is below the exact |g| at {name}")
        ups.append(int(-((-(absG << K)) // Den)))      # rounded UP to the grid

    # ---- (U2), (U3): the chain and the sign changes, exactly
    iv = report["root_intervals"]
    if len(iv) != n:
        return fail(f"need n = {n} root intervals, got {len(iv)}")
    M2 = sum((abs(cs[k]) * (2 * k) ** 2 * ((2 * k) ** 2 - 1) for k in range(1, n + 1)),
             Fraction(0)) / 3
    prev = Fraction(0)
    for j, (a_me, b_me) in enumerate(iv, start=1):
        a, b = _me_fraction(a_me), _me_fraction(b_me)
        if not (prev < a and a <= b):
            return fail(f"root interval {j} is not disjoint from its predecessor")
        prev = b
        Ga, G1a, Dena = _exact_g(C, Cden, a.numerator, a.denominator, Z)
        absGa = abs(Ga)
        if not _me_ge_ratio(U_me, absGa, Dena):
            bad.append(f"claimed U is below the exact |g| at the left end of root interval {j}")
        if a == b:
            if _sgn(G1a) != 0:
                return fail(f"root interval {j} is a point but g' is not exactly zero there")
        else:
            Gb, G1b, Denb = _exact_g(C, Cden, b.numerator, b.denominator, Z)
            if _sgn(G1a) * _sgn(G1b) != -1:
                return fail(f"g' has no strict sign change across root interval {j}")
            if not _me_ge_ratio(U_me, abs(Gb), Denb):
                bad.append(f"claimed U is below the exact |g| at the right end of"
                           f" root interval {j}")
        rem = M2 * (b - a) ** 2 / 2                     # Taylor remainder, exact
        rem_up = -((-(rem.numerator << K)) // rem.denominator)
        ups.append(int(-((-(absGa << K)) // Dena)) + int(rem_up))
    if not (prev < 1):
        return fail("last root interval is not strictly below 1")

    U_exact = Fraction(max(ups), 1 << K)
    out["L_exact"], out["U_exact"] = L_exact, U_exact
    if not (L_exact <= U_exact):
        return fail("exact L exceeds exact U")
    L_claim, U_claim = _me_fraction(L_me), _me_fraction(U_me)
    if not (L_claim <= U_claim):
        bad.append("claimed L exceeds claimed U")
    out["clears_1e-60"] = bool((U_exact - L_exact) * 10 ** 60 < L_exact)
    out["relative_width"] = float((U_exact - L_exact) / L_exact)
    out["L_gap"] = float((L_exact - L_claim) / L_claim)
    out["U_gap"] = float((U_claim - U_exact) / U_claim)
    out["ok"] = not bad
    return out


# ---------------------------------------------------------------- self-test
def _selftest():
    ok_all = True

    def check(label, cond, detail=""):
        nonlocal ok_all
        ok_all = ok_all and bool(cond)
        print(f"  [{'ok' if cond else 'FAIL'}] {label}{('  ' + detail) if detail else ''}")

    print(f"{VERSION}: self-test\n")
    print("Exact anchors (closed forms): the bracket must have relative width exactly 0.")
    # n = 1: p(t) = 1/8 + t = 5/8 T_0 + 1/2 T_1; alternation in s at 0, 1/2, 1; E_1 = 1/8.
    L, U, rep = certified_bracket(["0.625", "0.5"], ["0", "0.5", "1"], prec=300)
    check("n=1  L = U = 1/8, relative width 0",
          L is not None and L == arb("0.125") and U == arb("0.125")
          and rep["relative_width"] == 0.0 and rep["clears_1e-60"],
          f"rel width {rep.get('relative_width'):.3e}, roots"
          f" {rep['roots_certified']}/{rep['roots_expected']}" if L is not None else str(rep))
    if L is not None:
        ex = recheck_exact(["0.625", "0.5"], ["0", "0.5", "1"], rep)
        check("n=1  exact re-check: L_exact = U_exact = 1/8",
              ex["ok"] and ex["L_exact"] == Fraction(1, 8) and ex["U_exact"] == Fraction(1, 8),
              str(ex["problems"]) if ex["problems"] else "")
    # n = 0: p(t) = 1/2; alternation at s = 0, 1; E_0 = 1/2.
    L, U, rep = certified_bracket(["0.5"], ["0", "1"], prec=300)
    check("n=0  L = U = 1/2, relative width 0",
          L is not None and L == arb("0.5") and U == arb("0.5")
          and rep["relative_width"] == 0.0,
          f"rel width {rep.get('relative_width'):.3e}" if L is not None else str(rep))
    if L is not None:
        ex = recheck_exact(["0.5"], ["0", "1"], rep)
        check("n=0  exact re-check: L_exact = U_exact = 1/2",
              ex["ok"] and ex["L_exact"] == Fraction(1, 2) and ex["U_exact"] == Fraction(1, 2),
              str(ex["problems"]) if ex["problems"] else "")

    print("\nNegative control: a polynomial that is NOT minimax must give a useless bracket.")
    L, U, rep = certified_bracket(["0.625", "0.55"], ["0", "0.5", "1"], prec=300)
    if L is None:
        check("negative control refused", True, rep["error"])
    else:
        # exact: g(0) = -0.075, g(1) = -0.175, max of g is 0.1522..., E_1 = 1/8
        check("negative control: wide, and still a true bracket of E_1 = 1/8",
              rep["relative_width"] > 0.5 and not rep["clears_1e-60"]
              and L <= arb("0.125") and U >= arb("0.175"),
              f"[{float(L):.4f}, {float(U):.4f}], rel width {rep['relative_width']:.3e}")
        ex = recheck_exact(["0.625", "0.55"], ["0", "0.5", "1"], rep)
        check("negative control: exact re-check agrees it is a bracket, and not a tight one",
              ex["ok"] and not ex["clears_1e-60"]
              and ex["L_exact"] <= Fraction(1, 8) <= ex["U_exact"],
              f"[{float(ex['L_exact']):.4f}, {float(ex['U_exact']):.4f}]"
              if ex["L_exact"] is not None else str(ex["problems"]))

    print("\nMalformed point lists that v1 turned into false brackets: must be REFUSED.")
    bad = [
        ("p = 1/2 labelled degree 1, 2 points      (v1: [0.5, 0.5], E_1 = 1/8)",
         ["0.5", "0"], ["0", "1"]),
        ("p = 1/8+t labelled degree 2, unordered   (v1: [0.125, 0.125], E_2 = 0.0676)",
         ["0.625", "0.5", "0"], ["0", "0.5", "1", "0.5"]),
        ("n = 0 with a single point", ["0"], ["1"]),
        ("points out of order", ["0.5", "0"], ["0", "1", "0.1"]),
        ("last point beyond the domain (s = 2)", ["0.5", "0.25"], ["0", "1", "2"]),
        ("a negative point", ["0"], ["-1", "1"]),
        ("both points outside [0,1]             (v1: L = 4.5 > U = 0.5)", ["0.5"], ["-5", "5"]),
        ("a duplicated point", ["0.625", "0.5", "0"], ["0", "0.5", "0.5", "1"]),
        ("non-ASCII digits in a point", ["0.625", "0.5"], ["0", "0.٥", "1"]),
        ("a ball-valued point string", ["0.625", "0.5"], ["0", "0.5 +/- 0.1", "1"]),
        ("a nan coefficient", ["nan", "0.5"], ["0", "0.5", "1"]),
        ("a float instead of a string", ["0.625", "0.5"], ["0", 0.5, "1"]),
        ("no coefficients at all", [], ["0", "1"]),
        ("E_1 polynomial padded to degree 2 with its 3 points", ["0.625", "0.5", "0"],
         ["0", "0.5", "1"]),
        ("E_1 polynomial padded to degree 2, a 4th point squeezed in", ["0.625", "0.5", "0"],
         ["0", "0.5", "0.75", "1"]),
    ]
    for label, cs, ps in bad:
        L, U, rep = certified_bracket(cs, ps, prec=300)
        check(label, L is None and U is None and "error" in rep, rep.get("error", "NOT REFUSED"))

    print("\nInputs on which v1 returned U below sup|e| (a root interval swallowed an end")
    print("of [0,1]): v2 must refuse, or return U >= the exact end value.")
    holes = [
        ("s=0 end: |e(0)| = 0.19 exactly (v1: U = 0.15)",
         ["0.67", "0.48"], ["0", "0.262144", "1"], "0.19"),
        ("s=1 end: |e(1)| = 0.19 exactly (v1: U = 0.17)",
         ["0.68", "0.51"], ["0", "0.737856", "1"], "0.19"),
        ("degree 2: |e(0)| = 0.128 exactly (v1: U = 0.0704)",
         ["0.663625", "0.435", "-0.100625"],
         ["0", "0.262144", "0.810754878078530765356401705233962873094803851", "1"], "0.128"),
    ]
    for label, cs, ps, truth in holes:
        L, U, rep = certified_bracket(cs, ps, prec=300)
        if L is None:
            check(label, True, "refused: " + rep["error"])
        else:
            ex = recheck_exact(cs, ps, rep)
            check(label, U >= arb(truth).abs_upper() and ex["ok"]
                  and ex["U_exact"] >= Fraction(truth),
                  f"U = {float(U):.6f} >= {truth}; exact re-check U = {float(ex['U_exact']):.6f}"
                  if ex["U_exact"] is not None else str(ex["problems"]))

    print("\nThe exact re-check must reject a tampered certificate.")
    cs, ps = ["0.625", "0.55"], ["0", "0.5", "1"]
    L, U, rep = certified_bracket(cs, ps, prec=300)
    if L is None:
        check("tamper tests need the negative-control bracket", False, rep.get("error", ""))
    else:
        def tampered(**kw):
            r = dict(rep)
            r.update(kw)
            return recheck_exact(cs, ps, r)
        (am, ae), (bm, be) = rep["root_intervals"][0]
        lm, le = rep["L_man_exp"]
        um, ue = rep["U_man_exp"]
        check("untampered certificate passes", recheck_exact(cs, ps, rep)["ok"])
        check("L doubled is caught", not tampered(L_man_exp=(lm, le + 1))["ok"])
        check("U halved is caught", not tampered(U_man_exp=(um, ue - 1))["ok"])
        check("root interval moved off the root is caught",
              not tampered(root_intervals=[((am, ae - 3), (bm, be - 3))])["ok"])
        check("missing root interval is caught", not tampered(root_intervals=[])["ok"])
        check("root interval reaching s = 1 is caught",
              not tampered(root_intervals=[((am, ae), (1, 0))])["ok"])
        check("re-check against different points is caught",
              not recheck_exact(cs, ["0", "0.5", "0.6", "1"], rep)["ok"])

    print("\nOutward rounding for publication.")
    lo, hi = outward_decimals(arb("0.125"), arb("0.125"), 5)
    check("exact value prints as itself", (lo, hi) == ("0.12500", "0.12500"), f"{lo} {hi}")
    third = (arb(1) / 3).mid()
    lo, hi = outward_decimals(third, third, 6)
    check("1/3 rounds down for L and up for U", (lo, hi) == ("0.333333", "0.333334"),
          f"{lo} {hi}")

    print(f"\nself-test {'PASSED' if ok_all else 'FAILED'}")
    return ok_all


if __name__ == "__main__":
    sys.exit(0 if _selftest() else 1)
