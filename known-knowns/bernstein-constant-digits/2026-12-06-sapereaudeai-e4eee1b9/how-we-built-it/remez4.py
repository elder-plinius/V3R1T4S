"""Remez v4 = remez3's exchange algorithm with ONE evaluator, combined from the four verified
candidates remez4_flint.py, remez4_batch.py, remez4_clenshaw.py, remez4_caching.py.

    remez4.py [NMAX] [DPS] [--out=PATH] [--audit]

    NMAX DPS     ladder n = 1..NMAX at DPS digits (defaults 40 and 80, as remez3)
    --out=PATH   where the ladder goes (columns n, E_n, 2n*E_2n, spread, note; one row
                 flushed per degree, as remez3 writes it). Default:
                 result/ladder_remez4.tsv for the canonical 60 100 and
                 result/ladder_remez4_n<NMAX>_dps<DPS>.tsv for anything else, so a
                 shorter run never replaces the canonical ladder.
    --audit      no ladder file, no timing: run remez4_flint's exchange loop beside this
                 one, degree by degree on the same seeds, and compare every matrix entry,
                 coefficient, level, node, spread, residual bound and step count.

The module is also a drop-in solver with the remez3 interface, as remez4_flint is:
remez_n(n, seeds, dps) -> (c, h, u, spread, err), e.g. certify_ladder_v2.py --solver=remez4.

THE SHORT VERSION
  The combined evaluator is remez4_flint's evaluator. What the other three candidates do
  is either already inside it (it was written with the same sharing), or exclusive with
  it (they re-create mpmath's rounding, it computes in Arb), or slower than its C kernel
  once moved onto Arb (measured below). Two exact re-uses are added (in items 3 and 6).
  They change no bit and no measurable time: this file and remez4_flint.py, run
  alternately against the same baseline, took 11.393 s and 11.400 s for the 60-ladder
  (medians of 26 and 25 runs). So the combination gains nothing over the best single
  candidate. What it adds is one file that says which of the four ideas survive on the
  fast backend and why, an --audit mode, and the scaling figures at the end.

WHAT IS COMBINED, AND FROM WHERE
  The algorithm is remez3's, step for step: the same shifted Chebyshev basis T_k(2t-1),
  the same seeds (remez3.cheb_seeds / warm_seeds imported and called unchanged), the same
  exchange loop, the same bracket -> bisection to 1e-12 -> Newton polish per root, the
  same thresholds and convergence test, the same mp.mp.dps, the same output code.
  An evaluator has one arithmetic for the numbers that feed its results, and the four
  candidates use three: mpmath's own floats (caching), Python integers reproducing
  mpmath's rounding (batch, clenshaw), and Arb (flint). The verified speedups are 52x for
  Arb against 5.2x, 4.5x and 2.0x, so the backend is remez4_flint's and the other three
  contribute what they do on top of it:
    1  no dead tables (all four): nothing builds the U_k / dT_k tables that
       remez.cheb_T_dT made on every call and nothing read.
    2  p'(s^2) and p''(s^2) without a T table per evaluation (flint; clenshaw removes
       the same per-call table with its recurrence): T_k(2s^2-1) = Re z^k with
       z = (s + i sqrt(1-s^2))^2 on the unit circle, so sum_k c_k T_k = Re C(z), C the
       power series with the SAME Chebyshev coefficients. One arb_poly(acb) C call each
       (FLINT's rectangular splitting: about two real multiply-adds per coefficient
       plus about 2 sqrt(n) complex products; checked here only so far as that the
       result is not the Horner value and a coefficient costs less than one complex
       product). Not a change of basis, and nothing is amplified because |z| = 1.
    3  one evaluation point per Newton step for g' and g'' (batch, clenshaw, caching,
       flint): p'(s^2) is summed once and used in both; s^2 is squared once (new here).
    4  shared bracket ends (all four): the right end of root j's bracket is the left end
       of root j+1's, n+1 values of g' per sweep instead of 2n.
    5  one table of T_k(2t_i-1) per alternation point and sweep (batch, caching, flint),
       used twice: the spread check is one C matrix-vector product and the same matrix
       is the next sweep's exchange system.
    6  the alternation points t = 0 and t = 1 never move (caching): their rows,
       T_k(-1) = (-1)^k and T_k(1) = 1, are written down instead of being rebuilt (new
       here; cheb_2T returns exactly these values there, so no bit changes).
    7  constants once per precision, built after the precision is set (caching, flint);
       the factors of g' = 1 - 2 s p' and g'' = -2 p' - 4 s^2 p'' folded into the
       coefficients once per sweep (flint; scaling by a power of two is exact).
    8  sqrt(t_i) is the node u_i itself (flint): the baseline's mp.sqrt(x*x) returns x
       exactly, so no square root of t is taken.
  Every number this file computes is bit for bit the number remez4_flint computes, so the
  rows the certified-extrema checker was run on are this file's rows. --audit proves it
  on any (NMAX, DPS) by running both loops side by side; see CHECKED.

WHAT IS NOT COMBINED, AND WHY
  Measured 2026-11-29 on this machine with nothing else running: nanoseconds per
  coefficient for one evaluation of a Chebyshev series of degree 29 / 59 / 119 / 199,
  every kernel at the full working precision (best of 7 rounds).
                                                   DPS=100, 384 bits     DPS=300, 1088 bits
    arb_poly(acb), one C call (used here)          196 186 164 156       696  646  615  591
    Clenshaw recurrence on arb objects (clenshaw)  494 484 459 464       683  670  667  691
    T table by doubling + C dot (batch, caching)   394 383 394 388       693  700  699  704
    fixed-point Clenshaw, Python ints (batch)      385 373 364 359      1427 1414 1403 1396
    fixed-point Clenshaw, FLINT integers           390 373 370 363       556  549  546  539
  * batch / clenshaw integer kernels (signed mantissa-exponent pairs, fixed-point grid):
    they exist to reproduce mpmath's rounding without mpf objects, which is exclusive
    with computing in Arb. As a second path for the bisection SIGN only (batch's
    fixed-point Clenshaw with a certified fallback) they cost twice the C call at
    DPS=100. At DPS=300 the same recurrence on FLINT integers is 9 to 20 percent cheaper
    per coefficient than the C call and needs no square root, so a whole sign evaluation
    would be 1.13 to 1.42 times faster; on ladder(200, 300) that is about 8 percent
    (estimated from the step timings, not run), not enough to pay for a second
    arithmetic with its own error analysis.
  * clenshaw's recurrence written out in Python on arb objects: one multiplication per
    term instead of two, but three Python calls per term instead of one C call per
    polynomial, and in ball arithmetic the recurrence inflates the radius by up to
    (1 + sqrt 2)^n. 2.5 to 3 times the C call at DPS=100; from level with it to 17
    percent dearer at DPS=300.
  * A T table per point plus a C dot product (caching, batch) for the root finder: the
    table alone costs more than the whole C call at DPS=100; level at best at DPS=300.
  * Also tried here and not used: the C dot product on a table of only about sqrt(2n)
    powers of z (rectangular splitting done by hand, coefficients symmetrised so that
    each costs one real multiplication instead of two). A whole g' evaluation then
    takes 1.94, 1.49, 1.26 and 1.07 times as long as with the C call at DPS=100
    (degree 29, 59, 119, 199), and at DPS=300 1.18 times as long at degree 29 but
    1.06, 1.21 and 1.37 times LESS at degree 59, 119 and 199. It could serve the
    bisection signs only (Newton has to stay bit-identical), which would cut
    ladder(200, 300) by roughly 11 percent (estimated likewise) and ladder(60, 100) by
    nothing; not worth a second evaluation path whose signs have to be reconciled with
    the first.
  * caching's hand-over of a converged set's tables to the next degree's warm start:
    the warm start goes through remez3.warm_seeds in mpmath, so the next degree's seeds
    are the nodes ROUNDED to mp.prec, not the 384-bit nodes the tables were built at.
    Reusing the tables would mean seeding from different numbers than remez4_flint; it
    would save one table build in ten (under 1% of the run).
  * caching's memo of g' by the exact value of s beyond the shared bracket ends: one hit
    in the whole 60-ladder (n = 1, where a bisection midpoint is exactly the root).
  * batch's --lu=replica: a bit-identical re-coding of mp.lu_solve; moot here, the solve
    is FLINT's.
  Also not done, deliberately: deciding bisection signs from a cheaper low-precision
  ball (it would be rigorous, but it lowers a working precision), and evaluating in a
  monomial basis at raised precision (it changes the basis).

PRECISION (never below the baseline's, anywhere; unchanged from remez4_flint)
    mp.mp.dps = DPS as before (336 bits at DPS=100). Arb works at
        ctx.prec = mp.mp.prec + guard,   guard = at least 32 bits, then up to a whole
        64-bit limb   ->   384 bits at DPS=100 (guard 48), 1088 at DPS=300 (guard 88).
    At least 32: mp.lu_solve gives itself 10 extra bits, so the solve needs 10 to be no
    coarser than the baseline's; Arb truncates midpoints where mpmath rounds to nearest
    (1 bit); the rest is margin so that the rounding radii stay far below the baseline's
    unit roundoff. Up to the limb: Arb stores whole limbs, so those bits cost nothing.
    The only other precision changes in this file RAISE it, in the oracle comparison.
    No float64 is on the numerical path.

MOVED TO FLINT / LEFT IN MPMATH (unchanged from remez4_flint)
  * moved: every polynomial evaluation, dcoef, the exchange matrix, the linear solve.
    The solve is arb_mat.solve(algorithm="approx"): FLINT's floating-point LU with
    partial pivoting at ctx.prec (384 bits against mp.lu_solve's 346). It returns no
    error bound, so each returned h gets one afterwards (h_error_bound, a rigorous
    residual bound). It is reported, never used to steer.
  * left in mpmath: the seeds (remez3's functions, fed the nodes rounded to mp.prec),
    the thresholds, the final rounding of E_n to mp.prec and all number formatting
    (mp.nstr), so the TSV is written by the same code path as the oracle.
  * table of T_k at the nodes: by the doubling identities T_2k = 2 T_k^2 - 1 and
    T_2k+1 = 2 T_k T_k+1 - T_1, two operations per entry as in the three-term
    recurrence, but in ball arithmetic the recurrence inflates the radius by up to
    (1 + sqrt 2)^k while the identities grow it like k^2.

COMPARISONS ON BALLS (unchanged from remez4_flint)
    A float of the baseline is an exact number; here it is the MIDPOINT of an arb, and
    the radius is a rigorous bound on the rounding error behind it. Nodes and Newton
    iterates are stored as exact midpoints. `x > y` on two arb is True only if it holds
    for every point of both balls. When neither `x > y` nor `x <= y` is certain the
    decision is taken on the midpoints, which is what the float code does, and the event
    is counted in STATS["uncertified_*"]. Every counter is printed after a run.
      1 fa*fb < 0  (bracket has a sign change)   signs by _sign(): certain, else midpoint
      2 (b - a) > coarse                          certain, else _gt() on midpoints
      3 fm == 0                                   midpoint exactly zero: _sign() == 0
      4 fa*fm < 0  (which half)                   sign of fm against the sign of fa,
                                                  which bisection never changes
      5 g2 == 0                                   midpoint exactly zero; if the ball of
                                                  g2 only contains zero the step is
                                                  taken on midpoints
      6 u[j-1] < s2 < u[j+1]                      exact: all three are exact midpoints
      7 abs(s2 - s) < tol                         exact midpoints; certain, else _lt()
      8 pts_t[i] - pts_t[i-1] <= 0  (duplicates)  certain, else _gt() on midpoints
      9 min/max of the errors, hi > 0             on exact midpoints
     10 spread < 10^-(dps-10), < 10^-(dps-12)     the exact midpoint spread decides; a
                                                  rigorous enclosure says whether that
                                                  was certified
     11 sorted(new nodes)                         exact midpoints
    sqrt and nan: the only square root left is sqrt(1 - s^2), s in (0,1). If that ball
    is not certainly positive its nonnegative part is used, and a bisection value that
    comes out non-finite is recomputed that way before its sign is read.

DEVIATIONS FROM remez3 (unchanged from remez4_flint)
  * "singular system" is reported when FLINT's LU meets an exactly zero pivot;
    mp.lu_solve reported it when a pivot fell below norm(A) * 2^-345.
  * Runs that do NOT converge fail here too, but not always with the same note.
  * ladder() sets mp.mp.dps itself before the first seed.
  * The spread column is not comparable with the oracle's: at convergence it is rounding
    noise, about 1e-99 in the oracle and about 1e-113 here because of the guard bits.
    Where it is a real residual of the iteration (n = 2, 11, 14) it reproduces.
  * One root takes a different number of steps at DPS=200 and 300. There
    remez3.cheb_seeds(1) is 1/2 - 2^-(prec+1), not 1/2, because mp.cos(mp.pi/2) is not
    exactly zero. The baseline's g' at the first bisection midpoint then rounds to
    exactly 0 and it stops; the guard bits resolve it as nonzero here, so the n = 1
    root takes 39 bisection steps and 2 Newton steps where the baseline takes 0 and 1.
    Same result, E_1 = 1/8 exactly. Everywhere else the steps are the baseline's: sweeps
    per degree equal for all 60 degrees at DPS=100 and at DPS=300, and g' and g'' call
    counts equal for the other 59 degrees at DPS=300 (counted on the unmodified remez3
    for this purpose, with its two bracket-end values per root); at DPS=100 the
    30-ladder's 4,080 roots, 146,208 bisection evaluations and 17,070 Newton steps are
    the 171,438 g' calls of the baseline's profile.

CHECKED (2026-11-29)
  * 60 100: E_0 = 1/2 and E_1 = 1/8 exact at every bit; E_2 = 0.0676208992777842752693...;
    60 of 60 rows converged (largest spread 7.6e-94, at n = 11); E_n and 2n*E_2n equal
    result/ladder.tsv in every printed digit of all 60 rows (95 significant digits); the
    whole file is byte-identical to result/ladder_flint.tsv, spread column included; no
    decision left uncertified by the balls, no sqrt fallback.
  * 60 300 against the unmodified remez3.ladder(60, dps=300), run for this purpose: E_n
    and 2n*E_2n equal in every printed digit of all 60 rows (295 significant digits).
  * --audit against remez4_flint.remez_arb, bit for bit (midpoint and radius of every
    matrix entry, coefficient, level, node, spread and residual bound; every count):
    0 mismatches in 2,852,726 values for n = 0..200 at DPS=120 (the certifier's
    default), in 90,036 for n = 0..60 at DPS=100, in 90,036 for n = 0..60 at DPS=300 and
    in 29,766 for n = 0..40 at DPS=45.
  * certify_ladder_v2.py 2,3,5,10,20 120 0 - --solver=remez4 prints, apart from the
    solver's name and the two stopwatch columns, exactly what --solver=remez4_flint
    prints (all PASS, worst relative width 1.678e-113).
  * 200 300, run twice: 200 of 200 rows converged both times, 0 uncertified decisions,
    the two ladder files byte-identical; the first 60 rows are the 60 300 ladder above.

TIMING (2026-11-29; Ryzen 7 6800HS, 8 cores / 16 threads, python 3.11.15, python-flint
0.9.0 on FLINT 3.6.0, mpmath 1.3.0 pure python; perf_counter around ladder() alone)
  The baseline is the unmodified remez3.ladder, started at the same moment as a loop that
  ran this file and remez4_flint.py alternately until the baseline finished; a second
  copy of the baseline ran beside the first (the two agree to 0.3%, 0.6% and 0.1%).
  3.4 of the 16 logical CPUs were busy during the DPS=100 pairs, 4.3 during the DPS=300
  pair. Medians, with the range and the number of runs:
    ladder(30, dps=100)  remez3   72.865 s  this file  1.847 s (1.818-1.944, 18)  39.5x
                                            remez4_flint  1.857 s (1.811-1.871, 17)
    ladder(60, dps=100)  remez3  596.503 s  this file 11.393 s (11.197-11.495, 26) 52.4x
                                            remez4_flint 11.400 s (11.217-11.630, 25)
    ladder(60, dps=300)  remez3 1026.774 s  this file 44.718 s (43.319-45.126, 11) 23.0x
                                            remez4_flint 44.857 s (43.881-45.069, 11)
  Of this file's 60-ladder at DPS=100: root finding 86%, LU 7%, tables 6%, spread check
  under 1%. The speedup is smaller at 300 digits because the baseline's cost per
  evaluation is mostly interpreter overhead and grows by only 1.2 to 1.3x from 100 to
  300 digits, while the C kernel's grows by 3.5 to 3.8x.
  Wall times on this machine move with what else is running: the same 60-ladder baseline
  took 596.5 s here and 736 to 953 s in earlier sessions, and this file's 60-ladder took
  9.29 s at 100 digits and 35.5 s at 300 with nothing else running, against the 11.39 s
  and 44.72 s above. Compare only runs made at the same time.

SCALING (the run this file was written for: n <= 200 at 300 digits)
  ladder(200, dps=300) with this file, measured directly, twice: 1231.4 s with nothing
  else running and 1253.8 s beside other jobs on one to three cores, the two ladder files
  byte-identical. That is 0.34 hours. Work: 2,158 sweeps (11 per degree from n = 30),
  220,641 root refinements, 7,303,503 bisection steps (33.1 per root), 1,325,203 Newton
  steps (6.0 per root). Root finding is 74% of the time, LU 23%, tables 3%.
  Quiet runs of this file, seconds for ladder(N) (running totals inside one ladder(200)
  per precision, ladder(100) at DPS=200):
                N = 30     60     100     150      200
      DPS=100      1.5    9.1    37.5   120.2    283.0
      DPS=200      2.8   18.2    77.1
      DPS=300      4.9   35.5   156.5   520.2   1231.4
  Per sweep at DPS=300, fitted on the degrees 20..200: root finding 8.03e-5 n^1.81 s, LU
  2.69e-7 n^2.71 s, tables 8.96e-7 n^2.04 s. Fitted on the degrees 20..60 alone (n^1.74,
  n^2.77, n^1.93) and extrapolated, that model gives 1170 s for ladder(200), 5% under
  the measurement. From 100 to 300 digits the time grows like DPS^1.24 at N = 60 and
  like DPS^1.34 at N = 200.
  The unmodified remez3 was never run at that size. Its own functions, timed at 300
  digits up to n = 200 (g' 3.03 ms, g'' 6.05 ms and mp.lu_solve 20.5 s at n = 200; g'
  grows like n^1.02, lu_solve like n^2.96 above n = 60), times the work counts above
  give 9.9 hours (bisection 43%, LU 32%, Newton 22%), 28.8 times this file's time. The
  same calculation gives 21.2 times for the 60-ladder at 300 digits, where 23.0 was
  measured, so the estimate is 10 to 11 hours, 29 to 31 times this file's time, on a
  machine with nothing else to do.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)                 # python -I drops the script's own directory
sys.dont_write_bytecode = True           # importing the siblings must not add files to code/

import time                                                             # noqa: E402

import mpmath as mp                                                     # noqa: E402
from flint import acb, arb, arb_mat, arb_poly, ctx                      # noqa: E402

from remez3 import cheb_seeds, warm_seeds                               # noqa: E402

GUARD_BITS = 32          # minimum guard over mp.mp.prec; see PRECISION above
LIMB_BITS = 64
SOLVER = "approx"        # FLINT's floating-point LU; see MOVED TO FLINT above

RUN = os.path.dirname(HERE)
CANONICAL = (60, 100)                           # the case result/ladder.tsv was produced at
OUT_CANONICAL = os.path.join(RUN, "result", "ladder_remez4.tsv")
ORACLE = os.path.join(RUN, "result", "ladder.tsv")
FLINT_TSV = os.path.join(RUN, "result", "ladder_flint.tsv")   # remez4_flint's ladder
E2_CERTIFIED = "0.0676208992777842752693"       # Arb-certified; a string has no precision to lose

STATS = {
    "sweeps": 0, "roots": 0, "bisection_steps": 0, "newton_steps": 0,
    "uncertified_signs": 0, "uncertified_comparisons": 0, "uncertified_g2": 0,
    "uncertified_spread": 0, "sqrt_fallbacks": 0,
    "t_build": 0.0, "t_solve": 0.0, "t_extrema": 0.0, "t_spread": 0.0,
}

# Constants. Built by setup(), never at import: an mp.mpf() made before mp.mp.dps is
# set is a 15-digit number, and an arb made before ctx.prec is set a 53-bit one.
_KEY = None
ZERO = ONE = TWO = FOUR = HALF = None
TOL = COARSE = CONVERGED = ACCEPT = None


def flint_prec():
    """Arb working precision for the current mp.mp.prec: guard, then up to a limb."""
    return -(-(mp.mp.prec + GUARD_BITS) // LIMB_BITS) * LIMB_BITS


def setup(dps):
    """Set mp.mp.dps and ctx.prec, then build the constants at those precisions."""
    global _KEY, ZERO, ONE, TWO, FOUR, HALF, TOL, COARSE, CONVERGED, ACCEPT
    mp.mp.dps = dps
    prec = flint_prec()
    ctx.prec = prec
    if _KEY == (dps, mp.mp.prec, prec):
        return
    ZERO, ONE, TWO, FOUR = arb(0), arb(1), arb(2), arb(4)
    HALF = ONE / TWO                                    # exact
    # thresholds exactly as remez3 builds them; arb(mpf) copies mantissa and exponent
    TOL = arb(mp.mpf(10) ** (-(dps - 6)))               # Newton step
    COARSE = arb(mp.mpf(10) ** (-12))                   # bisection width
    CONVERGED = arb(mp.mpf(10) ** (-(dps - 10)))        # exchange loop
    ACCEPT = arb(mp.mpf(10) ** (-(dps - 12)))           # ladder row
    assert HALF.is_exact() and TOL.is_exact() and COARSE.is_exact()
    assert CONVERGED.is_exact() and ACCEPT.is_exact()
    assert ctx.prec >= mp.mp.prec + GUARD_BITS
    _KEY = (dps, mp.mp.prec, prec)


def to_mpf(x):
    """Midpoint of an arb as an mpf, rounded to nearest at mp.mp.prec."""
    return mp.mpf(x.mid()._mpf_)


# ------------------------------------------------- comparisons with float semantics

def _sign(x):
    """Sign (-1, 0, 1) of the float the baseline would hold: the midpoint of x.

    Certified when the ball excludes zero or is exactly zero; otherwise counted.
    """
    if x > ZERO:
        return 1
    if x < ZERO:
        return -1
    if x.is_zero():
        return 0
    if not x.is_finite():
        raise ArithmeticError("non-finite value in a sign test")
    STATS["uncertified_signs"] += 1
    m = x.mid()
    return 1 if m > ZERO else (-1 if m < ZERO else 0)


def _gt(x, y):
    """x > y as the baseline's floats decide it; certified when the balls decide it."""
    if x > y:
        return True
    if x <= y:
        return False
    if not (x.is_finite() and y.is_finite()):
        raise ArithmeticError("non-finite value in a comparison")
    STATS["uncertified_comparisons"] += 1
    return bool(x.mid() > y.mid())


def _lt(x, y):
    return _gt(y, x)


# --------------------------------------------------------------------- polynomials

def dcoef(c):
    """Chebyshev coefficients (in t on [0,1]) of p'(t). remez.dcoef, verbatim, in arb."""
    n = len(c) - 1
    if n == 0:
        return [arb(0)]
    b = [ZERO] * (n + 2)
    for k in range(n, 0, -1):
        b[k - 1] = b[k + 1] + c[k] * (2 * k)
    b[0] = b[0] * HALF
    return [x * 2 for x in b[:n]]


def cheb_2T(t, n):
    """[2*T_k(2t-1) for k = 0..n], by the doubling identities.

    With D_k = 2 T_k:  D_2k = D_k^2 - 2  and  D_2k+1 = D_k D_k+1 - D_1.
    """
    x = t * FOUR - TWO                                  # D_1 = 2(2t - 1)
    D = [TWO, x]
    app = D.append
    for k in range(1, n // 2 + 1):
        dk = D[k]
        app(dk * dk - TWO)
        app(dk * D[k + 1] - x)
    return D[:n + 1]


def unit_point(s):
    """z = w^2 with w = s + i sqrt(1 - s^2): T_k(2 s^2 - 1) = Re(z^k) for s in [0,1]."""
    c2 = ONE - s * s
    if not (c2 > ZERO):                                 # not certainly positive
        if not c2.is_zero():
            STATS["sqrt_fallbacks"] += 1
        c2 = c2.nonnegative_part()                      # the true 1 - s^2 is >= 0
    w = acb(s, c2.sqrt())
    return w * w


def gprime(G1, s):
    """g'(s) = 1 - 2 s p'(s^2), with G1 = arb_poly(-2 * dcoef(c))."""
    return ONE + s * G1(unit_point(s)).real


# ------------------------------------------------------------------- linear system

def build_system(n, u):
    """Exchange matrix and right-hand side for the nodes u (exact, in s).

    Row i is [T_0 .. T_n at t_i = u_i^2, (-1)^i]. The right-hand side sqrt(t_i) is
    u_i itself (the baseline's mp.sqrt(x*x) is exactly x). Also returns the t_i, for
    the duplicate-node guard. The rows of t = 0 and t = 1, which never move, are
    written down: cheb_2T gives exactly 2 (-1)^k and exactly 2 there.
    """
    m = n + 2
    minus_two = -TWO
    flat, ts = [], []
    for i, s in enumerate(u):
        t = s * s
        ts.append(t)
        if i == 0 and t.is_zero():                      # t = 0: 2 T_k(-1) = 2 (-1)^k
            flat.extend(([TWO, minus_two] * (n // 2 + 1))[:n + 1])
        elif i == m - 1 and t == ONE:                   # t = 1 (certain): 2 T_k(1) = 2
            flat.extend([TWO] * (n + 1))
        else:
            flat.extend(cheb_2T(t, n))
        flat.append(TWO if i % 2 == 0 else minus_two)
    return arb_mat(m, m, flat) * HALF, arb_mat(m, 1, list(u)), ts  # * 1/2 is exact


def solve_remez_system(A, rhs):
    """Solve sum_k c_k T_k(2t_i-1) + (-1)^i h = sqrt(t_i) for c (n+1 values) and h.

    Floating-point LU at ctx.prec on the midpoints, as mp.lu_solve does at
    mp.prec + 10. Raises ZeroDivisionError on a zero pivot.
    """
    m = A.nrows()
    sol = A.solve(rhs, algorithm=SOLVER)
    y = [sol[k, 0].mid() for k in range(m)]
    return y[:m - 1], y[m - 1]


def h_error_bound(A, rhs, c, h, u):
    """Rigorous bound on |h_exact - h| for the system at the exact nodes u, or None.

    The divided-difference weights w_i = 1 / prod_{j != i} (x_i - x_j) annihilate every
    polynomial of degree <= n and alternate in sign for increasing x_i, so
    h = sum_i w_i f_i / sum_i w_i (-1)^i = sum_i mu_i f_i with sum_i |mu_i| = 1. The
    exact solution therefore differs from (c, h) in its last component by
    sum_i mu_i r_i with r = f - A (c, h), which is at most max_i |r_i| in size.
    """
    m = len(u)
    if not all(u[i] < u[i + 1] for i in range(m - 1)):      # exact numbers: decidable
        return None
    r = rhs - A * arb_mat(m, 1, list(c) + [h])
    bound = ZERO
    for i in range(m):
        ri = abs(r[i, 0]).upper()
        if not ri.is_finite():
            return None
        if ri > bound:
            bound = ri
    return bound


# -------------------------------------------------------------------- root finding

def find_extrema_fast(c, u, dps):
    """remez3.find_extrema_fast: bracket, bisect to 1e-12, Newton polish. Same logic.

    c: exact Chebyshev coefficients of p. u: the alternation set in s, exact, with
    u[0] = 0 and u[-1] = 1. Returns the n refined interior extrema as exact numbers.
    """
    setup(dps)
    zero, one, half = ZERO, ONE, HALF
    tol, coarse = TOL, COARSE
    cd = dcoef(c)
    cdd = dcoef(cd)
    n = len(u) - 2
    G1 = arb_poly([x * (-2) for x in cd])                   # -2 p'   (exact scaling)
    G2 = arb_poly([x * (-4) for x in cdd])                  # -4 p''  (exact scaling)

    # bracket ends: b of root j is a of root j+1, so n+1 values of g' instead of 2n
    ends = [(u[j] + u[j + 1]) * half for j in range(n + 1)]
    signs = [_sign(gprime(G1, x)) for x in ends]

    out = []
    bis = newton = 0
    for j in range(1, n + 1):
        a, b = ends[j - 1], ends[j]
        sa = signs[j - 1]
        s = u[j]
        if sa * signs[j] < 0:                               # fa * fb < 0
            steps = 0
            while steps < 80:
                w = b - a
                if not (w > coarse) and not _gt(w, coarse):         # (b - a) > coarse
                    break
                m = (a + b) * half
                z = acb(m, (one - m * m).sqrt())
                fm = one + m * G1(z * z).real               # g'(m), as in gprime()
                if fm > zero:
                    sm = 1
                elif fm < zero:
                    sm = -1
                else:                                       # zero, uncertain, or nan
                    if not fm.is_finite():
                        fm = gprime(G1, m)
                    sm = _sign(fm)
                    if sm == 0:                             # fm == 0
                        break
                if sm != sa:                                # fa * fm < 0
                    b = m
                else:
                    a = m
                steps += 1
            bis += steps
            s = ((a + b) * half).mid()
        lo, hi = u[j - 1], u[j + 1]
        for _ in range(40):                                 # Newton
            ss = s * s                                      # squared once: z and g''
            c2 = one - ss                                   # unit_point(s), inline
            if not (c2 > zero):
                if not c2.is_zero():
                    STATS["sqrt_fallbacks"] += 1
                c2 = c2.nonnegative_part()
            z = acb(s, c2.sqrt())
            z = z * z
            q1 = G1(z).real                                 # -2 p'(s^2), used twice
            g1 = one + s * q1                               # g'(s)
            g2 = q1 + ss * G2(z).real                       # g''(s)
            if not (g2 > zero or g2 < zero):
                if not g2.is_finite():
                    raise ArithmeticError("non-finite g'' in Newton")
                g2 = g2.mid()
                if g2.is_zero():                            # g2 == 0
                    break
                STATS["uncertified_g2"] += 1
                g1 = g1.mid()
            s2 = (s - g1 / g2).mid()
            if not (lo < s2 < hi):
                break
            done = _lt(abs(s2 - s), tol)
            s = s2
            newton += 1
            if done:
                break
        out.append(s)
    STATS["roots"] += n
    STATS["bisection_steps"] += bis
    STATS["newton_steps"] += newton
    return out


find_extrema = find_extrema_fast


# ------------------------------------------------------------------- exchange loop

def remez_arb(n, seeds_s, dps, iters=40):
    """remez3.remez_n in Arb. Returns a dict; remez_n() wraps it in remez3's tuple.

    c, h, u and spread are exact arb (the floats of the algorithm). h_bound is the
    rigorous bound on |h_exact - h| for the last system solved; spread_certified says
    whether the last convergence test was decided by the balls or by the midpoints.
    """
    setup(dps)
    clock = time.perf_counter
    u = [ZERO] + [arb(mp.mpf(x)) for x in sorted(seeds_s)] + [ONE]
    res = {"c": None, "h": None, "u": u, "spread": ONE, "err": None,
           "h_bound": None, "spread_certified": False, "sweeps": 0}
    t0 = clock()
    A, rhs, ts = build_system(n, u)
    STATS["t_build"] += clock() - t0
    solved = None                                           # the last system solved
    for _ in range(iters):
        # guard: a duplicated node makes the exchange matrix singular
        for i in range(1, n + 2):
            d = ts[i] - ts[i - 1]
            if not (d > ZERO) and not _gt(d, ZERO):         # pts_t[i] - pts_t[i-1] <= 0
                res.update(c=None, h=None, u=u, spread=ONE, err="duplicate node")
                return res
        t0 = clock()
        try:
            c, h = solve_remez_system(A, rhs)
        except ZeroDivisionError:
            res.update(c=None, h=None, u=u, spread=ONE, err="singular system")
            return res
        t1 = clock()
        STATS["t_solve"] += t1 - t0
        STATS["sweeps"] += 1
        res["sweeps"] += 1
        res.update(c=c, h=h)
        solved = (A, rhs, c, h, u)
        if n == 0:
            res.update(spread=ZERO, spread_certified=True)
            break
        new_in = find_extrema(c, u, dps)
        t2 = clock()
        STATS["t_extrema"] += t2 - t1
        u_new = [ZERO] + sorted(new_in) + [ONE]
        # one table per new node: p at the new nodes now, the next system's rows after
        A, rhs, ts = build_system(n, u_new)
        t3 = clock()
        STATS["t_build"] += t3 - t2
        p = A * arb_mat(n + 2, 1, c + [ZERO])               # sum_k c_k T_k(t_i)
        errs = [abs(rhs[i, 0] - p[i, 0]) for i in range(n + 2)]     # |sqrt(t_i) - p(t_i)|
        mids = [e.mid() for e in errs]
        lo, hi = min(mids), max(mids)
        spread = ((hi - lo) / hi).mid() if hi > ZERO else ONE
        u = u_new
        converged = bool(spread < CONVERGED)                # exact numbers
        # was that decision rigorous? enclose the true spread and ask again
        ball_lo = ball_hi = errs[0]
        for e in errs[1:]:
            ball_lo = ball_lo.min(e)
            ball_hi = ball_hi.max(e)
        ball = (ball_hi - ball_lo) / ball_hi if ball_hi > ZERO else None
        certified = ball is not None and bool(ball < CONVERGED if converged
                                              else ball >= CONVERGED)
        if not certified:
            STATS["uncertified_spread"] += 1
        res.update(u=u, spread=spread, spread_certified=certified)
        STATS["t_spread"] += clock() - t3
        if converged:
            break
    if solved is not None:                                  # a report, not a decision
        res["h_bound"] = h_error_bound(*solved)
    return res


def remez_n(n, seeds_s, dps, iters=40):
    """Drop-in for remez3.remez_n: (c, h, u, spread, err), all mpmath, rounded to dps."""
    r = remez_arb(n, seeds_s, dps, iters)
    u = [to_mpf(x) for x in r["u"]]
    if r["err"] is not None:
        return None, None, u, mp.mpf(1), r["err"]
    return ([to_mpf(x) for x in r["c"]], to_mpf(r["h"]), u, to_mpf(r["spread"]), None)


def ladder(nmax, dps=80, warm=True, report_every=5, rowfile=None, details=None,
           rungs=None):
    """remez3.ladder. rows[n] = (c, |h|, u, spread) in mpmath, as there.

    details, if given, is a dict that receives the Arb-side record of each row.
    rungs, if given, is a list that receives the work counts and stopwatch readings of
    each degree: (n, sweeps, root refinements, bisection steps, Newton steps, seconds,
    extrema, solve, tables, spread check).
    """
    setup(dps)
    rows, prev_inner = {}, None
    print(f"  {'n':>4}  {'E_n(sqrt t)':<30}  {'2n*E_2n':<32}  {'spread':<10} note",
          flush=True)
    fh = open(rowfile, "w", encoding="utf-8", newline="\n") if rowfile else None

    def accept(r):
        return r["err"] is None and bool(r["spread"] < ACCEPT)     # exact numbers

    def keep(n, r):
        u = [to_mpf(x) for x in r["u"]]
        rows[n] = ([to_mpf(x) for x in r["c"]], abs(to_mpf(r["h"])), u,
                   to_mpf(r["spread"]))
        if details is not None:
            details[n] = r
        return u[1:-1]

    for n in range(1, nmax + 1):
        t_rung = time.perf_counter()
        before = dict(STATS)
        seeds = warm_seeds(n, prev_inner) if warm else cheb_seeds(n)
        r = remez_arb(n, seeds, dps)
        if accept(r):
            prev_inner = keep(n, r)
            note = ""
        else:
            note = f"FAILED ({r['err'] or 'spread ' + mp.nstr(to_mpf(r['spread']), 3)})"
            # retry cold before giving up
            r = remez_arb(n, cheb_seeds(n), dps)
            if accept(r):
                prev_inner = keep(n, r)
                note += " -> recovered cold"
            else:
                note += " -> cold also failed"
                prev_inner = None
        E = rows[n][1] if n in rows else mp.mpf("nan")
        sp = to_mpf(r["spread"])
        if fh:
            fh.write(f"{n}\t{mp.nstr(E, dps - 5)}\t{mp.nstr(2 * n * E, dps - 5)}"
                     f"\t{mp.nstr(sp, 4)}\t{note}\n")
            fh.flush()
        if n <= 4 or n % report_every == 0 or n == nmax or note:
            print(f"  {n:>4}  {mp.nstr(E, 22):<30}  {mp.nstr(2 * n * E, 24):<32}"
                  f"  {mp.nstr(sp, 3):<10} {note}", flush=True)
        if rungs is not None:
            rungs.append((n, STATS["sweeps"] - before["sweeps"],
                          STATS["roots"] - before["roots"],
                          STATS["bisection_steps"] - before["bisection_steps"],
                          STATS["newton_steps"] - before["newton_steps"],
                          time.perf_counter() - t_rung,
                          STATS["t_extrema"] - before["t_extrema"],
                          STATS["t_solve"] - before["t_solve"],
                          STATS["t_build"] - before["t_build"],
                          STATS["t_spread"] - before["t_spread"]))
    if fh:
        fh.close()
    return rows


# ------------------------------------------------------------------------ checking

def digits_agree(a, b, dps):
    """Significant decimal digits to which two decimal strings agree (inf if equal)."""
    with mp.workdps(dps + 30):                      # raised: every printed digit survives
        x, y = mp.mpf(a), mp.mpf(b)
        if not (mp.isfinite(x) and mp.isfinite(y)) or y == 0:
            return 0.0
        if x == y:
            return float("inf")
        return float(-mp.log10(abs(x - y) / abs(y)))


def read_lines(path):
    with open(path, "rb") as fh:                    # read-only, always
        raw = fh.read()
    lines = raw.decode("utf-8").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return raw, lines


def check_against(path, reference, dps, nmax):
    """Compare E_n and 2n*E_2n of a ladder file with a reference file. Reads both.

    Returns (rows compared, worst agreement in significant digits, its (n, column),
    rows identical in both columns, whole files byte-identical).
    """
    raw, mine = read_lines(path)
    ref_raw, ref = read_lines(reference)
    m = min(nmax, len(mine), len(ref))
    worst, where, same = float("inf"), None, 0
    for a, b in zip((ln.split("\t") for ln in mine[:m]), (ln.split("\t") for ln in ref[:m])):
        same += a[:3] == b[:3]
        for col in (1, 2):
            agree = digits_agree(a[col], b[col], dps) if a[0] == b[0] else 0.0
            if agree < worst:
                worst, where = agree, (a[0], col)
    return m, worst, where, same, raw == ref_raw


def system_times():
    """(idle, total) CPU-seconds over all logical CPUs since boot, or None off Windows.

    Only for the line that says how busy the machine was during a timed ladder: this
    code runs up to 2.3x slower when the other CPUs are busy, so a wall time means
    little without it. Read once before and once after the ladder, never inside it.
    """
    try:
        import ctypes
        from ctypes import wintypes
        idle, kern, user = wintypes.FILETIME(), wintypes.FILETIME(), wintypes.FILETIME()
        if not ctypes.windll.kernel32.GetSystemTimes(
                ctypes.byref(idle), ctypes.byref(kern), ctypes.byref(user)):
            return None
        sec = [((ft.dwHighDateTime << 32) | ft.dwLowDateTime) / 1e7 for ft in (idle, kern, user)]
        return sec[0], sec[1] + sec[2]              # kernel time includes idle time
    except Exception:
        return None


def same_ball(x, y):
    """Two arb are the same ball: same midpoint and same radius, bit for bit."""
    if x is None or y is None:
        return x is y
    return bool(x.mid() == y.mid()) and bool(x.rad() == y.rad())


def audit_against_flint(nmax, dps):
    """Run remez4_flint's exchange loop beside this file's, degree by degree, on the
    same seeds, and require identical results bit for bit: the first exchange matrix
    (every entry, midpoint and radius), c, h, the nodes, the spread, the residual bound,
    the error flag, and the sweep / bisection / Newton counts. Returns the mismatches.
    """
    import remez4_flint as F                        # the verified candidate, unmodified
    setup(dps)
    F.setup(dps)
    counted = ("sweeps", "roots", "bisection_steps", "newton_steps", "uncertified_signs",
               "uncertified_comparisons", "uncertified_g2", "uncertified_spread",
               "sqrt_fallbacks")
    bad, compared, prev_inner = [], 0, None

    def one(n, seeds, label):
        nonlocal compared
        u0 = [ZERO] + [arb(mp.mpf(x)) for x in sorted(seeds)] + [ONE]
        A, rhs, ts = build_system(n, u0)
        FA, Frhs, Fts = F.build_system(n, u0)
        cells = (n + 2) * (n + 2)
        if not (all(same_ball(x, y) for x, y in zip(A.entries(), FA.entries()))
                and all(same_ball(x, y) for x, y in zip(rhs.entries(), Frhs.entries()))
                and all(same_ball(x, y) for x, y in zip(ts, Fts))
                and len(A.entries()) == len(FA.entries()) == cells):
            bad.append((n, label, "exchange matrix"))
        mine0, ref0 = dict(STATS), dict(F.STATS)
        mine = remez_arb(n, seeds, dps)
        ref = F.remez_arb(n, seeds, dps)
        for key in ("err", "sweeps", "spread_certified"):
            if mine[key] != ref[key]:
                bad.append((n, label, key))
        if (mine["c"] is None) != (ref["c"] is None) or (
                mine["c"] is not None and not (
                    len(mine["c"]) == len(ref["c"])
                    and all(same_ball(x, y) for x, y in zip(mine["c"], ref["c"])))):
            bad.append((n, label, "coefficients"))
        for key in ("h", "spread", "h_bound"):
            if not same_ball(mine[key], ref[key]):
                bad.append((n, label, key))
        if not (len(mine["u"]) == len(ref["u"])
                and all(same_ball(x, y) for x, y in zip(mine["u"], ref["u"]))):
            bad.append((n, label, "nodes"))
        for key in counted:
            if STATS[key] - mine0[key] != F.STATS[key] - ref0[key]:
                bad.append((n, label, "count of " + key))
        compared += cells + 3 * (n + 2) + (n + 1) + 6 + len(counted)
        return mine

    r = one(0, cheb_seeds(0), "anchor")
    for n in range(1, nmax + 1):
        r = one(n, warm_seeds(n, prev_inner), "warm")
        ok = r["err"] is None and bool(r["spread"] < ACCEPT)
        if not ok:
            r = one(n, cheb_seeds(n), "cold")
            ok = r["err"] is None and bool(r["spread"] < ACCEPT)
        prev_inner = [to_mpf(x) for x in r["u"]][1:-1] if ok else None
        if n % 20 == 0 or n == nmax:
            print(f"      ... audited n <= {n}: {len(bad)} mismatches", flush=True)
    return bad, compared


# ---------------------------------------------------------------------------- main

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")      # console is cp1252
    # -I ignores the environment, so everything comes from argv
    pos = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    NMAX = int(pos[0]) if len(pos) > 0 else 40
    DPS = int(pos[1]) if len(pos) > 1 else 80
    OUT = OUT_CANONICAL if (NMAX, DPS) == CANONICAL else os.path.join(
        RUN, "result", f"ladder_remez4_n{NMAX}_dps{DPS}.tsv")
    for a in flags:
        if a.startswith("--out="):
            OUT = a[len("--out="):]
        elif a != "--audit":
            sys.exit(f"unknown flag {a}\n{__doc__}")
    setup(DPS)
    BETA = mp.mpf("0.28016949902386913303643649123067200004248213981236")
    CHECKS = []

    def need(cond, msg):
        CHECKS.append(bool(cond))
        print(f"  [{'ok' if cond else 'FAIL'}] {msg}", flush=True)

    print(f"remez4  nmax={NMAX}  dps={DPS}  mp.prec={mp.mp.prec}  "
          f"flint ctx.prec={ctx.prec} (guard {ctx.prec - mp.mp.prec} bits)  "
          f"solver={SOLVER}  started {time.strftime('%Y-%m-%d %H:%M:%S')}")

    if "--audit" in flags:
        print("Audit against remez4_flint.remez_arb, same seeds, bit for bit:")
        t_start = time.perf_counter()
        bad, compared = audit_against_flint(NMAX, DPS)
        for item in bad[:20]:
            print(f"      MISMATCH n={item[0]} ({item[1]} start): {item[2]}")
        need(not bad, f"degrees 0..{NMAX} at dps={DPS}: {compared} values and counts "
                      f"compared, {len(bad)} mismatches   "
                      f"({time.perf_counter() - t_start:.1f}s)")
        sys.exit(0 if all(CHECKS) else 1)

    print("Anchors first (must be exact): E_0 = 1/2, E_1 = 1/8.")
    anchors_exact = True
    for n, want in ((0, mp.mpf(1) / 2), (1, mp.mpf(1) / 8)):
        r = remez_arb(n, cheb_seeds(n), DPS)
        h = abs(to_mpf(r["h"])) if r["err"] is None else mp.mpf("nan")
        ok = bool(h == want)                                # as the baseline holds it
        in_arb = r["err"] is None and bool(abs(r["h"]) == arb(want))    # every bit
        anchors_exact = anchors_exact and ok and in_arb
        print(f"  n={n}: h={mp.nstr(h, 24)}  want {mp.nstr(want, 6)}  "
              f"err={mp.nstr(abs(h - want), 4)}  err_flag={r['err']}  "
              f"exact at mp.prec: {ok}  exact at ctx.prec: {in_arb}")
    print()

    for k in STATS:
        STATS[k] = type(STATS[k])(0)
    details, rungs = {}, []
    load_start = system_times()
    cpu_start = time.process_time()
    t_start = time.perf_counter()
    rows = ladder(NMAX, dps=DPS, rowfile=OUT, details=details, rungs=rungs)
    seconds = time.perf_counter() - t_start
    cpu_seconds = time.process_time() - cpu_start
    load_end = system_times()
    assert mp.mp.dps == DPS and ctx.prec == flint_prec(), "the working precision moved"

    print()
    print(f"  ladder({NMAX}, dps={DPS}) wall seconds: {seconds:.3f}   "
          f"(process CPU seconds: {cpu_seconds:.3f})")
    if load_start and load_end and load_end[1] > load_start[1]:
        ncpu = os.cpu_count() or 1
        busy = ncpu * (1 - (load_end[0] - load_start[0]) / (load_end[1] - load_start[1]))
        print(f"  machine during the ladder: {busy:.1f} of {ncpu} logical CPUs busy on average, "
              f"this process included")
    print(f"  rows converged: {len(rows)} of {NMAX}")
    print(f"  wrote {OUT}")
    if NMAX in rows:
        f = 2 * NMAX * rows[NMAX][1]
        print(f"  2n*E_2n at n={NMAX}: {mp.nstr(f, 32)}")
        print(f"  beta (published 50)  : {mp.nstr(BETA, 32)}")
        print(f"  difference           : {mp.nstr(f - BETA, 8)}")
        print(f"  1/n^2 for scale      : {mp.nstr(mp.mpf(1) / NMAX**2, 6)}")
    print(f"  work: {STATS['sweeps']} sweeps, {STATS['roots']} root refinements, "
          f"{STATS['bisection_steps']} bisection steps, {STATS['newton_steps']} Newton steps")
    print(f"  seconds: extrema {STATS['t_extrema']:.3f}, solve {STATS['t_solve']:.3f}, "
          f"matrix build {STATS['t_build']:.3f}, spread check {STATS['t_spread']:.3f}")
    print(f"  decisions not certified by ball arithmetic (taken on midpoints): "
          f"signs {STATS['uncertified_signs']}, comparisons "
          f"{STATS['uncertified_comparisons']}, g'' {STATS['uncertified_g2']}, "
          f"spread tests {STATS['uncertified_spread']}; sqrt fallbacks "
          f"{STATS['sqrt_fallbacks']}")
    bounds = [(float(d["h_bound"] / abs(d["h"])), n) for n, d in details.items()
              if d["h_bound"] is not None and not d["h"].is_zero()]
    if bounds:
        worst_b, at = max(bounds)
        print(f"  linear solve: |h_exact - h| / |h| <= {worst_b:.3e} at worst (n={at}), "
              f"rigorous residual bound, {len(bounds)} of {len(details)} rows bounded")
    print(f"  anchors exact: {anchors_exact}")

    print("\nRUNGS  one line per degree: work counts, then wall seconds (the stopwatches "
          "are inside the timed region)")
    print("n\tsweeps\troots\tbisections\tnewton\tseconds\textrema\tsolve\ttables\tspread_check")
    for n, sweeps, nroots, nbis, nnewton, dt, ext, sol, tab, spr in rungs:
        print(f"{n}\t{sweeps}\t{nroots}\t{nbis}\t{nnewton}\t{dt:.4f}\t{ext:.4f}\t{sol:.4f}"
              f"\t{tab:.4f}\t{spr:.4f}")

    print("\nCHECK")
    _, lines = read_lines(OUT)
    fields = [ln.split("\t") for ln in lines]
    accept = mp.mpf(10) ** (-(DPS - 12))
    need(anchors_exact, "E_0 == 1/2 and E_1 == 1/8 exactly, at mp.prec and at ctx.prec")
    if NMAX >= 1:
        need(1 in rows and rows[1][1] == mp.mpf(1) / 8 and fields[0][1:3] == ["0.125", "0.25"],
             "ladder row 1 is E_1 = 0.125 and 2n*E_2n = 0.25, exactly")
    if NMAX >= 2 and DPS >= 30:
        e2 = fields[1][1] if len(fields) > 1 else "missing"
        need(e2.startswith(E2_CERTIFIED), f"E_2 = {E2_CERTIFIED}... to every digit shown")
    converged = sum(1 for i, row in enumerate(fields, start=1)
                    if len(row) == 5 and row[0] == str(i) and row[4] == "" and i in rows
                    and mp.mpf(row[3]) < accept)
    need(converged == NMAX == len(fields),
         f"{converged} of {NMAX} rows converged: spread < 1e-{DPS - 12}, no notes")
    uncertified = sum(STATS[k] for k in ("uncertified_signs", "uncertified_comparisons",
                                         "uncertified_g2", "uncertified_spread",
                                         "sqrt_fallbacks"))
    print(f"  [{'ok' if uncertified == 0 else '!!'}] decisions the balls could not certify "
          f"(taken on midpoints) and sqrt fallbacks: {uncertified}   (reported; not a "
          f"pass/fail check)")
    agreement = "not compared"
    if DPS == CANONICAL[1] and os.path.exists(ORACLE):
        m, worst, where, same, _ = check_against(OUT, ORACLE, DPS, NMAX)
        agreement = (f"all {DPS - 5} printed" if worst == float("inf")
                     else f"{worst:.1f} (n={where[0]}, column {where[1] + 1})")
        need(worst >= 90, f"rows 1..{m} agree with result/ladder.tsv to >= 90 "
                          f"significant digits: worst row {agreement} digits; "
                          f"{same} rows identical in E_n and 2n*E_2n")
    else:
        print(f"  [--] the oracle is dps={CANONICAL[1]}; row comparison skipped")
    if (NMAX, DPS) == CANONICAL and os.path.exists(FLINT_TSV):
        m, worst, where, same, ident = check_against(OUT, FLINT_TSV, DPS, NMAX)
        print(f"  [{'ok' if ident else '!!'}] result/ladder_flint.tsv (remez4_flint's own "
              f"ladder): {same} of {m} rows identical in E_n and 2n*E_2n; whole file "
              f"byte-identical, spread column included: {ident}   (reported; not a "
              f"pass/fail check)")
    print(f"\nRESULT nmax={NMAX} dps={DPS} seconds={seconds:.3f} cpu_seconds={cpu_seconds:.3f} "
          f"rows_converged={converged}/{NMAX} checks_passed={all(CHECKS)} "
          f"worst_row_digits={agreement} uncertified_decisions={uncertified}", flush=True)
    if not all(CHECKS):
        sys.exit(1)
