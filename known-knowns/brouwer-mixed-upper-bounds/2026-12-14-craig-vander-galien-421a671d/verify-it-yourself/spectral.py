"""First integer verifier. Fourier inversion over binary and ternary coordinates."""
from collections import Counter
from functools import cache
from math import comb,gcd,prod
from itertools import product
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent

import exact
from model import decode
from dual import rows,distances,kraw

def shell(spec,M,x,y,r,z):
    b,n,q,d=spec
    assert 0<=x<=b and 0<=y<=n and q==3
    blocks=[(x,2),(b-x,2),(y,3),(n-y,3)]
    I=list(product(*(range(h+1) for h,Q in blocks)))
    assert len(I)==len(z)
    F=Counter()
    for k in I:
        value=sum(v*prod(kraw(h,Q,i,j) for (h,Q),i,j in zip(blocks,a,k))
                  for v,a in zip(z,I) if v)
        if k==(0,0,0,0): volume=value
        u,v,w,t=k
        # Count choices that split a fixed character support in this way.
        mult=comb(u+v,u)*comb(b-u-v,x-u)*comb(w+t,w)*comb(n-w-t,y-w)
        F[u+v,w+t]+=mult*value**2
    P=2**b*q**n
    line=[M*sum(c*kraw(b,2,u,i)*kraw(n,q,w,j) for (u,w),c in F.items())
          for i,j in distances(*spec)]
    line[0]+=P*comb(b,x)*comb(n,y)*(P*r*(r+1)-M*(2*r+1)*volume)
    return [g//gcd(*line) for g in line]

def check(t,c):
    spec=decode(t)
    M=c['exclude']
    exact.ints([M,c['margin']])
    assert M>=2 and spec[3]>=2 and spec[2]==3 and spec[0]>0
    D=distances(*spec)
    simple={tag:[M*x-(h if i==0 else 0) for i,x in enumerate(raw)]
            for tag,raw,h in rows(*spec,M)}
    values=[0]*len(D)
    for w,rule in c['terms']:
        exact.ints([w,rule[1:]])
        assert w>0
        v=shell(spec,M,*rule[1:]) if rule[0]=='S' else simple[tuple(rule)]
        for j,g in enumerate(v):values[j]+=w*g
    gap=-values[0]-(M-1)*max(values[1:])
    assert gap==c['margin']>0
    return M-1
