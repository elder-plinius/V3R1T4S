"""Certify a modified-Dzugutov cluster: float64 relax, 30-digit mpmath polish, double Hessian.
usage: python certify.py points_file [--potential modified]"""
import sys, os, json, numpy as np, mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dz
mp.mp.dps = 30
def mp_params(name):
    A,B,a,b,c,d,m = dz.PARAMS[name]
    return [mp.mpf(str(v)) for v in (A,B,a,b,c,d)] + [m]
def mp_eg(X, P):
    A,B,a,b,c,d,m = P; n = len(X); E = mp.mpf(0); G = [[mp.mpf(0)]*3 for _ in range(n)]
    Xf = np.array([[float(v) for v in p] for p in X])
    for i in range(n):
        dd = Xf[i+1:] - Xf[i]; r2 = (dd**2).sum(1); js = np.nonzero(r2 < 1.94**2 + 1e-6)[0] + i + 1
        for j in js:
            dx = [X[i][k]-X[j][k] for k in range(3)]; r = mp.sqrt(dx[0]**2+dx[1]**2+dx[2]**2)
            V = mp.mpf(0); D = mp.mpf(0)
            if r < a:
                x = r-a; e = mp.exp(c/x); rm = r**(-m)
                V += A*(rm-B)*e; D += A*(-m*rm/r*e + (rm-B)*e*(-c/(x*x)))
            if r < b:
                y = r-b; e = mp.exp(d/y); V += B*e; D += B*e*(-d/(y*y))
            E += V; f = D/r
            for k in range(3): G[i][k] += f*dx[k]; G[j][k] -= f*dx[k]
    return E, G
def hessian(x, h=1e-5):
    n3 = len(x); H = np.empty((n3, n3))
    for k in range(n3):
        xp = x.copy(); xp[k] += h; xm = x.copy(); xm[k] -= h
        H[k] = (dz.eg(xp)[1] - dz.eg(xm)[1]) / (2*h)
    return 0.5*(H+H.T)
def certify(X0, name='modified', gtol=1e-10, maxit=8):
    dz.use(name); P = mp_params(name)
    e, X = dz.relax(X0, gtol=1e-10)
    Xm = [[mp.mpf(repr(float(v))) for v in p] for p in X]
    gn = None
    for it in range(maxit):
        E, G = mp_eg(Xm, P)
        gn = mp.sqrt(sum(g**2 for row in G for g in row))
        if gn < gtol: break
        x = np.array([float(v) for p in Xm for v in p]); H = hessian(x)
        w, V = np.linalg.eigh(H); keep = np.abs(w) > 1e-6
        g = np.array([float(v) for row in G for v in row])
        step = V[:, keep] @ ((V[:, keep].T @ g) / w[keep])
        Xm = [[Xm[i][k] - mp.mpf(repr(float(step[3*i+k]))) for k in range(3)] for i in range(len(Xm))]
    E, G = mp_eg(Xm, P); gn = mp.sqrt(sum(g**2 for row in G for g in row))
    x = np.array([float(v) for p in Xm for v in p]); w = np.linalg.eigvalsh(hessian(x))
    nzero = int((np.abs(w) < 1e-6).sum()); nneg = int((w < -1e-6).sum())
    return {'N': len(X0), 'energy': mp.nstr(E, 20), 'energy_float': float(E), 'grad_norm': mp.nstr(gn, 5),
            'grad_ok': bool(gn < gtol), 'zero_modes': nzero, 'negative_modes': nneg,
            'lambda7': float(np.sort(w)[6]), 'certified': bool(gn < gtol and nzero == 6 and nneg == 0)}, x.reshape(-1,3)
if __name__ == '__main__':
    name = 'modified'
    if '--potential' in sys.argv: name = sys.argv[sys.argv.index('--potential')+1]
    res, _ = certify(dz.read_points(sys.argv[1]), name)
    print(json.dumps(res))
