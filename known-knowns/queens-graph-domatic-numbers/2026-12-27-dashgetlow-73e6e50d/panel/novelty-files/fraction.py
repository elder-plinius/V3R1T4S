# Construct an exact fractional cover by averaging over board symmetries.
# A square orbit is determined by sorted distances to its two nearest edges.
import numpy as np
from fractions import Fraction as F
from pathlib import Path
import json
orbits=[tuple(sorted((min(r,11-r),min(c,11-c)))) for r in range(12) for c in range(12)]
idx=[sorted(set(orbits)).index(a) for a in orbits]
v=list(np.bincount(idx))+[16]
cols={}
for k in [7,8]:
    for s in np.fromfile('../../claim/data/n12-k%d.bin'%k,dtype=np.uint8).reshape(-1,k)[:25000]:
        col=tuple(np.bincount([idx[q] for q in s],minlength=21))+(int(k==7),)
        cols.setdefault(col,list(map(int,s)))
m=len(cols)
A=np.hstack((np.array(list(cols)).T,np.eye(22)))
cost=np.r_[np.zeros(m),np.ones(22)]
basis=np.arange(m,m+22)
for _ in range(800):
    B=A[:,basis]
    x=np.linalg.solve(B,v)
    if cost[basis]@x<1e-7:break
    t=(cost-np.linalg.solve(B.T,cost[basis])@A).argmin()
    d=np.linalg.solve(B,A[:,t])
    basis[np.where(d>1e-9,np.maximum(0,x)/np.maximum(d,1e-10),np.inf).argmin()]=t
print('phase 1',cost[basis]@x)
assert cost[basis]@x<1e-7
sol=[(list(cols.values())[j],F(float(z)).limit_denominator(10**8)) for j,z in zip(basis,x) if z>1e-8]
assert sum(t for _,t in sol)==20 and sum(t for s,t in sol if len(s)==7)==16
assert [sum(t*sum(idx[q]==i for q in s) for s,t in sol) for i in range(21)]==v[:21]
Path('fraction.json').write_text(json.dumps([(s,str(t)) for s,t in sol],indent=1)+'\n')
