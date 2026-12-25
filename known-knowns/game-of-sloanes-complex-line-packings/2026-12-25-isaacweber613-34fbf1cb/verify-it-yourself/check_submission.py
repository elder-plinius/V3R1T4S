#!/usr/bin/env python3
"""Coherence of a Game of Sloanes packing, from the definition, with the standard library only.

File layout (table README): 2*d*n numbers, one per line; the real parts of vector 1, of vector 2, ... of vector n,
then the imaginary parts in the same order. Each vector is normalised, then mu = max over j<k of |<phi_j,phi_k>|.
The squared normalised overlaps are exact rationals; only the final square root is rounded (40 digits)."""
import argparse, hashlib, sys
from decimal import Decimal, getcontext
from fractions import Fraction
getcontext().prec = 60
ap = argparse.ArgumentParser()
ap.add_argument('--file', required=True); ap.add_argument('--d', type=int, required=True); ap.add_argument('--n', type=int, required=True)
ap.add_argument('--table', required=True); ap.add_argument('--lb', required=True); ap.add_argument('--best', required=True); ap.add_argument('--sha256')
a = ap.parse_args(); d, n = a.d, a.n
raw = open(a.file, 'rb').read(); digest = hashlib.sha256(raw).hexdigest(); tok = raw.decode('ascii').split()
if len(tok) != 2*d*n: print('FAIL: expected', 2*d*n, 'numbers, got', len(tok)); sys.exit(1)
v = [Fraction(t) for t in tok]
# common integer scale keeps the arithmetic exact and fast
from math import lcm
D = 1
for x in v: D = lcm(D, x.denominator)
z = [int(x*D) for x in v]
re = [z[j*d:(j+1)*d] for j in range(n)]; im = [z[(n+j)*d:(n+j+1)*d] for j in range(n)]
N = [sum(x*x for x in re[j]) + sum(x*x for x in im[j]) for j in range(n)]
if min(N) == 0: print('FAIL: zero vector'); sys.exit(1)
q = []
for j in range(n):
    for k in range(j+1, n):
        r = sum(re[j][i]*re[k][i] + im[j][i]*im[k][i] for i in range(d)); s = sum(re[j][i]*im[k][i] - im[j][i]*re[k][i] for i in range(d))
        q.append((Fraction(r*r + s*s, N[j]*N[k]), j+1, k+1))
m2, j, k = max(q); mu = (Decimal(m2.numerator)/Decimal(m2.denominator)).sqrt()
near = sum(1 for t in q if float(t[0])**.5 > float(mu) - 1e-8)
print('file', a.file, 'sha256', digest); print('d', d, 'n', n, 'pairs', len(q)); print('coherence %.40f' % mu if False else 'coherence ' + str(mu)[:42], 'at vectors', j, k, '; pairs within 1e-8:', near)
eps = Decimal('1e-8'); T, B, L = Decimal(a.table), Decimal(a.best), Decimal(a.lb)
print('below the table value %s by %.10f' % (T, T-mu)); print('below the best other public file %s by %.10f' % (B, B-mu)); print('above the lower bound %s by %.8f' % (L, mu-L))
ok = mu <= T-eps and mu <= B-eps and mu >= L and (a.sha256 is None or a.sha256 == digest)
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
