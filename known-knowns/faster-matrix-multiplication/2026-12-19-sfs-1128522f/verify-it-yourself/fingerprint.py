"""Compare public factors with a saved program independently of how it is scheduled.

For each product t arrange its coefficients as U_t:2x6, V_t:6x7 and W_t:7x2.
Take X_t=U_t V_t W_t and the two cyclic rotations.  Simultaneous coordinate
changes P U Q^-1, Q V R^-1, R W P^-1 conjugate X_t and each rotation by
a common matrix. Therefore the multiset of traces of X_i X_j at i<j is
unchanged by such coordinate changes, by product permutations and by per-term
rescalings whose product is one. Unequal histograms distinguish orbits.
Equal histograms give no conclusion. A different circuit can also exist on
exactly the same factors.  All products below use Python integers.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from exact import load, parse, check, require, target, product
import sys

def tables(z):
    if 'u_fresh' in z:
        check(z)
        u,v,w=(s[0] for s in parse(z))
        w=[{i:row[t] for i,row in enumerate(w) if t in row} for t in range(65)]
    elif 'u_sparse' in z:
        def rows(k):
            a=z[k+'_sparse']
            return [dict(zip(a[str(t)]['i'],a[str(t)]['c']))for t in range(65)]
        u,v,w=map(rows,'uvw')
    else:
        u,v,w=([{j:x for j,x in enumerate(row) if x}for row in z[k]]for k in 'uvw')
    obj=[u,v,w]
    for a,n in zip(obj,(12,42,14)):
        require(len(a)==65 and all(f and all(type(i)==int and 0<=i<n and type(x)==int and x!=0 for i,x in f.items()) for f in a),'bad raw factor')
    out=product(u,v,[{t:f[d] for t,f in enumerate(w) if d in f}for d in range(14)])
    require(out==[target(h%2,h//2)for h in range(14)],'input not a product')
    return obj

def dense(row,m,n):
    return [[row.get(i*n+j,0)for j in range(n)]for i in range(m)]
def mul(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col))for col in cols]for row in a]
def inner(a,b):
    return sum(x*y for row,col in zip(a,zip(*b))for x,y in zip(row,col))
def rank(a):
    a=[row[:]for row in a];p=0
    for j in range(len(a[0])):
        i=next((i for i in range(p,len(a))if a[i][j]),None)
        if i is None:continue
        a[i],a[p]=a[p],a[i]
        for k in range(p+1,len(a)):
            if a[k][j]:
                a[k]=[x*a[p][j]-y*a[k][j]for x,y in zip(a[k],a[p])]
        p+=1
    return p

def fingerprint(z):
    families=tables(z)
    mat=[[dense(r,*shape) for r in axis] for axis,shape in zip(families,((2,6),(6,7),(7,2)))]
    nat=sum(len(r)for f in families for r in f)-144
    profiles=Counter(tuple(rank(x) for x in g)for g in zip(*mat))
    print('naive',nat,'ranks',sorted(profiles.items()))
    result=[profiles]
    for k in range(3):
        seq=[mul(mul(*x[:2]),x[2]) for x in zip(*(mat[k:]+mat[:k]))]
        single=Counter(sum(row[j]for j,row in enumerate(x)) for x in seq)
        require(sum(x*f for x,f in single.items())==84,'trace sum')
        double=Counter(inner(x,y)for x,y in combinations(seq,2))
        print('axis',k,'traces',sorted(single.items()),'pair traces',sorted(double.items()))
        result.extend((single,double))
    return result

if __name__=='__main__':
    got=None
    for p in sys.argv[1:]:
        print(Path(p).name)
        h=fingerprint(load(p))
        if got is None:got=h
        else:print('different from first:',[k for k,(a,b) in enumerate(zip(got,h)) if a!=b])
