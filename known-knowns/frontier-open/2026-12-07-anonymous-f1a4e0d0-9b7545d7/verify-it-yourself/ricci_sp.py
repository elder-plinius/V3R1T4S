"""Standalone exact symbolic verification of PROOF.md Section 1 identities (I1)-(I6),
the Section 2 integrating-factor identity, and the Section 3 polynomial p(y, h),
computed directly by genuine sp.diff of the spherical Class K metric tensor
  ds^2 = -E(r)^2 dt^2 + dr^2/h(r) + r^2 dtheta^2 + r^2 sin^2(theta) dphi^2 - 2 u(r) dt dx,
where x = r cos(theta) and E(r), h(r), u(r) are symbolic SymPy Functions of r.

Zero hand-typed metric derivatives. Zero floating-point literals.
Includes positive control (exact Schwarzschild vacuum Ric_{ab} == 0) and negative control
(deliberate sign-flip mutant in (I4) must fail).
"""
import sys, time
import sympy as sp


def cancel_trig(expr, th):
    """Rewrite expression as a cancelled rational function in (sin(th), cos(th)) so that
    removable factors of sin(th) (at theta=0) and cos(th) (at theta=pi/2) cancel exactly
    before substitution, without introducing tan/cot."""
    s_th, c_th = sp.symbols('_sth _cth', real=True)
    e = expr.subs({sp.tan(th): sp.sin(th) / sp.cos(th), sp.cot(th): sp.cos(th) / sp.sin(th)})
    e = e.subs({sp.sin(th): s_th, sp.cos(th): c_th})
    num, den = sp.fraction(sp.together(e))
    num = sp.expand(sp.rem(sp.expand(num), c_th**2 + s_th**2 - 1, c_th))
    den = sp.expand(sp.rem(sp.expand(den), c_th**2 + s_th**2 - 1, c_th))
    return sp.cancel(num / den), s_th, c_th


def verify_all(verbose=True):
    t0 = time.time()
    ok = True

    def rep(name, cond):
        nonlocal ok
        ok &= bool(cond)
        if verbose:
            print(f"{name}: {'OK' if cond else 'FAIL'}", flush=True)

    # Coordinates and metric functions
    t, r, th, ph = sp.symbols('t r theta phi', real=True)
    Ef = sp.Function('E')(r)
    hf = sp.Function('h')(r)
    uf = sp.Function('u')(r)
    X = [t, r, th, ph]

    # Full Class K metric in spherical coordinates: dx = cos(th) dr - r sin(th) dth
    g = sp.zeros(4, 4)
    g[0, 0] = -Ef**2
    g[1, 1] = sp.Integer(1) / hf
    g[2, 2] = r**2
    g[3, 3] = r**2 * sp.sin(th)**2
    g[0, 1] = g[1, 0] = -uf * sp.cos(th)
    g[0, 2] = g[2, 0] = uf * r * sp.sin(th)

    # Exact inverse metric via SymPy (use together/cancel, never tan/cot)
    gi = g.inv().applyfunc(sp.cancel)
    prod = (g * gi - sp.eye(4)).applyfunc(sp.trigsimp)
    rep("Metric inverse g * g^{-1} == I (exact)", prod == sp.zeros(4, 4))

    # Christoffel symbols via genuine sp.diff (keep strictly in sin/cos)
    Gam = [[[sp.Integer(0)] * 4 for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(4):
            for c in range(b, 4):
                s = sp.Integer(0)
                for d in range(4):
                    if gi[a, d] != 0:
                        s += gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) / 2
                s = sp.cancel(s)
                Gam[a][b][c] = Gam[a][c][b] = s

    # Ricci tensor via genuine sp.diff
    Ric = sp.zeros(4, 4)
    for b in range(4):
        for c in range(b, 4):
            s = sp.Integer(0)
            for a in range(4):
                s += sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                for d in range(4):
                    s += Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a]
            Ric[b, c] = Ric[c, b] = s

    if verbose:
        print(f"Built spherical Christoffels & Ricci via sp.diff in {time.time() - t0:.2f} s", flush=True)

    # Positive control: exact Schwarzschild vacuum (E = sqrt(1 - 2M/r), h = 1 - 2M/r, u = 0)
    Ms = sp.Symbol('M', positive=True)
    h_sch = 1 - 2 * Ms / r
    sub_sch = [(Ef, sp.sqrt(h_sch)), (hf, h_sch), (uf, sp.Integer(0))]
    sch_zero = True
    for a in range(4):
        for b in range(a, 4):
            val = sp.simplify(Ric[a, b].subs(sub_sch).doit())
            if val != 0:
                sch_zero = False
    rep("Positive control: Schwarzschild vacuum Ric_{ab} == 0 (exact sp.diff)", sch_zero)

    # Ordered jet substitution list (highest derivatives first so SymPy never touches inner E(r) first)
    E, q, rs = sp.symbols('E q r_s', positive=True)
    a1, a2, h1, h2, u, u1, u2 = sp.symbols('a1 a2 h1 h2 u u1 u2', real=True)
    h_sym = q**2
    sub_jet = [
        (sp.Derivative(Ef, r, 2), E * (a2 + a1**2)),
        (sp.Derivative(Ef, r), E * a1),
        (Ef, E),
        (sp.Derivative(hf, r, 2), h2),
        (sp.Derivative(hf, r), h1),
        (hf, h_sym),
        (sp.Derivative(uf, r, 2), u2),
        (sp.Derivative(uf, r), u1),
        (uf, u),
        (r, rs),
    ]

    def to_jet(expr):
        return expr.subs(sub_jet)

    def eval_angle(expr, s_val, c_val):
        e_j = to_jet(expr)
        e_c, s_th, c_th = cancel_trig(e_j, th)
        return sp.together(e_c.subs({s_th: sp.Integer(s_val), c_th: sp.Integer(c_val)}))

    def num_poly(expr):
        return sp.expand(sp.fraction(sp.together(sp.expand(expr)))[0])

    # ---------- EQUATOR (theta = pi/2: sin=1, cos=0): (I4), (I1), (I2) ----------
    Ric_eq = sp.Matrix(4, 4, lambda i, j: eval_angle(Ric[i, j], 1, 0))
    gi_eq = sp.Matrix(4, 4, lambda i, j: eval_angle(gi[i, j], 1, 0))
    g_eq = sp.Matrix(4, 4, lambda i, j: eval_angle(g[i, j], 1, 0))
    R_eq = sp.together(sum(gi_eq[a, b] * Ric_eq[a, b] for a in range(4) for b in range(4) if gi_eq[a, b] != 0))
    G_eq = sp.Matrix(4, 4, lambda i, j: sp.together(Ric_eq[i, j] - g_eq[i, j] * R_eq / 2))

    N = sp.Symbol('N', positive=True)
    redN = lambda e: sp.expand(sp.rem(num_poly(e), N**2 - E**2 - u**2, N))

    # (I4): Eulerian unit normal at theta = pi/2: n = (1/N) d_t - (u/(r N)) d_theta
    n_eq = [1 / N, sp.Integer(0), -u / (rs * N), sp.Integer(0)]
    gnn = sum(g_eq[a, b] * n_eq[a] * n_eq[b] for a in range(4) for b in range(4))
    Gnn = sum(G_eq[a, b] * n_eq[a] * n_eq[b] for a in range(4) for b in range(4))
    rhs_I4 = (1 - h_sym - rs * h1) / rs**2 - h_sym * u1**2 / (4 * N**2)
    rep("I4 vector unit timelike g(n,n) == -1 (exact)", redN(gnn + 1) == 0)
    rep("I4 exact (sp.diff, theta=pi/2; h'' cancels)", redN(Gnn - rhs_I4) == 0)
    rhs_I4_mut = (1 - h_sym - rs * h1) / rs**2 + h_sym * u1**2 / (4 * N**2)
    rep("Negative control: I4 sign-flip mutant rejected (nonzero)", redN(Gnn - rhs_I4_mut) != 0)

    # (I1) and (I2): tangential null vectors at theta = pi/2 with t-component 1/E:
    # k_s = (1/E) d_t + ((-u - s N)/(r E)) d_theta, s = +1 (I1, alpha = a + psi), s = -1 (I2, b = a - psi)
    p1 = (u1 - u * a1) / N
    N1 = (E**2 * a1 + u * u1) / N
    p2 = (u2 - u1 * a1 - u * a2) / N - p1 * N1 / N
    sig = (1 - h_sym - rs * h1) / (2 * rs**2) + (1 - h_sym) / (2 * rs**2)
    for s, nm in ((1, 'I1'), (-1, 'I2')):
        k_eq = [1 / E, sp.Integer(0), (-u - s * N) / (rs * E), sp.Integer(0)]
        gkk = sum(g_eq[a, b] * k_eq[a] * k_eq[b] for a in range(4) for b in range(4))
        Gkk = sum(G_eq[a, b] * k_eq[a] * k_eq[b] for a in range(4) for b in range(4))
        x1 = a1 + s * p1
        x2 = a2 + s * p2
        form = h_sym * x2 + h1 * x1 / 2 + h_sym * x1 / rs + h_sym * (1 - s * u / N) * x1 * a1 + (1 + s * u / N) * sig
        mult = N / (N - s * u)
        rep(f"{nm} vector null g(k,k) == 0 (exact)", redN(gkk) == 0)
        rep(f"{nm} exact G(k,k) == (N/(N - s u)) * form (sp.diff, theta=pi/2)", redN(Gkk - mult * form) == 0)

    # ---------- AXIS (theta -> 0: sin=0, cos=1): (I3), (I5), (I6) ----------
    # Note: Ric[3,3] has an overall sin^2(theta) factor that cancels gi[3,3] = 1/(r^2 sin^2(theta));
    # we form gi[a,b]*Ric[a,b] BEFORE cancelling sin(th) so all removable singularities cancel cleanly.
    Ric00_ax = eval_angle(Ric[0, 0], 0, 1)
    Ric01_ax = eval_angle(Ric[0, 1], 0, 1)
    Ric11_ax = eval_angle(Ric[1, 1], 0, 1)
    R_ax_terms = []
    for a in range(4):
        for b in range(4):
            if gi[a, b] != 0:
                R_ax_terms.append(eval_angle(gi[a, b] * Ric[a, b], 0, 1))
    R_ax = sp.together(sum(R_ax_terms))
    g00_ax = -E**2
    g01_ax = -u
    g11_ax = sp.Integer(1) / h_sym
    G00_ax = sp.together(Ric00_ax - g00_ax * R_ax / 2)
    G01_ax = sp.together(Ric01_ax - g01_ax * R_ax / 2)
    G11_ax = sp.together(Ric11_ax - g11_ax * R_ax / 2)

    # (I3): Ric(d_t, d_t)/E^2 at theta = 0
    T2 = E**2 + h_sym * u**2
    lnT = (E**2 * a1 + h1 * u**2 / 2 + h_sym * u * u1) / T2
    rhs_I3 = E**2 * h_sym / T2 * (a2 + a1 * (h1 / (2 * h_sym) - lnT + 2 * a1 + 2 * (1 + u**2 / E**2) / rs))
    rep("I3 exact Ric(d_t,d_t)/E^2 (sp.diff, theta->0)", num_poly(Ric00_ax / E**2 - rhs_I3) == 0)

    # (I5): radial null vectors at theta = 0 with t-component 1/E:
    # k_s = (1/E) d_t + q (q v + s tau) d_r, v = u/E, tau = sqrt(1 + h v^2), w = sqrt(1 + v^2).
    v, tau, w = sp.symbols('v tau w', positive=True)
    ps = sp.Symbol('psi1', real=True)
    sub_I5 = [(u, E * v), (u1, E * (ps * w + v * a1))]
    G00_5 = G00_ax.subs(sub_I5)
    G01_5 = G01_ax.subs(sub_I5)
    G11_5 = G11_ax.subs(sub_I5)
    for s in (1, -1):
        k0 = 1 / E
        k1 = q * (q * v + s * tau)
        gkk = g00_ax.subs(sub_I5) * k0**2 + 2 * g01_ax.subs(sub_I5) * k0 * k1 + g11_ax * k1**2
        nl = sp.expand(sp.rem(num_poly(gkk), tau**2 - 1 - h_sym * v**2, tau))
        Gkk = G00_5 * k0**2 + 2 * G01_5 * k0 * k1 + G11_5 * k1**2
        de = q * v * (2 - h_sym + h_sym * v**2)
        cs = 2 * q * (1 + v**2) * (tau + s * q * v)**2 / (rs * tau**2)
        rhs_I5 = cs * (s * ps * (tau**3 - s * de) / w + a1 * tau**2 * (q - s * v * tau / w**2) - h1 / (2 * q))
        diff_I5 = num_poly(Gkk - rhs_I5)
        diff_I5 = sp.expand(sp.rem(sp.expand(sp.rem(diff_I5, w**2 - 1 - v**2, w)), tau**2 - 1 - h_sym * v**2, tau))
        rep(f"I5 vector null s={s:+d} (k^0 = 1/E, exact)", nl == 0)
        rep(f"I5 exact s={s:+d} (sp.diff, theta->0, k^0 = 1/E)", diff_I5 == 0)

    # (I6): weighted sum of the two radial null directions at theta = 0 with k_s = d_t + (h u + s q T) d_r (k^0 = 1).
    T = sp.Symbol('T', positive=True)
    De = q * u * ((2 - h_sym) * E**2 + h_sym * u**2)
    redT = lambda e: sp.expand(sp.rem(num_poly(e), T**2 - T2, T))
    tot_I6 = sp.Integer(0)
    for s in (1, -1):
        k0 = sp.Integer(1)
        k1 = h_sym * u + s * q * T
        gkk = g00_ax * k0**2 + 2 * g01_ax * k0 * k1 + g11_ax * k1**2
        rep(f"I6 vector null s={s:+d} (k^0 = 1, exact)", redT(gkk) == 0)
        Gkk = G00_ax * k0**2 + 2 * G01_ax * k0 * k1 + G11_ax * k1**2
        tot_I6 += (T**3 + s * De) * Gkk * (T - s * q * u)**2 / E**4
    rhs_I6 = 2 * T / rs * (-h1 * (E**2 + u**2) + 2 * h_sym * a1 * (E**2 + (2 * h_sym - 1) * u**2))
    rep("I6 exact weighted sum (sp.diff, theta->0, k^0 = 1)", redT(tot_I6 - rhs_I6) == 0)

    # ---------- Section 2 integrating factor (genuine sp.diff) ----------
    Xf = sp.Function('X')(r)
    Tf = sp.sqrt(Ef**2 + hf * uf**2)
    vf = uf / Ef
    af = sp.log(Ef)
    Ff = r**2 * sp.sqrt(hf) * sp.diff(Ef, r) * (Ef / Tf) * Xf
    subX = [(sp.Derivative(Xf, r), Xf * 2 * vf**2 / r)]
    a1f, a2f = sp.diff(af, r), sp.diff(af, r, 2)
    Pf = sp.diff(hf, r) / (2 * hf) - sp.diff(sp.log(Tf), r) + 2 * a1f + 2 * (1 + vf**2) / r
    rep("Sec2 (ln F)' == a''/a' + P (exact sp.diff)",
        sp.simplify(sp.diff(sp.log(Ff), r).subs(subX) - (a2f / a1f + Pf)) == 0)
    rep("Sec2 F' == (r^2 sqrt(h) E^2 X / T)(a'' + P a') (exact sp.diff)",
        sp.simplify(sp.diff(Ff, r).subs(subX) - r**2 * sp.sqrt(hf) * Ef**2 * Xf / Tf * (a2f + Pf * a1f)) == 0)

    # ---------- Section 3 polynomial p(y, h) ----------
    y, H = sp.symbols('y H')
    rep("Sec3 p(y,h) expansion (exact)",
        sp.expand((1 + y)**3 - y * (2 - H + y)**2 - (1 + y * (3 - (2 - H)**2) + y**2 * (2 * H - 1))) == 0)

    if verbose:
        print(f"Elapsed: {time.time() - t0:.2f} s", flush=True)
        print("RICCI_SP:", "PASS" if ok else "FAIL", flush=True)
    return ok


if __name__ == "__main__":
    sys.exit(0 if verify_all(True) else 1)
