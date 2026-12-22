"""Python wrapper: Dzugutov potentials (constants from the CCD potential page, fetched 2026-12-15)."""
import ctypes, os, numpy as np
from scipy.optimize import minimize
_L = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'libdz.dylib'))
_L.dz_eg.restype = ctypes.c_double
_L.dz_eg.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
_L.dz_pair.restype = ctypes.c_double; _L.dz_pair.argtypes = [ctypes.c_double]
_L.dz_set.argtypes = [ctypes.c_double]*6 + [ctypes.c_int]
_L.dz_atomE.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
PARAMS = {'original': (5.82, 1.280, 1.87, 1.94, 1.10, 0.27, 16),
          'modified': (3.00, 2.109, 1.65, 1.94, 0.52, 0.55, 4)}
def use(name='modified'):
    _L.dz_set(*PARAMS[name])
use('modified')
def eg(x):
    x = np.ascontiguousarray(x, dtype=np.float64).ravel(); g = np.empty_like(x)
    e = _L.dz_eg(len(x)//3, x.ctypes.data, g.ctypes.data); return e, g
def energy(x):
    x = np.ascontiguousarray(x, dtype=np.float64).ravel()
    return _L.dz_eg(len(x)//3, x.ctypes.data, None)
def atomE(x):
    x = np.ascontiguousarray(x, dtype=np.float64).ravel(); ea = np.empty(len(x)//3)
    _L.dz_atomE(len(x)//3, x.ctypes.data, ea.ctypes.data); return ea
def pair(r): return _L.dz_pair(r)
def relax(x, gtol=1e-8, maxiter=20000):
    r = minimize(eg, np.asarray(x, float).ravel(), jac=True, method='L-BFGS-B',
                 options={'maxiter': maxiter, 'gtol': gtol, 'ftol': 1e-16, 'maxcor': 30})
    return r.fun, r.x.reshape(-1, 3)
def read_points(path):
    L = open(path).read().split('\n'); n = int(L[0].split()[0])
    X = np.array([[float(v) for v in l.split()[1:4]] for l in L[2:2+n]]); return X
def write_points(path, X, E, note=''):
    with open(path, 'w') as f:
        f.write(f'{len(X):6d}\nEnergy {E:.10f} {note}\n')
        for p in X: f.write(f'LA {p[0]: .12f} {p[1]: .12f} {p[2]: .12f}\n')
