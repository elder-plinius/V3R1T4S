"""A deterministic 102-column expansion. Only Python's standard library is needed."""
from itertools import product, combinations
from pathlib import Path
import sys, hashlib

F=range(9)
# z = a + b*i is encoded by a+3b, i^2=-1.
def enc(a,b):return a%3+3*(b%3)
plus=[[enc(a%3+b%3,a//3+b//3) for b in F] for a in F]
times=[[enc((a%3)*(b%3)-(a//3)*(b//3),(a%3)*(b//3)+(a//3)*(b%3)) for b in F] for a in F]
minus=[times[2][a] for a in F]
def add(*xs):
    a=0
    for x in xs:a=plus[a][x]
    return a
def mul(a,b):return times[a][b]
def dot(a,b):return add(*(mul(x,y) for x,y in zip(a,b)))
def cmul(a,b):
    # In F[T]/(T^3-T-1) use T^3=1+T, T^4=T+T^2.
    p=[0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):p[i+j]=add(p[i+j],mul(x,y))
    return add(p[0],p[3]),add(p[1],p[3],p[4]),add(p[2],p[4])
def inverse(a):
    b=(1,0,0)
    for bit in bin(727)[2:]:
        b=cmul(b,b)
        if bit=='1':b=cmul(b,a)
    assert cmul(a,b)==(1,0,0)
    return b
def cross(p,q):
    return tuple(add(mul(p[i],q[j]),minus[mul(p[j],q[i])]) for i,j in ((1,2),(2,0),(0,1)))
P=[(1,x,0) for x in F]+[(0,1,0)]+[(x,y,1) for x,y in product(F,repeat=2)]
Q=list(map(inverse,P))
copies=range(11)
edges=[(i,j) for i,j in combinations(range(10),2) if not dot(cross(Q[i],Q[j]),Q[10])]
rest=[i for i in range(10) if all(i not in e for e in edges)]
pairs=edges+list(zip(rest[::2],rest[1::2]))
assert sorted(sum(pairs,()))==list(range(10))
collide=pairs[:4]+[pairs[4]]+pairs[:2]
sets=[range(4),range(4,7)]
def inspect():
    assert all(sorted(times[x])==list(F) for x in range(1,9))
    assert all(add(mul(mul(x,x),x),minus[x],minus[1])!=0 for x in F)
    assert all(mul(x,add(y,z))==add(mul(x,y),mul(x,z)) for x,y,z in product(F,repeat=3))
    for p in product(F,repeat=3):
        if any(p):inverse(p)
    print("GF(9) multiplication, distributivity, cubic root exclusion and 728 extension inverses OK")
    n=dp=dq=0
    for i,j in combinations(range(91),2):
        u,v=cross(P[i],P[j]),cross(Q[i],Q[j])
        assert any(u) and any(v)
        for k in range(j+1,91):
            a,b=dot(u,P[k]),dot(v,Q[k])
            assert a or b
            n+=1;dp+=not a;dq+=not b
            if k<11 and not b:assert k==10 and (i,j) in edges
    print("triples",n,"dependent",dp,dq,"simultaneous",0)
    print("inverse chords",edges,"extra index 10","collision pairs",collide)
    for g in sets:
        assert len({i for h in g for i in collide[h]})==2*len(g)
    print("grid argument pairs",len({(add(x,t),add(x,mul(2,t))) for x in F for t in range(1,9)}))
def expand(words,omit):
    assert len(words)==11 and all(0<=w<128 for w in words)
    for shift,forms in enumerate([P,Q]):
        for r in product(F,repeat=3):
            if omit and not shift and not any(r):continue
            row=[dot(r,p) for p in forms]
            yield row+[add(row[i],shift) for i in copies]
    # Each noncolliding position uses a distinct slope, then a permutation.
    for h,group in enumerate(collide):
        d=h+2
        slopes={i:s for s,i in enumerate(i for i in copies if i not in group)}
        maps={}
        for i in slopes:
            ports=[0,minus[d]]
            if words[i]>>h&1:ports.reverse()
            maps[i]=ports+[a for a in F if a not in ports]
            assert sorted(maps[i])==list(F) and ports[0]!=ports[1]
        for x,y in product(F,repeat=2):
            a=[x if i in group else maps[i][add(y,mul(slopes[i],x))] for i in copies]
            yield a+[x]*80+[add(v,d) for v in a]
    for g in sets:
        for x,t in product(F,range(1,9)):
            a=[0]*11;b=[0]*11
            for h in g:
                for c,i in enumerate(collide[h],1):
                    a[i]=add(x,mul(c,t))
                    b[i]=add(a[i],h+2)
            yield a+[x]*80+b
def write(path,words,omit):
    rows=list(expand(words,omit))
    assert len(rows)==2169-int(omit) and all(len(r)==102 and all(z in F for z in r) for r in rows)
    out=''.join(' '.join(map(str,r))+'\n' for r in rows).encode('ascii')
    with open(path,'xb') as f:f.write(out)
    print(path,len(rows),len(rows[0]),len(out),hashlib.sha256(out).hexdigest())
if __name__=='__main__':
    mode,path=sys.argv[1:3]
    if mode=='control':
        inspect()
        write(path,[0]*11,False)
    elif mode=='flat':write(path,[0]*11,True)
    elif mode=='rebuild':write(path,list(map(int,Path(sys.argv[3]).read_text().split())),True)
    else:raise ValueError(mode)
