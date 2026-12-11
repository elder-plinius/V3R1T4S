#!/usr/bin/env python3
"""Standalone check of A014377(13) from the package files (Python 3 standard library; gcc for check 4).
Run from the package folder: python3 -I verify-it-yourself/check.py"""
import os, re, subprocess, sys, tempfile, shutil
from fractions import Fraction
from math import factorial
from collections import Counter
ok = True

def parts(n, m=None):
    m = n if m is None else m
    if n == 0:
        yield (); return
    for k in range(min(n, m), 0, -1):
        for r in parts(n - k, k):
            yield (k,) + r

def z(lam):
    c = Counter(lam); v = 1
    for k, e in c.items(): v *= k ** e * factorial(e)
    return v

def bfile(p):
    return {int(a): int(b) for a, b in (l.split() for l in open(p) if l.strip() and not l.startswith('#') and len(l.split()) == 2)}

# (1) every partition of 26 has exactly one F value; U(26) = sum F/z is an integer and equals the table
F = {}
for l in open('object/F_N26.txt'):
    if l.startswith('#'): continue
    p, v = l.rstrip('\n').split(';'); F[tuple(map(int, p.split()))] = int(v)
P26 = list(parts(26)); s = sum(Fraction(F[l], z(l)) for l in P26 if l in F)
tab = {}
for l in open('object/U7_C7.txt'):
    if not l.startswith('#'):
        n, u, c = map(int, l.split()); tab[n] = (u, c)
c1 = len(F) == len(P26) and all(l in F for l in P26) and s.denominator == 1 and s == tab[26][0]
print(f"(1) types {len(F)} of {len(P26)} partitions of 26, sum F/z integer {s.denominator == 1}, == U(26): {s == tab[26][0]}"); ok &= c1
# (2) C(2n) is the inverse Euler transform of U(2n), n = 0..13
a = [tab[2 * n][0] for n in range(14)]; b = [0] * 14; c = [0] * 14
for n in range(1, 14):
    b[n] = n * a[n] - sum(b[k] * a[n - k] for k in range(1, n))
    c[n] = (b[n] - sum(j * c[j] for j in range(1, n) if n % j == 0)) // n
c2 = all(c[n] == tab[2 * n][1] for n in range(1, 14)); print(f"(2) C == inverse Euler of U, N=2..26: {c2}"); ok &= c2
# (3) published terms
ba, bc = bfile('the-record-we-beat/b165628.txt'), bfile('the-record-we-beat/b014377.txt')
c3 = all(tab[2 * n][0] == v for n, v in ba.items()) and all(tab[2 * n][1] == v for n, v in bc.items() if n >= 1) and max(bc) == 12
print(f"(3) U(0..24) == A165628 ({len(ba)} terms) and C(2..24) == A014377 n=1..{max(bc)}: {c3}"); ok &= c3
# (4) method A rerun to N=20 (minutes) agrees with U; (5) U(26) == method A's stored U_A(26)
d = tempfile.mkdtemp()
try:
    subprocess.run(['gcc', '-O2', '-o', os.path.join(d, 'cubic'), 'how-we-built-it/methodA/cubic.c'], check=True)
    o = subprocess.run([sys.executable, '-I', 'how-we-built-it/methodA/driver.py', '--bin', os.path.join(d, 'cubic'), '--deg', '7', '--nmax', '20',
                        '--nprimes', '8', '--pivot', 'max', '--dumpU'], capture_output=True, text=True).stdout
finally:
    shutil.rmtree(d)
UA = {int(m.group(1)): int(m.group(2)) for m in re.finditer(r'(?m)^(\d+) (\d+) ', o)}
mis = [N for N in UA if N % 2 == 0 and N in tab and UA[N] != tab[N][0]]
c4 = len([N for N in UA if N % 2 == 0 and 8 <= N <= 20]) >= 7 and not mis
print(f"(4) method A rerun N<=20: {len(UA)} values, mismatches with U {mis}"); ok &= c4
st = {int(l.split()[0]): int(l.split()[1]) for l in open('how-we-built-it/methodA/A_terms_d7.txt') if re.match(r'^\d+ \d+', l)}
c5 = st.get(26) == tab[26][0]
print(f"(5) U(26) == method A U_A(26) (how-we-built-it/methodA/A_terms_d7.txt): {c5}; A014377(13) = C_7(26) = {tab[26][1]}"); ok &= c5
print('PASS' if ok else 'FAIL')
