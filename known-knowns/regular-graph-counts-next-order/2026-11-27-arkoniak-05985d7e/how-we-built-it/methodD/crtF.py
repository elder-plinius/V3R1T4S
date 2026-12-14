#!/usr/bin/env python3
"""F_D(lambda) at degree d by CRT over small Mersenne primes (2^89-1, 2^107-1, 2^127-1; product 2^323), each pass the
same method-D code (Ddsym2 + svdp) with Dd.PMOD set to that prime, so svdp keeps 16 B values (svdp_n2) instead of 80 B.
Exact while F < product/2: checked against the bound F <= C(C(N,2), dN/2) (labeled d-regular graphs <= edge sets).
usage: crtF.py D 'partition' [...]   -> 'partition;F;seconds;maxrss_children_MB' per type"""
import sys, os, time, resource
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import Dd, Ddsym, Ddsym2, Svdpc
Ddsym2.SALL = Svdpc.S_all
PR = [(1 << 89) - 1, (1 << 107) - 1, (1 << 127) - 1]
PALL = [(1 << e) - 1 for e in (127, 107, 89, 61, 31)]  # 2026-11-26: Mersenne primes, largest first

def primes_for(N, d):
    """fewest primes of PALL whose product exceeds 2 C(C(N,2), dN/2) (the bound on F used below)"""
    b = 2 * comb(N * (N - 1) // 2, d * N // 2); out, M = [], 1
    for P in PALL:
        out.append(P); M *= P
        if M > b: return out
    raise ValueError(('CRT modulus too small', N, d))

def F_mod(lam, d, P):
    Dd.PMOD = P; Dd.set_degree(d)
    if hasattr(Dd, '_IF'): Dd._IF[:] = [1]
    if hasattr(Dd, '_nodes'): Dd._nodes.cache_clear()
    return _F_noassert(lam, d, P)  # = Ddsym2.F_D without its 'total < P/2' assert (true only for the 521-bit modulus)

def _F_noassert(lam, d, P):
    f = lam.count(1); m = lam.count(2); longs = [x for x in lam if x >= 3]
    Q = Ddsym.long_Q(longs, f, m) if longs else {tuple([0] * (2 * d)): 1}
    need = {0: set(), 1: set()}; orig = Dd._S
    def rec_S(side, n, shift):
        need[side].add(tuple(shift)); return 1
    try:
        Dd._S = rec_S
        for inj, c in Q.items():
            if c: Dd.short_extract(f, m, inj)
        tab = {0: Svdpc.S_all(d, 0, f, need[0], P), 1: Svdpc.S_all(d, 1, m, need[1], P)}
        Dd._S = lambda side, n, shift: tab[side][tuple(shift)]
        total = 0
        for inj, c in Q.items():
            if c:
                s = Dd.short_extract(f, m, inj)
                if s: total = (total + c * Dd._m(s)) % P
    finally:
        Dd._S = orig
    return total

def crt(rs):
    x, M = 0, 1
    for r, p in rs:
        t = (r - x) * pow(M, -1, p) % p; x += M * t; M *= p
    return x, M

if __name__ == '__main__':
    if sys.argv[1] == '--bound':
        d, N = int(sys.argv[2]), int(sys.argv[3]); ps = primes_for(N, d)
        print(f'd={d} N={N} bound_bits={(2 * comb(N * (N - 1) // 2, d * N // 2)).bit_length()} primes={[P.bit_length() for P in ps]} product_bits={sum(P.bit_length() for P in ps)}'); sys.exit(0)
    d = int(sys.argv[1])
    for p in sys.argv[2:]:
        lam = tuple(map(int, p.split())); N = sum(lam); t = time.time()
        bound = comb(N * (N - 1) // 2, d * N // 2)
        x, M = crt([(F_mod(lam, d, P), P) for P in primes_for(N, d)])
        assert 2 * bound < M, ('CRT modulus too small', N)
        rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss // 1024
        print(f'{p};{x};{time.time()-t:.1f};{rss}', flush=True)
