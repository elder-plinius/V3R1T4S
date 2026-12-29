"""Reconstruct the q=11 witness. Based on the prior q=9 projective construction."""
import hashlib, sys
from itertools import combinations, product
from pathlib import Path
F=range(11)
assert all((x**3-x-3)%11 for x in F)
def mul(u,v):
    a,b,c=u
    d,e,f=v
    h=b*f+c*e
    return ((a*d+3*h)%11,(a*e+b*d+h+3*c*f)%11,(a*f+b*e+c*d+c*f)%11)
def inv(u):
    s=(1,0,0)
    for bit in bin(11**3-2)[2:]:
        s=mul(s,s)
        if bit=='1':s=mul(s,u)
    assert mul(u,s)==(1,0,0)
    return s
def dot(u,v):return sum(a*b for a,b in zip(u,v))%11
def det(u,v,w):
    return dot(u,(v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]))
P=[(1,s,0) for s in F]+[(0,1,0)]+[(x,y,1) for x,y in product(F,repeat=2)]
Q=list(map(inv,P))
D=range(13)
E=[(i,j) for i,j in combinations(range(12),2) if not det(Q[i],Q[j],Q[12])]
free=[i for i in range(12) if all(i not in e for e in E)]
pairs=E+list(zip(free[::2],free[1::2]))
assert sorted(sum(pairs,()))==list(range(12))
print('cubic T^3-T-3, chords',E,'completed',pairs)
collision=pairs+pairs[:3]
supports={v:{(i+1)%6,(i+2+j)%6} for i,p in enumerate(pairs) for j,v in enumerate(p)}
supports[12]=set()
print('supports',supports)
def rows():
    for d,forms in enumerate((P,Q)):
        for r in product(F,repeat=3):
            if d==0 and not any(r):continue
            a=[dot(r,v) for v in forms]
            yield a+[(v+d)%11 for v in a[:13]]
    for h,pair in enumerate(collision):
        d=h+2
        active=[i for i in D if i not in pair]
        pi={}
        for i in active:
            first=[0,11-d]
            if h in supports[i]:first.reverse()
            pi[i]=first+[j for j in F if j not in first]
        for x,y in product(F,repeat=2):
            a=[x]*133
            for s,i in enumerate(active):a[i]=pi[i][(y+s*x)%11]
            yield a+[(v+d)%11 for v in a[:13]]
    for planes in (range(6),range(6,9)):
        for x,t in product(F,range(1,11)):
            a=[0]*13+[x]*120+[0]*13
            for h in planes:
                for c,i in enumerate(collision[h],1):
                    a[i]=(x+c*t)%11
                    a[133+i]=(a[i]+h+2)%11
            yield a
if __name__=='__main__':
    dest=Path(sys.argv[1])
    out=list(rows())
    assert len(out)==3970 and all(len(row)==146 and set(row)<=set(F) for row in out)
    data=''.join(' '.join(map(str,r))+'\n' for r in out).encode('ascii')
    with dest.open('xb') as f:f.write(data)
    print(dest,len(out),len(out[0]),len(data),hashlib.sha256(data).hexdigest())
