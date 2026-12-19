"""Finnis-Sinclair iron (1986 modified parameters) core: 40-digit Decimal energy/gradient,
double-precision analytic Hessian, Newton polish (numpy). Standard library + numpy only."""
import math
from decimal import Decimal as D, getcontext
import numpy as np
getcontext().prec = 40
# Modified Fe parameters (Finnis and Sinclair, Phil. Mag. A 53, 161, 1986) as used by the CCD FS_Fe table
PD = dict(d=D('3.569745'), A=D('1.828905'), beta=D('1.8'), c=D('3.40'),
          c0=D('1.2371147'), c1=D('-0.3592185'), c2=D('-0.0385607'))
PF = {k: float(v) for k, v in PD.items()}

def load(path):
    rows = []
    for line in open(path):
        t = line.split()
        if len(t) >= 3:
            try:
                v = [s.replace('D', 'E') for s in t[-3:]]; [float(s) for s in v]; rows.append(v)
            except ValueError:
                pass
    return rows

def eg_dec(rows):
    X = [[D(s) for s in r] for r in rows]; n = len(X); p = PD
    rho = [D(0)] * n; Ev = D(0); pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            dv = [X[i][k] - X[j][k] for k in range(3)]
            r = (dv[0]*dv[0] + dv[1]*dv[1] + dv[2]*dv[2]).sqrt()
            if r < p['d']:
                t = r - p['d']; phi = t*t*(1 + p['beta']*t/p['d']); rho[i] += phi; rho[j] += phi
                pairs.append((i, j, dv, r))
                if r < p['c']:
                    s = r - p['c']; Ev += s*s*(p['c0'] + p['c1']*r + p['c2']*r*r)
    for i in range(n): Ev -= p['A'] * rho[i].sqrt()
    w = [-p['A'] / (2 * rho[i].sqrt()) for i in range(n)]
    G = [[D(0)]*3 for _ in range(n)]
    for i, j, dv, r in pairs:
        t = r - p['d']; dphi = 2*t + 3*p['beta']*t*t/p['d']; dV = D(0)
        if r < p['c']:
            s = r - p['c']; dV = 2*s*(p['c0'] + p['c1']*r + p['c2']*r*r) + s*s*(p['c1'] + 2*p['c2']*r)
        f = (dV + (w[i] + w[j]) * dphi) / r
        for k in range(3):
            G[i][k] += f*dv[k]; G[j][k] -= f*dv[k]
    return Ev, G

def gnorm_dec(G):
    return sum(x*x for row in G for x in row).sqrt()

def arr(rows):
    return np.array([[float(s) for s in r] for r in rows])

def energy_grad_np(X):
    p = PF; X = np.asarray(X, float).reshape(-1, 3); N = len(X)
    dv = X[:, None, :] - X[None, :, :]; r = np.sqrt((dv*dv).sum(-1)); np.fill_diagonal(r, np.inf)
    d, c, b = p['d'], p['c'], p['beta']; md = r < d; mc = r < c
    rs = np.where(md, r, 1.0); t = rs - d; s = rs - c
    phi = np.where(md, t*t*(1 + b*t/d), 0.0)
    V = np.where(mc, s*s*(p['c0'] + p['c1']*rs + p['c2']*rs*rs), 0.0)
    rho = phi.sum(1); E = 0.5*V.sum() - p['A']*np.sqrt(rho).sum()
    dphi = np.where(md, 2*t + 3*b*t*t/d, 0.0)
    dV = np.where(mc, 2*s*(p['c0'] + p['c1']*rs + p['c2']*rs*rs) + s*s*(p['c1'] + 2*p['c2']*rs), 0.0)
    w = -p['A']/(2*np.sqrt(rho)); F = dV + (w[:, None] + w[None, :])*dphi
    u = np.where(md[:, :, None], dv/rs[:, :, None], 0.0)
    g = (F[:, :, None]*u).sum(1)
    return E, g

def hessian_np(X):
    p = PF; X = np.asarray(X, float).reshape(-1, 3); N = len(X); n = 3*N
    d, c, b = p['d'], p['c'], p['beta']
    dv = X[:, None, :] - X[None, :, :]; r = np.sqrt((dv*dv).sum(-1)); np.fill_diagonal(r, np.inf)
    md = r < d; mc = r < c; rs = np.where(md, r, 1.0); t = rs - d; s = rs - c
    dphi = np.where(md, 2*t + 3*b*t*t/d, 0.0); ddphi = np.where(md, 2 + 6*b*t/d, 0.0)
    dV = np.where(mc, 2*s*(p['c0'] + p['c1']*rs + p['c2']*rs*rs) + s*s*(p['c1'] + 2*p['c2']*rs), 0.0)
    ddV = np.where(mc, 2*(p['c0'] + p['c1']*rs + p['c2']*rs*rs) + 4*s*(p['c1'] + 2*p['c2']*rs) + 2*s*s*p['c2'], 0.0)
    phi = np.where(md, t*t*(1 + b*t/d), 0.0); rho = phi.sum(1); sr = np.sqrt(rho)
    w = -p['A']/(2*sr); wp = p['A']/(4*sr**3)
    u = np.where(md[:, :, None], dv/rs[:, :, None], 0.0)
    H = np.zeros((n, n)); I = np.eye(3); G = np.zeros((N, n))
    for i in range(N):
        for j in range(i + 1, N):
            if not md[i, j]: continue
            uu = np.outer(u[i, j], u[i, j])
            A2 = ddV[i, j] + (w[i] + w[j])*ddphi[i, j]
            B2 = (dV[i, j] + (w[i] + w[j])*dphi[i, j]) / r[i, j]
            K = A2*uu + B2*(I - uu)
            si = slice(3*i, 3*i+3); sj = slice(3*j, 3*j+3)
            H[si, si] += K; H[sj, sj] += K; H[si, sj] -= K; H[sj, si] -= K
            v = dphi[i, j]*u[i, j]
            G[i, si] += v; G[i, sj] -= v; G[j, si] += v; G[j, sj] -= v
    for i in range(N):
        H += wp[i] * np.outer(G[i], G[i])
    return H

def polish_np(X, tol=1e-12, maxit=60):
    """Newton polish in double precision with the analytic Hessian (rigid modes regularised)."""
    X = np.asarray(X, float).reshape(-1, 3).copy(); N = len(X)
    E, g = energy_grad_np(X); gn = np.linalg.norm(g)
    for it in range(maxit):
        if gn < tol: break
        H = hessian_np(X); dx = np.linalg.solve(H + 1e-10*np.eye(3*N), -g.ravel())
        step = 1.0; ok = False
        for _ in range(30):
            Xn = X + step*dx.reshape(N, 3); En, gnew = energy_grad_np(Xn); gnn = np.linalg.norm(gnew)
            if gnn < gn: ok = True; break
            step *= 0.5
        if not ok: break
        X, E, g, gn = Xn, En, gnew, gnn
    return X, E, gn, it

def geometry(X):
    X = np.asarray(X, float).reshape(-1, 3); N = len(X)
    Dm = np.sqrt(((X[:, None] - X[None])**2).sum(-1)); np.fill_diagonal(Dm, 1e9)
    dmin = float(Dm.min()); seen = {0}; st = [0]
    while st:
        i = st.pop()
        for j in range(N):
            if j not in seen and Dm[i, j] < PF['d']: seen.add(j); st.append(j)
    return dmin, len(seen) == N
