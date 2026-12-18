from functools import cache
from math import comb,factorial

def fall(n,k):return comb(n,k)*factorial(k)

@cache
def kernel(q,s,l,z,p,b,c,f):
    if p+f<s:return 0
    color = sum(comb(p,a)*comb(f,s-a)*(q-2)**a*(-1)**(s-a) for a in range(s+1))
    binary = sum((-1)**r*comb(l,r)*fall(p+f-s,l-r)*fall(z,l-r)*fall(b,r)*fall(c,r)
                 for r in range(l+1))
    return color*binary
