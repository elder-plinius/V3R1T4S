"""Remez v3 = v1's correct fixed point + v2's robust root isolation.

What the two earlier attempts taught, both recorded because they were wrong in
instructive ways:

* v1 (sin-squared seeds, unguarded Newton) reaches the right answer at n = 0..3 --
  its n = 2 value was confirmed to 31 digits by the independent Arb checker -- but
  dies at n = 5 when two extrema collapse onto one root and duplicate a matrix row.
* v2 (bracketed roots, progressive "insert a point near s = 0" seeding) is robust
  but converges to a DEGENERATE fixed point: at n = 2 it returns 0.05441 where the
  truth is 0.06762, and by n = 3 every point has piled up near the origin. The
  seeding premise was wrong. The oscillations do not crowd toward s = 0 at these
  degrees; the true interior points at n = 2 are s = 0.2845, 0.777, which is close
  to Chebyshev spacing.

So v3 seeds with Chebyshev points in s, s_j = (1 - cos(j pi/(n+1)))/2 -- exact at
n = 1, where it gives s = 1/2 -- and isolates each root in its own bracket. Degree n
is warm-started from degree n-1's converged set, interleaved with the Chebyshev
guess for the new point, which keeps the warm start from dragging the set anywhere.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mpmath as mp                                                     # noqa: E402

from remez import dcoef, p_eval, solve_remez_system                     # noqa: E402
from remez2 import gprime, gsecond                                      # noqa: E402


def find_extrema_fast(c, u, dps):
    """Same bracketing as v2, but bisect only into Newton's basin.

    v2 bisected 8*dps times per root before polishing, i.e. ~720 halvings at
    dps=90 where ~50 suffice, then threw quadratic Newton at an already-exact
    answer. With n roots and several exchange sweeps that was the reason the
    n<=60 ladder ran for ten minutes without emitting a line.
    """
    cd = dcoef(c)
    cdd = dcoef(cd)
    n = len(u) - 2
    tol = mp.mpf(10) ** (-(dps - 6))
    coarse = mp.mpf(10) ** (-12)
    out = []
    for j in range(1, n + 1):
        a = (u[j - 1] + u[j]) / 2
        b = (u[j] + u[j + 1]) / 2
        fa, fb = gprime(cd, a), gprime(cd, b)
        s = u[j]
        if fa * fb < 0:
            steps = 0
            while (b - a) > coarse and steps < 80:
                m = (a + b) / 2
                fm = gprime(cd, m)
                if fm == 0:
                    break
                if fa * fm < 0:
                    b, fb = m, fm
                else:
                    a, fa = m, fm
                steps += 1
            s = (a + b) / 2
        for _ in range(40):                      # Newton: doubles digits each step
            g1 = gprime(cd, s)
            g2 = gsecond(cd, cdd, s)
            if g2 == 0:
                break
            s2 = s - g1 / g2
            if not (u[j - 1] < s2 < u[j + 1]):
                break
            done = abs(s2 - s) < tol
            s = s2
            if done:
                break
        out.append(s)
    return out


find_extrema = find_extrema_fast


def cheb_seeds(n):
    """Chebyshev-spaced interior seeds in s for degree n: j = 1..n."""
    return [(1 - mp.cos(mp.pi * j / (n + 1))) / 2 for j in range(1, n + 1)]


def warm_seeds(n, prev_inner):
    """Seeds for degree n from degree n-1's converged interior set.

    prev_inner has n-1 points. Interleave: keep them and add the Chebyshev guess
    for whichever gap is widest, so the set is refined rather than translated.
    """
    if not prev_inner or len(prev_inner) != n - 1:
        return cheb_seeds(n)
    pts = [mp.mpf(0)] + list(prev_inner) + [mp.mpf(1)]
    gaps = [(pts[i + 1] - pts[i], i) for i in range(len(pts) - 1)]
    _, i = max(gaps)
    newpt = (pts[i] + pts[i + 1]) / 2
    return sorted(list(prev_inner) + [newpt])


def remez_n(n, seeds_s, dps, iters=40):
    mp.mp.dps = dps
    u = [mp.mpf(0)] + [mp.mpf(x) for x in sorted(seeds_s)] + [mp.mpf(1)]
    c = h = None
    spread = mp.mpf(1)
    for _ in range(iters):
        pts_t = [x * x for x in u]
        # guard: a duplicated node makes the exchange matrix singular
        for i in range(1, len(pts_t)):
            if pts_t[i] - pts_t[i - 1] <= 0:
                return None, None, u, mp.mpf(1), "duplicate node"
        try:
            c, h = solve_remez_system(n, pts_t)
        except ZeroDivisionError:
            return None, None, u, mp.mpf(1), "singular system"
        if n == 0:
            return c, h, u, mp.mpf(0), None
        new_in = find_extrema(c, u, dps)
        u_new = [mp.mpf(0)] + sorted(new_in) + [mp.mpf(1)]
        errs = [abs(mp.sqrt(x * x) - p_eval(c, x * x)) for x in u_new]
        lo, hi = min(errs), max(errs)
        spread = (hi - lo) / hi if hi > 0 else mp.mpf(1)
        u = u_new
        if spread < mp.mpf(10) ** (-(dps - 10)):
            break
    return c, h, u, spread, None


def ladder(nmax, dps=80, warm=True, report_every=5, rowfile=None):
    rows, prev_inner = {}, None
    print(f"  {'n':>4}  {'E_n(sqrt t)':<30}  {'2n*E_2n':<32}  {'spread':<10} note",
          flush=True)
    fh = open(rowfile, "w", encoding="utf-8", newline="\n") if rowfile else None
    for n in range(1, nmax + 1):
        seeds = warm_seeds(n, prev_inner) if warm else cheb_seeds(n)
        c, h, u, sp, err = remez_n(n, seeds, dps)
        if err is None and sp < mp.mpf(10) ** (-(dps - 12)):
            rows[n] = (c, abs(h), u, sp)
            prev_inner = u[1:-1]
            note = ""
        else:
            note = f"FAILED ({err or 'spread ' + mp.nstr(sp, 3)})"
            # retry cold before giving up
            c, h, u, sp, err = remez_n(n, cheb_seeds(n), dps)
            if err is None and sp < mp.mpf(10) ** (-(dps - 12)):
                rows[n] = (c, abs(h), u, sp)
                prev_inner = u[1:-1]
                note += " -> recovered cold"
            else:
                note += " -> cold also failed"
                prev_inner = None
        E = rows[n][1] if n in rows else mp.mpf("nan")
        if fh:
            fh.write(f"{n}\t{mp.nstr(E, dps - 5)}\t{mp.nstr(2 * n * E, dps - 5)}"
                     f"\t{mp.nstr(sp, 4)}\t{note}\n")
            fh.flush()
        if n <= 4 or n % report_every == 0 or n == nmax or note:
            print(f"  {n:>4}  {mp.nstr(E, 22):<30}  {mp.nstr(2 * n * E, 24):<32}"
                  f"  {mp.nstr(sp, 3):<10} {note}", flush=True)
    if fh:
        fh.close()
    return rows


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    DPS = int(sys.argv[2]) if len(sys.argv) > 2 else 80
    mp.mp.dps = DPS
    BETA = mp.mpf("0.28016949902386913303643649123067200004248213981236")

    print("Anchors first (must be exact): E_0 = 1/2, E_1 = 1/8.")
    for n, want in ((0, mp.mpf(1) / 2), (1, mp.mpf(1) / 8)):
        c, h, u, sp, err = remez_n(n, cheb_seeds(n), DPS)
        print(f"  n={n}: h={mp.nstr(abs(h), 24)}  want {mp.nstr(want, 6)}  "
              f"err={mp.nstr(abs(abs(h) - want), 4)}  err_flag={err}")
    print()

    # -I ignores the environment, so take these from argv: remez3.py [nmax] [dps]
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rows = ladder(NMAX, dps=DPS, rowfile=os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "result", "ladder.tsv"))
    print()
    print(f"  rows converged: {len(rows)} of {NMAX}")
    if NMAX in rows:
        f = 2 * NMAX * rows[NMAX][1]
        print(f"  2n*E_2n at n={NMAX}: {mp.nstr(f, 32)}")
        print(f"  beta (published 50)  : {mp.nstr(BETA, 32)}")
        print(f"  difference           : {mp.nstr(f - BETA, 8)}")
        print(f"  1/n^2 for scale      : {mp.nstr(mp.mpf(1) / NMAX**2, 6)}")
