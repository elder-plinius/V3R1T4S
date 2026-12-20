"""Standalone checker (Python standard library; numpy optional for the Hessian), written from the CCD definition:
V(r) = A(r^-m - B) exp(c/(r-a)) [r<a] + B exp(d/(r-b)) [r<b]; modified Dzugutov: A 3.00, B 2.109, a 1.65,
b 1.94, c 0.52, d 0.55, m 4. Energy = sum over pairs.
usage: python3 check_mdz.py object.xyz table_value"""
import sys, math
A, B, a, b, c, d, m = 3.00, 2.109, 1.65, 1.94, 0.52, 0.55, 4
def read(f):
    L = open(f).read().split('\n'); n = int(L[0].split()[0])
    return [[float(t) for t in l.split()[1:4]] for l in L[2:2+n]]
def eg(X):
    n = len(X); terms = []; G = [[0.0]*3 for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n):
            dx = [X[i][k]-X[j][k] for k in range(3)]; r = math.sqrt(sum(v*v for v in dx))
            if r >= b: continue
            V = D = 0.0
            if r < a:
                e = math.exp(c/(r-a)); rm = r**-m
                V += A*(rm-B)*e; D += A*(-m*rm/r*e + (rm-B)*e*(-c/(r-a)**2))
            e2 = math.exp(d/(r-b)); V += B*e2; D += B*e2*(-d/(r-b)**2)
            terms.append(V); f = D/r
            for k in range(3): G[i][k] += f*dx[k]; G[j][k] -= f*dx[k]
    return math.fsum(terms), G
X = read(sys.argv[1]); table = float(sys.argv[2]); N = len(X)
E, G = eg(X); gn = math.sqrt(sum(v*v for row in G for v in row))
print(f'N {N} energy {E:.10f} gradient_norm {gn:.3e} table {table} margin {E-table:+.6f}')
ok = N == 195 and gn < 1e-8 and E <= table - 1e-4
try:
    import numpy as np
    x = np.array(X).ravel(); h = 1e-5; H = np.empty((3*N, 3*N))
    def g(v): return np.array(eg(v.reshape(-1, 3).tolist())[1]).ravel()
    for k in range(3*N):
        xp = x.copy(); xp[k] += h; xm = x.copy(); xm[k] -= h; H[k] = (g(xp)-g(xm))/(2*h)
    w = np.linalg.eigvalsh(0.5*(H+H.T)); nz = int((abs(w) < 1e-6).sum()); nn = int((w < -1e-6).sum())
    print(f'hessian: zero_modes {nz} negative_modes {nn} lambda7 {sorted(w)[6]:.4f}')
    ok = ok and nz == 6 and nn == 0
except ImportError:
    print('note: numpy not available, Hessian not checked (energy, gradient and margin only)')
print('energy/gradient/margin/hessian OK' if ok else 'CHECK FAILED')
sys.exit(0 if ok else 1)
