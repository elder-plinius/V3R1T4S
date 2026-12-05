"""Remez v2. v1 self-tested exactly at n = 0 and n = 1 but hit a numerically
singular system at n = 5: unguarded Newton from independent seeds let two interior
extrema converge to the same root, which duplicates a row of the exchange matrix.

Two fixes, both of them the standard cure:

* Bracketed root finding. The interior extrema are the roots of
  g'(s) = 1 - 2 s p'(s^2). Each is isolated in its own bracket built from midpoints
  of the current alternation set, g' is checked to change sign across that bracket,
  and the root is found by bisection and then polished by Newton. A root can no
  longer escape into its neighbour's bracket.
* Progressive seeding (the bank's angle 1). Degree n is seeded from the converged
  alternation set of degree n-1 plus one new point near s = 0, which is the end the
  oscillations crowd toward because of the singularity of sqrt at the origin.
"""
import os
import sys

# python -I (isolated) drops the script's own directory from sys.path, so a sibling
# module will not import. Re-add this run's code/ directory only - it holds our own
# files, not fetched data, so this does not weaken the reason -I is used elsewhere.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mpmath as mp                                                    # noqa: E402

from remez import cheb_T_dT, dcoef, p_eval, solve_remez_system          # noqa: E402,F401


def gprime(cd, s):
    """g'(s) = 1 - 2 s p'(s^2)."""
    return 1 - 2 * s * (p_eval(cd, s * s) if len(cd) else mp.mpf(0))


def gsecond(cd, cdd, s):
    t = s * s
    pp = p_eval(cd, t) if len(cd) else mp.mpf(0)
    ppp = p_eval(cdd, t) if len(cdd) else mp.mpf(0)
    return -2 * pp - 4 * t * ppp


def find_extrema(c, u, dps):
    """Refine interior extrema in s, each inside its own bracket.

    u is the current alternation set in s, with u[0] = 0 and u[-1] = 1.
    """
    cd = dcoef(c)
    cdd = dcoef(cd)
    n = len(u) - 2
    tol = mp.mpf(10) ** (-(dps - 6))
    out = []
    for j in range(1, n + 1):
        a = (u[j - 1] + u[j]) / 2
        b = (u[j] + u[j + 1]) / 2
        fa, fb = gprime(cd, a), gprime(cd, b)
        if fa * fb < 0:
            for _ in range(8 * dps):                  # bisection: rigorous bracket
                m = (a + b) / 2
                fm = gprime(cd, m)
                if fm == 0 or (b - a) < tol:
                    break
                if fa * fm < 0:
                    b, fb = m, fm
                else:
                    a, fa = m, fm
            s = (a + b) / 2
        else:
            s = u[j]                                   # no sign change: fall back
        for _ in range(60):                            # Newton polish
            g1 = gprime(cd, s)
            g2 = gsecond(cd, cdd, s)
            if g2 == 0:
                break
            step = g1 / g2
            s2 = s - step
            if not (u[j - 1] < s2 < u[j + 1]):
                break
            if abs(s2 - s) < tol:
                s = s2
                break
            s = s2
        out.append(s)
    return out


def remez_n(n, seeds_s, dps, iters=80, verbose=False):
    mp.mp.dps = dps
    u = [mp.mpf(0)] + [mp.mpf(x) for x in sorted(seeds_s)] + [mp.mpf(1)]
    c = h = None
    spread = mp.mpf(1)
    for it in range(iters):
        pts_t = [x * x for x in u]
        c, h = solve_remez_system(n, pts_t)
        if n == 0:
            spread = mp.mpf(0)
            break
        new_in = find_extrema(c, u, dps)
        u = [mp.mpf(0)] + sorted(new_in) + [mp.mpf(1)]
        errs = [abs(mp.sqrt(x * x) - p_eval(c, x * x)) for x in u]
        lo, hi = min(errs), max(errs)
        spread = (hi - lo) / hi if hi > 0 else mp.mpf(1)
        if verbose and (it < 3 or it % 10 == 0):
            print(f"      iter {it:>3} spread={mp.nstr(spread, 4)}")
        if spread < mp.mpf(10) ** (-(dps - 10)):
            break
    return c, h, u, spread


def ladder(nmax, dps=80, verbose=False):
    """Walk n = 1..nmax, each seeded from the previous converged alternation set."""
    seeds = [mp.mpf(1) / 2]                            # the exact n=1 interior point
    rows = {}
    for n in range(1, nmax + 1):
        c, h, u, sp = remez_n(n, seeds, dps, verbose=verbose)
        rows[n] = (c, abs(h), u, sp)
        inner = u[1:-1]
        # seed degree n+1: keep these, add one more near zero (geometric)
        new = [inner[0] / 4] + list(inner) if inner else [mp.mpf(1) / 2]
        seeds = new
    return rows


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    DPS = 80
    mp.mp.dps = DPS

    print("Re-checking the exact anchors with v2, then climbing the ladder.")
    rows = ladder(2, dps=DPS)
    print(f"  n=1 h = {mp.nstr(rows[1][1], 25)} (exact 0.125), "
          f"points t = {[mp.nstr(x*x, 10) for x in rows[1][2]]}")

    NMAX = 40
    rows = ladder(NMAX, dps=DPS)
    print()
    print(f"  {'n':>4}  {'2n*E_2n':<34}  {'spread':<10}  interior pts min(s)")
    bad = 0
    for n in range(1, NMAX + 1):
        c, E, u, sp = rows[n]
        f = 2 * n * E
        smin = mp.nstr(u[1], 6) if len(u) > 2 else "-"
        flag = "" if sp < mp.mpf(10) ** (-(DPS - 12)) else "   <-- NOT EQUIOSCILLATED"
        if flag:
            bad += 1
        if n <= 6 or n % 5 == 0 or n == NMAX:
            print(f"  {n:>4}  {mp.nstr(f, 26):<34}  {mp.nstr(sp, 3):<10}  {smin}{flag}")
    print(f"\n  rows that failed to equioscillate: {bad} of {NMAX}")
    print(f"  target constant beta = 0.28016949902386913303643649123067200004248213981236")
    print(f"  2n*E_2n at n={NMAX}: {mp.nstr(2*NMAX*rows[NMAX][1], 30)}")
    d = 2 * NMAX * rows[NMAX][1] - mp.mpf("0.28016949902386913303643649123067200004248213981236")
    print(f"  difference from beta: {mp.nstr(d, 6)}   (expected O(1/n^2) = {mp.nstr(mp.mpf(1)/NMAX**2, 3)})")
