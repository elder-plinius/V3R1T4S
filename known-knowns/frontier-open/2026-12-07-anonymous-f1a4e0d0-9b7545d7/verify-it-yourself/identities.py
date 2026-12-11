"""PROOF.md Section 1, 2, 3 complete verification:
  (a) Exact symbolic computer algebra via genuine sp.diff of the full spherical Class K metric
      tensor (checker/ricci_sp.py, zero hand-typed metric derivatives, zero float literals);
  (b) Independent second engine in Cartesian coordinates (also using genuine sp.diff of the
      4x4 Cartesian metric tensor, textbook Christoffel/Riemann/Ricci/Einstein formulas,
      40-digit mpmath arithmetic) cross-checked at 120 random points.
"""
import os, sys, random, time
import sympy as sp
import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ricci_sp

ok = True
def rep(name, cond):
    global ok
    ok &= bool(cond)
    print(f"{name}: {'OK' if cond else 'FAIL'}", flush=True)

t0 = time.time()

# ---------- (a) Exact symbolic sp.diff spherical verification ----------
print("=== Part (a): Exact symbolic sp.diff spherical metric verification ===", flush=True)
ok &= ricci_sp.verify_all(verbose=True)

# ---------- (b) Independent second engine: Cartesian coordinates, genuine sp.diff, 40-digit mpmath ----------
print("=== Part (b): Independent 40-digit Cartesian sp.diff engine (120 random points) ===", flush=True)
mp.mp.dps = 40
X = sp.symbols('x y z', real=True)
P0 = sp.symbols('r0 A0 A1 A2 H0 H1 U0 U1 U2')
R = sp.sqrt(sum(t * t for t in X))
dr = R - P0[0]
Ef = sp.exp(P0[1] + P0[2] * dr + P0[3] * dr**2 / 2)
Hf = P0[4] + P0[5] * dr
Uf = P0[6] + P0[7] * dr + P0[8] * dr**2 / 2
gm = sp.zeros(4, 4)
gm[0, 0] = -Ef**2
gm[0, 1] = gm[1, 0] = -Uf
for i in range(3):
    for j in range(3):
        gm[i + 1, j + 1] = (sp.Integer(1) if i == j else sp.Integer(0)) + (sp.Integer(1) / Hf - sp.Integer(1)) * X[i] * X[j] / R**2

args = list(X) + list(P0)
fl = lambda e: sp.lambdify(args, e, 'mpmath')
g0 = [[fl(gm[a, b]) for b in range(4)] for a in range(4)]
d1 = [[[fl(sp.diff(gm[a, b], X[k])) for k in range(3)] for b in range(4)] for a in range(4)]
d2 = [[[[fl(sp.diff(gm[a, b], X[k], X[l])) for l in range(3)] for k in range(3)] for b in range(4)] for a in range(4)]

def ein_cartesian(pt, par):
    z = list(pt) + list(par)
    R4 = range(4)
    g = mp.matrix(4, 4)
    D = [[[mp.mpf(0)] * 4 for _ in R4] for _ in R4]
    DD = [[[[mp.mpf(0)] * 4 for _ in R4] for _ in R4] for _ in R4]
    for a in R4:
        for b in R4:
            g[a, b] = g0[a][b](*z)
            for k in range(3):
                D[k + 1][a][b] = d1[a][b][k](*z)
                for l in range(3):
                    DD[k + 1][l + 1][a][b] = d2[a][b][k][l](*z)
    gi = g**-1
    Gl = [[[(D[c][a][b] + D[b][a][c] - D[a][b][c]) / 2 for c in R4] for b in R4] for a in R4]
    Gu = [[[mp.fsum(gi[a, e] * Gl[e][b][c] for e in R4) for c in R4] for b in R4] for a in R4]
    def Rm(a, b, c, d):
        return (DD[b][c][a][d] + DD[a][d][b][c] - DD[a][c][b][d] - DD[b][d][a][c]) / 2 + \
               mp.fsum(Gl[e][b][c] * Gu[e][a][d] - Gl[e][b][d] * Gu[e][a][c] for e in R4)
    Ric = [[mp.fsum(gi[a, c] * Rm(a, b, c, d) for a in R4 for c in R4) for d in R4] for b in R4]
    Rs = mp.fsum(gi[a, b] * Ric[a][b] for a in R4 for b in R4)
    return g, Ric, [[Ric[a][b] - g[a, b] * Rs / 2 for b in R4] for a in R4]

# Positive control: Schwarzschild vacuum at axis and equator
Mq = mp.mpf(10) / 3
r_ = mp.mpf(15)
hs = 1 - 2 * Mq / r_
sch = (r_, mp.log(hs) / 2, Mq / (r_**2 * hs), mp.diff(lambda x: Mq / (x * x - 2 * Mq * x), r_), hs, 2 * Mq / r_**2, 0, 0, 0)
for label, pt in (('axis', (r_, 0, 0)), ('equator', (0, r_, 0))):
    G2 = ein_cartesian(pt, sch)[2]
    mx = max(abs(G2[a][b]) for a in range(4) for b in range(4))
    rep(f"Cartesian engine, Schwarzschild vacuum ({label}) max|G| = {mp.nstr(mx, 3)}", mx < mp.mpf('1e-25'))

# 120 random points testing all 7 identities (I1, I2, I3, I4, I5 s=+1, I5 s=-1, I6)
random.seed(20261206)
rnd = lambda a, b: mp.mpf(random.randint(0, 10**6)) / 10**6 * (b - a) + a
worst = mp.mpf(0)
npt = 120
for _ in range(npt):
    r0 = rnd(10, 20); A0 = rnd(-mp.mpf('0.6'), -mp.mpf('0.1'))
    A1 = rnd(-mp.mpf('0.1'), mp.mpf('0.1')); A2 = rnd(-mp.mpf('0.1'), mp.mpf('0.1'))
    H = rnd(mp.mpf('0.35'), 1); H1 = rnd(-mp.mpf('0.3'), mp.mpf('0.3'))
    U = rnd(-mp.mpf('0.4'), mp.mpf('0.4')); U1 = rnd(-mp.mpf('0.2'), mp.mpf('0.2')); U2 = rnd(-mp.mpf('0.2'), mp.mpf('0.2'))
    par = (r0, A0, A1, A2, H, H1, U, U1, U2)
    Ev = mp.exp(A0); Q = mp.sqrt(H); Nn = mp.sqrt(Ev**2 + U**2); vv = U / Ev
    Tt = mp.sqrt(Ev**2 + H * U**2); ta = Tt / Ev
    psi1 = (U1 - U * A1) / Nn; N1 = (Ev**2 * A1 + U * U1) / Nn
    psi2 = (U2 - U1 * A1 - U * A2) / Nn - psi1 * N1 / Nn
    sg = (1 - H - r0 * H1) / (2 * r0**2) + (1 - H) / (2 * r0**2)
    res = []

    # Axis point (x = r0, y = 0, z = 0) -> theta = 0
    g, Ric, G2 = ein_cartesian((r0, 0, 0), par)
    # I3
    res.append((Ric[0][0] / Ev**2,
                Ev**2 * H / Tt**2 * (A2 + A1 * (H1 / (2 * H) - (Ev**2 * A1 + H1 * U**2 / 2 + H * U * U1) / Tt**2 + 2 * A1 + 2 * (1 + vv**2) / r0))))
    # I5 (k^0 = 1/E) and I6 (k^0 = 1)
    tot = mp.mpf(0)
    for s in (1, -1):
        kr = H * U + s * Q * Tt  # for k = (1, kr, 0, 0)
        assert abs(-Ev**2 - 2 * U * kr + kr**2 / H) < mp.mpf('1e-30')
        val_k1 = G2[0][0] + 2 * kr * G2[0][1] + kr**2 * G2[1][1]  # G(k, k) with k^0 = 1
        de = Q * vv * (2 - H + H * vv**2)
        res.append((val_k1 / Ev**2,
                    2 * Q * (1 + vv**2) * (ta + s * Q * vv)**2 / (r0 * ta**2) * (
                        s * psi1 * (ta**3 - s * de) / mp.sqrt(1 + vv**2) + A1 * ta**2 * (Q - s * vv * ta / (1 + vv**2)) - H1 / (2 * Q))))
        tot += (Tt**3 + s * Ev**3 * de) * val_k1 / (Tt + s * Q * U)**2
    res.append((tot, 2 * Tt / r0 * (-H1 * (Ev**2 + U**2) + 2 * H * A1 * (Ev**2 + (2 * H - 1) * U**2))))

    # Equator point (x = 0, y = r0, z = 0) -> theta = pi/2 (dx = -r dtheta => d_x = -(1/r) d_theta)
    g, Ric, G2 = ein_cartesian((0, r0, 0), par)
    for s in (1, -1):
        kx = U + s * Nn  # for k = (1, kx, 0, 0) -> k^0 = 1, so k/E has k^0 = 1/E and k^theta = -kx/(r E) = (-U - s N)/(r E)
        assert abs(-Ev**2 - 2 * U * kx + kx**2) < mp.mpf('1e-30')
        val = G2[0][0] + 2 * kx * G2[0][1] + kx**2 * G2[1][1]
        x1 = A1 + s * psi1; x2 = A2 + s * psi2
        form = H * x2 + H1 / 2 * x1 + H / r0 * x1 + H * (1 - s * U / Nn) * x1 * A1 + (1 + s * U / Nn) * sg
        res.append((val / Ev**2, Nn / (Nn - s * U) * form))
    # I4: Eulerian unit normal n = (1/N, U/N, 0, 0) in Cartesian (x=0, y=r0, z=0)
    n0 = 1 / Nn; nx = U / Nn
    assert abs(n0**2 * (-Ev**2) - 2 * U * n0 * nx + nx**2 + 1) < mp.mpf('1e-30')
    res.append((G2[0][0] * n0**2 + 2 * G2[0][1] * n0 * nx + G2[1][1] * nx**2,
                (1 - H - r0 * H1) / r0**2 - H * U1**2 / (4 * Nn**2)))

    for a_, b_ in res:
        worst = max(worst, abs(a_ - b_) / max(abs(a_), abs(b_), mp.mpf('1e-12')))

print(f"second engine: {npt} points, 7 identities each; worst relative difference {mp.nstr(worst, 3)}", flush=True)
rep("second engine agrees to 1e-10", worst < mp.mpf('1e-10'))
print(f"Total elapsed: {time.time() - t0:.2f} s", flush=True)
print("IDENTITIES:", "PASS" if ok else "FAIL", flush=True)
sys.exit(0 if ok else 1)
