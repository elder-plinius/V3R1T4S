"""Coordination census (cutoff 1.45, as in runs 2026-12-15..17) and radius of gyration. usage: motif.py files..."""
import sys, numpy as np
from collections import Counter
for f in sys.argv[1:]:
    L = open(f).read().split('\n'); n = int(L[0].split()[0])
    X = np.array([[float(t) for t in l.split()[1:4]] for l in L[2:2+n]])
    D = np.linalg.norm(X[:, None] - X[None], axis=2); np.fill_diagonal(D, 9); z = (D < 1.45).sum(1)
    c = Counter(z.tolist()); rg = np.sqrt(((X - X.mean(0))**2).sum(1).mean())
    print(f, 'N', n, 'interior Z12..Z16:', ' '.join(f'Z{k} {c.get(k, 0)}' for k in range(12, 17)), f'| Rg {rg:.3f}')
