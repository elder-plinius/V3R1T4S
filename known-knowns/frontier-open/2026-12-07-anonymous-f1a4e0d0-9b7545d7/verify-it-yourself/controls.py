"""PREREG controls (sampled floats).
Positive: the proved 9/100 shell satisfies every inequality in PROOF.md (mapped 1-to-1 in
COVERAGE.md), including:
  - each LP cell row minus the numerical integral of its OWN right-hand side ((A), (B), (C) in
    refinement; (B) and (C) in the march over BOTH the full cell with extension and the actual
    part [r*, s_{j+1}] alone);
  - T_l minus the integral of s sigma ds on BOTH the actual shell and the extended m in the march;
  - the intermediate algebraic steps proving P >= 1, Lemma A (Zbar >= K_Z M/r), Lemma B (hlo),
    and Lemma C (Abel-summation K_Y, K_Z).
Negative: the same shell with beta scaled to the certified bound + 1e-4 (0.199741) and above 1/5
(0.2001, 0.22, 0.25, 0.30) violates at least one assumed energy condition.
Usage: controls.py control_object_9_100.json chains.json [B_num B_den]
Tolerance: -1e-7 (sampling and trapezoid integration error)."""
import sys, os, json, math
import numpy as np
from fractions import Fraction as F
from scipy.interpolate import BSpline

o = json.load(open(sys.argv[1]))
B_target = float(F(int(sys.argv[3]), int(sys.argv[4]))) if len(sys.argv) > 4 else 0.2
f_arr = lambda k: np.array([float(F(x)) for x in o[k]])
kn = f_arr('knots')
M = float(F(o['M']))
keyS = [k for k in o if k.startswith('coef_') and 'S' in k][0]
sp = {
    'a': BSpline(kn, f_arr('coef_a_tilde'), 3),
    'm': BSpline(kn, f_arr('coef_m'), 3),
    'S': BSpline(kn, f_arr(keyS), 3),
}
r_fine = np.linspace(10 + 1e-6, 20 - 1e-6, 40001)

def run_pointwise(be):
    r = r_fine
    a = sp['a'](r) + 0.5 * np.log(2 / 3); a1 = sp['a'](r, 1); a2 = sp['a'](r, 2)
    m = sp['m'](r); m1 = sp['m'](r, 1)
    u, u1, u2 = (be * sp['S'](r, k) for k in (0, 1, 2))
    h = 1 - 2 * m / r; h1 = -2 * m1 / r + 2 * m / r**2; q = np.sqrt(h); E = np.exp(a)
    v = u / E; N = np.sqrt(E**2 + u**2); T = np.sqrt(E**2 + h * u**2)
    ta = T / E; de = q * v * (2 - h + h * v * v)
    p1 = (u1 - u * a1) / N; N1 = (E**2 * a1 + u * u1) / N
    p2 = (u2 - u1 * a1 - u * a2) / N - p1 * N1 / N
    sg = m1 / r**2 + m / r**3; t = u / N
    R = {}
    R['W  WEC equator'] = 2 * m1 / r**2 - h * u1**2 / (4 * N**2)
    for s, nm in ((1, 'N  NEC alpha'), (-1, 'N  NEC b')):
        x1 = a1 + s * p1; x2 = a2 + s * p2
        R[nm] = h * x2 + h1 / 2 * x1 + h / r * x1 + h * (1 - s * t) * x1 * a1 + (1 + s * t) * sg
    for s in (1, -1):
        R['A  NEC axis %+d' % s] = s * p1 * (ta**3 - s * de) / np.sqrt(1 + v * v) + a1 * ta**2 * (q - s * v * ta / (1 + v * v)) - h1 / (2 * q)
    R['R  SEC axis'] = a2 + a1 * (h1 / (2 * h) - (E**2 * a1 + h1 * u**2 / 2 + h * u * u1) / T**2 + 2 * a1 + 2 * (1 + v * v) / r)
    hyp = {k: float(x.min()) for k, x in R.items()}
    dr = r[1] - r[0]
    cum = lambda y: np.r_[0, np.cumsum((y[1:] + y[:-1]) / 2 * dr)]
    X = np.exp(-(cum(2 * v * v / r)[-1] - cum(2 * v * v / r)))
    gam = r**2 * q * E * a1 * (E / T) * X / M
    c = ta / X
    K = {}
    K["a' >= 0"] = a1
    K['(E/sqrt h) nondecreasing'] = a1 - h1 / (2 * h)
    K['E^2 <= h'] = h - E**2
    K['gamma nondecreasing (steps)'] = np.diff(gam)
    K['1-gamma'] = 1 - gam
    K['gamma(R2) = 1 (1e-5 - |gamma-1|)'] = np.array([1e-5 - abs(gam[-1] - 1)])
    Y = -r * q * E * (a1 + p1); Z = r * q * E * (a1 - p1); G = r * q * E * a1
    src = r * sg * (1 + np.abs(t)); tb = np.abs(t).max()
    Yb = np.exp(tb * (a[-1] - a[0])) * cum(src)
    sz = cum(src)
    Zb = np.exp(tb * (a[-1] - a)) * (M / 20 + sz[-1] - sz)
    D = 1 / E**2
    th = np.minimum(1, np.exp(tb * (a[-1] - a)) / c)
    K["A' bound + psi'"] = D * (Yb + G) / r + p1
    K["B' bound + psi'"] = D * (Zb - th * G) / r + p1
    P = np.sqrt(1 + v * v) / (ta**3 - de)
    P2 = P.max()
    P1 = max(1, (P * ta**2 * (1 - v * ta / (q * (1 + v * v)))).max())
    K["C' bound + psi'"] = P1 * np.sqrt(D) * M * gam * c / r**2 + P2 * np.sqrt(D) * m1 / r - m / r**2 + p1
    return hyp, {k: float(x.min()) for k, x in K.items()}, float(E[0]**2), float(u[0])

def full_checks(be):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import bound as B
    d = json.load(open(sys.argv[2]))
    n = d['n']
    S = B.Shell(n)
    R = {}
    def put(k, x):
        xv = float(np.min(x))
        R[k] = min(R.get(k, np.inf), xv)

    per = 1000
    s = np.array([float(y) for y in S.s])
    x = np.unique(np.concatenate([np.linspace(s[j], s[j + 1], per + 1) for j in range(n)]))
    idx = np.arange(n + 1) * per
    assert len(x) == n * per + 1 and np.allclose(x[idx], s)

    ev = np.clip(x, 10 + 1e-12, 20 - 1e-12)
    a = sp['a'](ev) + 0.5 * np.log(2 / 3); a1 = sp['a'](ev, 1); a2 = sp['a'](ev, 2)
    m = sp['m'](ev); m1 = sp['m'](ev, 1)
    u = be * sp['S'](ev); u1 = be * sp['S'](ev, 1); u2 = be * sp['S'](ev, 2)
    h1 = -2 * m1 / x + 2 * m / x**2; h = 1 - 2 * m / x; q = np.sqrt(h); E = np.exp(a)
    v = u / E; t = np.tanh(np.arcsinh(v)); psi = np.arcsinh(v)
    T = np.sqrt(E**2 + h * u**2); ta = T / E; de = q * v * (2 - h + h * v * v)
    p1 = (u1 - u * a1) / np.sqrt(E**2 + u**2); sg = m1 / x**2 + m / x**3
    dx = np.diff(x)
    cum = lambda y: np.r_[0, np.cumsum((y[1:] + y[:-1]) / 2 * dx)]
    cell_int = lambda y, j: float(np.sum((y[j * per:(j + 1) * per] + y[j * per + 1:(j + 1) * per + 1]) / 2 * dx[j * per:(j + 1) * per]))

    w = cum(2 * v * v / x); X = np.exp(-(w[-1] - w)); c = ta / X
    gam = x**2 * q * E * a1 / c / M; G = M * gam * c / x

    put("Sec1 m' >= 0", m1); put('Sec1 m >= 0', m); put('Sec1 M - m', M - m)
    put('Sec1 h - (1-2M/r)', h - (1 - 2 * M / x)); put('Sec1 1-2M/r - 1/3', 1 - 2 * M / x - 1 / 3)
    put('Sec1 1 - h', 1 - h); put('Sec1 sigma >= 0', sg)
    put('Sec2 gamma >= 0 (pointwise)', gam); put('Sec2 1 - gamma (pointwise)', 1 - gam)
    put('Sec2 E(r) - E(R1)', E - E[0]); put('Sec2 2/3 - E^2', 2 / 3 - E**2)
    put('Sec2 c - 1', c - 1); put('(2.1) sqrt(1+v^2)/X - c', np.sqrt(1 + v * v) / X - c)
    put('Sec3 2 - v^2', 2 - v * v); yy = h * v * v
    put('Sec3 p > 0', 1 + yy * (3 - (2 - h)**2) + yy**2 * (2 * h - 1))
    put('Sec3 T^3-|Delta| > 0', ta**3 - np.abs(de))
    put('Sec3 T - q|u| > 0', T - q * np.abs(u))
    put('(I6) sum >= 0', -h1 * (E**2 + u**2) + 2 * h * a1 * (E**2 + (2 * h - 1) * u**2))
    put('Sec3 cap m <= r(1-E^2)/2', x * (1 - E * E) / 2 - m)
    put("(3.2) 2M gamma c/r^2 - (E^2)'", 2 * M * gam * c / x**2 - 2 * E**2 * a1)
    J = cum(gam * c / x**2); put('(3.2) E^2 floor', E**2 - (2 / 3 - 2 * M * (J[-1] - J)))

    Y = -x * q * E * (a1 + p1); Z = x * q * E * (a1 - p1); e0 = E[0]**2
    put('(4.1) max error (as -|error|)', -np.maximum(np.abs(p1 + (Y + G) / (x * q * E)), np.abs(p1 + (Z - G) / (x * q * E))))
    N = np.sqrt(E**2 + u**2); N1 = (E**2 * a1 + u * u1) / N
    p2 = (u2 - u1 * a1 - u * a2) / N - p1 * N1 / N
    dd_ = lambda k1, k2: E * (q * k1 + x * (q * k2 + h1 / (2 * q) * k1) + x * q * k1 * a1)
    Yp = -dd_(a1 + p1, a2 + p2); Zp = dd_(a1 - p1, a2 - p2)
    put("(4.2) Y' inequality", (1 + t) * (E / q) * x * sg + t * a1 * Y - Yp)
    put("(4.3) Z' inequality", Zp + (1 - t) * (E / q) * x * sg + t * a1 * Z)
    P = np.sqrt(1 + v * v) / (ta**3 - de)
    vp = v >= 0
    put('Sec4 P>=1 step1: delta - q v tau^2', (de - q * v * ta**2)[vp])
    put('Sec4 P>=1 step2: -|(tau-qv)(tau+qv)-1|', -np.abs((ta - q * v) * (ta + q * v) - 1)[vp])
    put('Sec4 P>=1 step3: tau^2/(tau+qv) - (tau^3-delta)', (ta**2 / (ta + q * v) - (ta**3 - de))[vp])
    put('Sec4 P>=1 step4: tau - tau^2/(tau+qv)', (ta - ta**2 / (ta + q * v))[vp])
    put('Sec4 P>=1 step5: sqrt(1+v^2) - tau', (np.sqrt(1 + v * v) - ta)[vp])
    put('Sec4 P - 1', P - 1); put('Sec4 P/q - 1', P / q - 1)
    put('Sec4 1/q - 1', 1 / q - 1); put('Sec4 1/E - 1/q', 1 / E - 1 / q)
    put("Sec4 q a' - h'/(2q) >= 0", q * a1 - h1 / (2 * q))
    put("(C') M gamma c q/(r^2 E)+m'/r-m/r^2", M * gam * c * q / (x**2 * E) + m1 / x - m / x**2)
    int_ssg = cum(x * sg)
    tail_ssg = int_ssg[-1] - int_ssg
    put('Sec4 LemmaA: (M/20 + int s sigma) - M/r', M / 20 + tail_ssg - M / x)

    b_list = [y for y in d['bins'] if B.F(y['lo_q']) <= B.F(float(e0)) <= B.F(y['hi_q'])]
    assert b_list
    b = b_list[0]
    lo, hi = B.F(b['lo_q']), B.F(b['hi_q'])
    ein = max(hi, B.F(b.get('ein_q', b['hi_q'])))
    cell = np.minimum((np.arange(len(x)) - 1) // per, n - 1); cell[0] = 0
    mi = m[idx].copy(); mi[0] = 0; mi[-1] = M; gi = gam[idx]
    put('Sec5 node 0 <= gamma', gi); put('Sec5 node gamma <= 1', 1 - gi)
    put('Sec5 node 0 <= m <= M', np.minimum(mi, M - mi))
    val = np.r_[mi, gi]
    fl = lambda z: float(z.mid())
    pp = np.maximum(psi, 0)
    f_drop = pp[idx][:-1] - pp[idx][1:]
    at = cum(a1)
    da_cell = at[idx][1:] - at[idx][:-1]

    for ch in b['chain']:
        pr = [B.F(y) for y in ch]
        pf = np.array([float(y) for y in pr])
        C = B.coeffs(S, pr, lo)
        cj = np.array([fl(y) for y in C['c']])
        ej = np.array([float(y) for y in C['e']])
        hloj = np.array([float(y) for y in C['hlo']])
        kj = np.array([fl(y) for y in C['k']])
        tb_ = np.array([fl(y) for y in C['t']])
        KY = np.array([fl(y) for y in C['KY']])
        KZ = np.array([fl(y) for y in C['KZ']])
        th = np.array([fl(y) for y in C['th']])
        Dj = np.array([fl(y) for y in C['D']])
        inv_q = np.array([fl(y) for y in C['inv_q']])
        inv_E = np.array([fl(y) for y in C['inv_E']])
        da_cap = np.array([fl(y) for y in C['da_cap']])

        put('Sec5 profile - |psi|', pf[cell] - np.abs(psi))
        put('Sec5 tbar_j - |t|', tb_[cell] - np.abs(t))
        put('Sec5 c_j - c', cj[cell] - c)
        put('Sec5 E^2 - e_j', E**2 - ej[cell])
        put('Sec5 h - hlo_j', h - hloj[cell])
        put('Sec5 1/sqrt(hlo_j) - 1/q', inv_q[cell] - 1 / q)
        put('Sec5 1/sqrt(e_j) - 1/E', inv_E[cell] - 1 / E)
        put('Sec5 D_j - 1/(q E)', Dj[cell] - 1 / (q * E))
        put('Sec5 inv_E - q/E', inv_E[cell] - q / E)
        put('Sec5 da_cap_l - int_{cell l} a\'', da_cap - da_cell)
        put('Sec5 A_0 - int a\'', 0.5 * np.log((2 / 3) / ej[0]) - at[-1])
        put('Sec5 A_j - int_{s_j}^{20} a\'', 0.5 * np.log((2 / 3) / ej) - (at[-1] - at[idx][:-1]))
        int_ta = cum(np.abs(t) * a1)
        put('Sec5 KY_j - 1', KY - 1); put('Sec5 KZ_j - 1', KZ - 1)
        put('Sec5 KY_j - exp(int_{R1}^r |t| a\')', KY[cell] - np.exp(int_ta))
        put('Sec5 KZ_j - exp(int_r^{20} |t| a\')', KZ[cell] - np.exp(int_ta[-1] - int_ta))

        src = cum(kj[cell] * x * sg)
        Yb = KY[cell] * src
        Zb = KZ[cell] * (M / 20 + src[-1] - src)
        put('(4.2) Ybar - Y+', Yb - np.maximum(Y, 0))
        put('(4.3) Zbar - Z+', Zb - np.maximum(Z, 0))
        put('Sec4 LemmaA: Zbar_j - KZ_j M/r', Zb - KZ[cell] * M / x)
        put('Sec4 LemmaA: KZ_j M/r - th_j G', KZ[cell] * M / x - th[cell] * G)
        put("(B') Zbar - th G", Zb - th[cell] * G)
        put('th_j >= 0', th); put('1 - th_j', 1 - th)
        put('Sec5 LemmaA: KZ_j/c_j - th_j', KZ / cj - th)

        P2 = np.array([fl(y[0]) if y else np.nan for y in C['P']])
        PP = np.array([fl(y[1]) if y else np.nan for y in C['P']])
        put('Sec5 every cell has P1, P2 (1 = yes)', float(np.isfinite(P2).all()))
        vk = np.array(C['vk'], dtype=float) / 100.0
        hk = np.array(C['hk'], dtype=float) / 100.0
        pos = psi > 0
        put('Q_j box V_j - v (psi > 0)', (vk[cell] - v)[pos])
        put('Q_j box v (psi > 0)', v[pos])
        put('Q_j box h - H_j (psi > 0)', (h - hk[cell])[pos])
        put('Q_j box H_j <= hlo_j', hloj - hk)
        put('Q_j box 141/100 - V_j', 1.41 - vk)
        put('Sec5 z - 1', P2 * inv_q - 1)
        put('Sec4 P1 - 1', PP - 1); put('Sec4 P2 - 1', P2 - 1)
        put('P2 - P', P2[cell] - P)
        put('P1 - P tau^2(..)', PP[cell] - P * ta**2 * (1 - v * ta / (q * (1 + v * v))))

        rA = Dj[cell] * (Yb + G) / x
        rB = Dj[cell] * (Zb - th[cell] * G) / x
        rC = PP[cell] * inv_E[cell] * M * gam * c / x**2 + P2[cell] * inv_q[cell] * m1 / x - m / x**2
        put("(C') right side - (M gamma c q/(r^2 E)+m'/r-m/r^2)", rC - (M * gam * c * q / (x**2 * E) + m1 / x - m / x**2))
        for nm, y in (("A'", rA), ("B'", rB), ("C'", rC)):
            put(nm + ' right side >= 0', y)
            put(nm + " right side + psi'", y + p1)

        Rw, Fr = B.rows(S, C, lo, ein, 0, False)
        kinds = ['monotone'] * (2 * n) + ['node caps'] * (2 * n) + ['eps_hi row']
        assert len(Rw) == len(kinds)
        for (dd, rhs), kd in zip(Rw, kinds):
            put('LP ' + kd, fl(rhs) - sum(fl(co) * val[k] for k, co in dd.items()))

        Tl_arr = np.array([mi[l + 1] / s[l + 1] - mi[l] / s[l] + 2 * mi[l + 1] * (1 / s[l] - 1 / s[l + 1]) for l in range(n)])
        Ybar_cell = KY * np.cumsum(kj * Tl_arr)
        put('Sec5 Ybar_cell - Ybar', Ybar_cell[cell] - Yb)
        rA_cell = Dj[cell] * (Ybar_cell[cell] + M * cj[cell] * gam / x) / x
        put("Sec5 rA_cell - rA", rA_cell - rA)
        rhs_int = {'A': [cell_int(rA, j) for j in range(n)],
                   'B': [cell_int(rB, j) for j in range(n)],
                   'C': [cell_int(rC, j) for j in range(n)]}
        rA_cell_int = [cell_int(rA_cell, j) for j in range(n)]
        for j, kd, dd, cst in Fr:
            row_val = fl(cst) + sum(fl(co) * val[k] for k, co in dd.items())
            put('LP (%s) row - int cell r%s' % (kd, kd), row_val - rhs_int[kd][j])
            if kd == 'A':
                put('LP (A) row - int cell rA_cell', row_val - rA_cell_int[j])
            put('LP cell bound (%s) - drop in psi+' % kd, row_val - f_drop[j])
        for j in range(n):
            put('T_l - integral', mi[j + 1] / s[j + 1] - mi[j] / s[j] + 2 * mi[j + 1] * (1 / s[j] - 1 / s[j + 1]) - (int_ssg[idx[j + 1]] - int_ssg[idx[j]]))

    pr = [B.F(y) for y in b['chain'][0]]
    C = B.coeffs(S, pr, lo)
    put('Sec6 psibar_j > 0', [float(y) for y in pr])
    KZ = [fl(y) for y in C['KZ']]
    th = [fl(y) for y in C['th']]
    cj = [fl(y) for y in C['c']]
    kj = np.array([fl(y) for y in C['k']])
    Dj = [fl(y) for y in C['D']]
    inv_q = [fl(y) for y in C['inv_q']]
    inv_E = [fl(y) for y in C['inv_E']]
    src_m = cum(kj[cell] * x * sg)

    for j in range(n):
        Rw, Fr = B.rows(S, C, lo, hi, j, True)
        P2, P1 = (fl(y) for y in C['P'][j])
        z = P2 * inv_q[j]
        sl = slice(j * per, (j + 1) * per + 1)
        xj = x[sl]
        Zb_act = KZ[j] * (M / 20 + src_m[-1] - src_m[sl])
        rB_act = Dj[j] * (Zb_act - th[j] * G[sl]) / xj
        rC_act = P1 * inv_E[j] * M * gam[sl] * c[sl] / xj**2 + z * m1[sl] / xj - m[sl] / xj**2

        ks = (0, 1, per // 2, per) if j == 0 else (j * per + 1, j * per + per // 2, (j + 1) * per)
        for k in ks:
            rs, ms, gs = x[k], m[k], gam[k]
            loc = k - j * per
            tail = src_m[-1] - src_m[k]
            o_grid = np.linspace(s[j], rs, 201)
            me = ms * o_grid / rs
            Ze = KZ[j] * (M / 20 + tail + kj[j] * 2 * ms * np.log(rs / o_grid) / rs)
            rB_ext = Dj[j] * (Ze - th[j] * M * gs / o_grid) / o_grid
            rC_ext = P1 * inv_E[j] * M * gs / o_grid**2 + (z - 1) * me / o_grid**2
            put('Sec6 rB >= 0 on the extension', rB_ext)
            put('Sec6 rC >= 0 on the extension', rC_ext)
            put('Sec6 LemmaA ext: Zbar_ext - KZ_j M/s', Ze - KZ[j] * M / o_grid)
            put('Sec6 LemmaA ext: KZ_j M/s - th_j M gamma/s', KZ[j] * M / o_grid - th[j] * M * gs / o_grid)
            put('Sec6 c_j - 1', cj[j] - 1)

            V = np.zeros(2 * (n + 1))
            V[j] = ms * s[j] / rs
            V[n + 1 + j] = gs
            V[j + 1:n + 1] = m[idx][j + 1:]
            V[n + 1 + j + 1:] = gam[idx][j + 1:]
            V[n] = M
            for dd, rhs in Rw:
                put('Sec6 march rows at extended nodes', fl(rhs) - sum(fl(co) * V[q_] for q_, co in dd.items()))

            int_ssg_ext = (2 * ms / rs) * math.log(rs / s[j]) if rs > s[j] else 0.0
            int_ssg_act = int_ssg[(j + 1) * per] - int_ssg[k]
            Tj_ext = V[j + 1] / s[j + 1] - V[j] / s[j] + 2 * V[j + 1] * (1 / s[j] - 1 / s[j + 1])
            put('Sec6 T_j - int s sigma on extended cell', Tj_ext - (int_ssg_ext + int_ssg_act))

            int_rB_ext = float(np.trapezoid(rB_ext, o_grid)) if rs > s[j] else 0.0
            int_rC_ext = float(np.trapezoid(rC_ext, o_grid)) if rs > s[j] else 0.0
            int_rB_act = float(np.trapezoid(rB_act[loc:], xj[loc:])) if loc < per else 0.0
            int_rC_act = float(np.trapezoid(rC_act[loc:], xj[loc:])) if loc < per else 0.0

            best = {}
            for jj, kd, dd, cst in Fr:
                rv = fl(cst) + sum(fl(co) * V[q_] for q_, co in dd.items())
                best[jj] = min(best.get(jj, np.inf), rv)
                if jj == j:
                    if kd == 'B':
                        put('Sec6 march (B) row - int rB incl ext', rv - (int_rB_ext + int_rB_act))
                        put('Sec6 march (B) row - int rB actual', rv - int_rB_act)
                    elif kd == 'C':
                        put('Sec6 march (C) row - int rC incl ext', rv - (int_rC_ext + int_rC_act))
                        put('Sec6 march (C) row - int rC actual', rv - int_rC_act)
            put('Sec6 smallest cell bounds >= 0', list(best.values()))
            put('Sec6 sum of smallest cell bounds - psi+(r*)', sum(best.values()) - pp[k])
            put('Sec6 cell j bound - drop in psi+ on [r*, s_j+1]', best[j] - (pp[k] - pp[(j + 1) * per]))

    put('Sec7 sqrt(eps_hi) sinh(psibar_0) - beta', np.sqrt(float(hi)) * np.sinh(pf[0]) - be)
    return '[%s, %s], %d profiles' % (b['lo_q'], b['hi_q'], len(b['chain'])), R

if __name__ == '__main__':
    ok = True
    tol = -1e-7
    be0 = float(F(o['beta']))
    hyp, K, e0, u0 = run_pointwise(be0)
    print('POSITIVE beta=%.4f E(R1)^2=%.4f' % (u0, e0))
    for d_ in (hyp, K):
        for k, x in d_.items():
            g = x >= tol; ok &= g
            print('   min %-48s % .3e %s' % (k, x, 'OK' if g else 'VIOLATED'))
    g = u0 < B_target; ok &= g
    print('   min %-48s % .3e %s' % ('B - beta', B_target - u0, 'OK' if g else 'VIOLATED'))
    tag, R = full_checks(be0)
    print('POSITIVE, bin', tag, '(minimum over all radii, cells, nodes and profiles)')
    for k, x in R.items():
        g = x >= tol; ok &= g
        print('   min %-48s % .3e %s' % (k, x, 'OK' if g else 'VIOLATED'))
    for be in (0.199641 + 1e-4, B_target + 1e-4, 0.22, 0.25, 0.30):
        hyp, _, _, _ = run_pointwise(be)
        bad = [k for k, x in hyp.items() if x < -1e-5]
        ok &= bool(bad)
        print('NEGATIVE beta=%.6f violates: %s' % (be, bad or 'NOTHING'))
    print('CONTROLS:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)
