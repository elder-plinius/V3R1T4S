"""Search for a nonnegative combination of projection and character inequalities.
SciPy only suggests multipliers. The certificate is an integer contradiction.
"""
from functools import cache
from itertools import product
from math import comb, gcd
import json
from fractions import Fraction
from math import lcm


@cache
def kraw(n,q,r,x):
    return sum((-1)**i*(q-1)**(r-i)*comb(x,i)*comb(n-x,r-i) for i in range(r+1))

def distances(b,n,q,d):
    return [(0,0)]+[(i,j) for i,j in product(range(b+1),range(n+1)) if i+j>=d]

def rows(b,n,q,d,M):
    # Entries are coefficients for ordered pairs including the diagonal.
    D = distances(b,n,q,d)
    for a,t in product(range(b+1),range(n+1)):
        if a+t==0:continue
        c = [kraw(b,2,a,i)*kraw(n,q,t,j) for i,j in D]
        # Summing all nonprincipal characters with this support size.
        # Odd size gives a parity improvement for characters of order two.
        # On pure q-ary supports (prime q), group scalar multiples together.
        delta = 0
        if not t or q==4:delta = M%2
        elif not a:delta = (M%q)*(q-M%q)
        v = delta*c[0] if not t or q==4 else delta*(c[0]//(q-1))
        yield ('K',a,t),c,v

        T = 2**a*q**t
        if T<M:
            k,r = divmod(M,T)
            p = [comb(b-i,a)*comb(n-j,t) for i,j in D]
            yield ('P',a,t),p,p[0]*(k*k*T+(2*k+1)*r)
