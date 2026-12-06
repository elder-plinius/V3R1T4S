"""Multiprecision Remez for the best degree-n polynomial approximation to sqrt(t)
on [0,1], which gives E_{2n}(|x|) = E_n(sqrt t) under t = x^2.

Two design choices, both forced by what went wrong in the first checker run:

* Shifted Chebyshev basis T_k(2t-1), never monomials. At n = 200 the monomial
  Gram matrix on [0,1] is hopelessly ill-conditioned.
* Extremum finding in s = sqrt(t). The error e(t) = sqrt(t) - p(t) has an infinite
  derivative at t = 0, but g(s) = s - p(s^2) is a polynomial in s, so
  g'(s) = 1 - 2 s p'(s^2) is smooth and Newton behaves. The interior extrema are
  the roots of g' in (0,1); t = 0 and t = 1 are always endpoint extrema, because
  e'(t) -> +infinity as t -> 0+ makes t = 0 a local minimum of e.

Alternation set: {0} + n interior points + {1}, i.e. n+2 points, as equioscillation
requires for degree n.
"""
import mpmath as mp


def cheb_T_dT(n, t):
    """T_k(2t-1) and d/dt T_k(2t-1) for k = 0..n."""
    u = 2 * t - 1
    T = [mp.mpf(1)]
    if n >= 1:
        T.append(u)
    for k in range(2, n + 1):
        T.append(2 * u * T[k - 1] - T[k - 2])
    # dT_k/du = k U_{k-1}(u); U_0 = 1, U_1 = 2u
    U = [mp.mpf(1)]
    if n >= 1:
        U.append(2 * u)
    for k in range(2, n + 1):
        U.append(2 * u * U[k - 1] - U[k - 2])
    dT = [mp.mpf(0)]
    for k in range(1, n + 1):
        dT.append(k * U[k - 1])
    return T[:n + 1], [2 * d for d in dT[:n + 1]]       # chain rule du/dt = 2


def p_eval(c, t, order=0):
    """p(t), p'(t) or p''(t) from Chebyshev coefficients c."""
    n = len(c) - 1
    if order == 0:
        T, _ = cheb_T_dT(n, t)
        return sum(c[k] * T[k] for k in range(n + 1))
    h = None
    if order == 1:
        _, dT = cheb_T_dT(n, t)
        return sum(c[k] * dT[k] for k in range(n + 1))
    # order 2 by differentiating the recurrence numerically in u is messy;
    # use the stable route: central difference at working precision is not
    # acceptable, so build the derivative polynomial's Chebyshev coefficients.
    raise ValueError("order must be 0 or 1; second derivative uses dcoef()")


def dcoef(c):
    """Chebyshev coefficients (in t on [0,1]) of p'(t), given those of p(t).

    Uses the standard recurrence for Chebyshev derivative coefficients on [-1,1]
    (b_{k-1} = b_{k+1} + 2k a_k, with b_0 halved), then the chain rule factor 2.
    """
    n = len(c) - 1
    if n == 0:
        return [mp.mpf(0)]
    b = [mp.mpf(0)] * (n + 2)
    for k in range(n, 0, -1):
        b[k - 1] = b[k + 1] + 2 * k * c[k]
    b[0] = b[0] / 2
    return [2 * x for x in b[:n]]                        # degree n-1, times du/dt


def solve_remez_system(n, pts):
    """Solve sum_k c_k T_k(2t_i-1) + (-1)^i h = sqrt(t_i) for c (n+1) and h."""
    m = n + 2
    A = mp.matrix(m, m)
    rhs = mp.matrix(m, 1)
    for i, t in enumerate(pts):
        T, _ = cheb_T_dT(n, t)
        for k in range(n + 1):
            A[i, k] = T[k]
        A[i, n + 1] = mp.mpf(-1) ** i
        rhs[i] = mp.sqrt(t)
    sol = mp.lu_solve(A, rhs)
    return [sol[k] for k in range(n + 1)], sol[n + 1]


def interior_extrema(c, seeds):
    """Newton in s for the roots of g'(s) = 1 - 2 s p'(s^2) on (0,1)."""
    cd = dcoef(c)                                        # coeffs of p'
    cdd = dcoef(cd)                                      # coeffs of p''
    out = []
    for s0 in seeds:
        s = mp.mpf(s0)
        for _ in range(80):
            t = s * s
            pp = p_eval(cd, t) if len(cd) else mp.mpf(0)
            ppp = p_eval(cdd, t) if len(cdd) else mp.mpf(0)
            gp = 1 - 2 * s * pp
            gpp = -2 * pp - 4 * s * s * ppp
            if gpp == 0:
                break
            step = gp / gpp
            s_new = s - step
            if s_new <= 0:
                s_new = s / 2
            if s_new >= 1:
                s_new = (s + 1) / 2
            if abs(s_new - s) < mp.mpf(10) ** (-mp.mp.dps + 5):
                s = s_new
                break
            s = s_new
        out.append(s)
    return sorted(out)


def remez(n, seeds_s=None, dps=60, iters=60, verbose=False):
    """Return (chebyshev coeffs, levelled error h, alternation points in t)."""
    mp.mp.dps = dps
    if seeds_s is None:
        # interior extrema in s cluster toward 0; sin^2 spacing is a decent start
        seeds_s = [mp.sin(mp.pi * (j + 0.5) / (2 * n + 1)) ** 2 for j in range(n)] \
            if n >= 1 else []
    pts = [mp.mpf(0)] + [s * s for s in sorted(seeds_s)] + [mp.mpf(1)]
    h = None
    for it in range(iters):
        c, h = solve_remez_system(n, pts)
        if n == 0:
            break
        seeds = [mp.sqrt(t) for t in pts[1:-1]]
        new_s = interior_extrema(c, seeds)
        new_pts = [mp.mpf(0)] + [s * s for s in new_s] + [mp.mpf(1)]
        # equioscillation diagnostic
        errs = [abs(mp.sqrt(t) - p_eval(c, t)) for t in new_pts]
        lo, hi = min(errs), max(errs)
        spread = (hi - lo) / hi if hi > 0 else mp.mpf(1)
        if verbose:
            print(f"    iter {it:>3}  h={mp.nstr(abs(h), 12)}  spread={mp.nstr(spread, 4)}")
        pts = new_pts
        if spread < mp.mpf(10) ** (-(dps - 8)):
            break
    return c, h, pts, spread if n >= 1 else mp.mpf(0)


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("Self-tests against the exact anchors derived in BRIEF.md.")
    print()
    mp.mp.dps = 50

    c, h, pts, sp = remez(0, dps=50)
    print(f"n=0: h = {mp.nstr(abs(h), 25)}   expected exactly 0.5   "
          f"err = {mp.nstr(abs(abs(h) - mp.mpf(1)/2), 5)}")

    c, h, pts, sp = remez(1, dps=50, verbose=True)
    print(f"n=1: h = {mp.nstr(abs(h), 25)}   expected exactly 0.125  "
          f"err = {mp.nstr(abs(abs(h) - mp.mpf(1)/8), 5)}")
    print(f"     alternation points in t: {[mp.nstr(t, 12) for t in pts]}")
    print(f"     expected                : [0, 0.25, 1]")
    print(f"     p(0) = {mp.nstr(p_eval(c, mp.mpf(0)), 20)} (expected 0.125), "
          f"p(1) = {mp.nstr(p_eval(c, mp.mpf(1)), 20)} (expected 1.125)")

    print()
    print("Now the quantity of interest, 2n*E_2n(|x|), which must approach 0.2801694990...")
    print(f"  {'n':>4}  {'E_n(sqrt t)':<26}  {'2n*E_2n':<26}  spread")
    for n in (1, 2, 3, 5, 8, 12, 20, 30):
        c, h, pts, sp = remez(n, dps=60)
        E = abs(h)
        print(f"  {n:>4}  {mp.nstr(E, 18):<26}  {mp.nstr(2*n*E, 20):<26}  {mp.nstr(sp, 3)}")
