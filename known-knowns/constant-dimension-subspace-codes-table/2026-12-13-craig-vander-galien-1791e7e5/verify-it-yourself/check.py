"""Independent fixed-family verification. One cell per process. Run with -B.
CLAIM.md: "for every pair compute dim(U cap W) = 2k - rank([U;W]) <= k - d/2".
We rule out every repeated two-space by projection rank. Then count every
point incidence to give the exact number of pairs at each stacked rank.
"""
import hashlib, json, re, sys
from pathlib import Path
from collections import Counter

def digits(x, radix, length):
    assert type(x) is int and 0<=x<radix**length
    return tuple((x//radix**i)%radix for i in range(length))

def pack(v,b):
    return sum(c*b**i for i,c in enumerate(v))

def polyprod(i,j,n,b,red,plus,times):
    a, d, f = (digits(x,b,n) for x in (i,j,red))
    v=[0]*(2*n-1)
    for u,c in enumerate(a):
        for t,h in enumerate(d):
            v[u+t]=plus[v[u+t]][times[c][h]]
    for t in reversed(range(n,2*n-1)):
        for u,c in enumerate(f):
            v[t-n+u]=plus[v[t-n+u]][times[c][v[t]]]
    return pack(v[:n],b)

def table(size,fn):
    return [[fn(i,j) for j in range(size)] for i in range(size)]

class Geometry:
    def __init__(self,q,red):
        self.q=q
        N=q**4
        p,e,z={4:(2,2,3),5:(5,1,0),7:(7,1,0),8:(2,3,3),9:(3,2,2)}[q]
        plus=table(p,lambda i,j:(i+j)%p)
        times=table(p,lambda i,j:i*j%p)
        A=table(q,lambda i,j:pack([(a+b)%p for a,b in zip(digits(i,p,e),digits(j,p,e))],p))
        B=table(q,lambda i,j:polyprod(i,j,e,p,z,plus,times))
        assert all(set(row)==set(range(q)) for row in B[1:])
        L=q*q
        halves=table(L,lambda i,j:A[i%q][j%q]+q*A[i//q][j//q])
        self.add=lambda a,b:halves[a%L][b%L]+L*halves[a//L][b//L]
        self.neg=lambda a:self.mul(A[1].index(0),a)
        # A single cycle through every nonzero element proves the quotient is a field.
        for g in range(q,N):
            log=[-1]*N
            powers=[]
            t=1
            while t and log[t]<0:
                log[t]=len(powers)
                powers.append(t)
                t=polyprod(t,g,4,q,red,A,B)
            if t==1 and len(powers)==N-1: break
        else: raise ValueError("no primitive generator")
        self.g=g
        self.mul=lambda a,b:powers[(log[a]+log[b])%(N-1)] if a and b else 0
        self.inv=lambda a:powers[-log[a]] if a else 1//0
        self.frob=[0]+[powers[(q*log[i])%(N-1)] for i in range(1,N)]
        self.scale=[[self.mul(i,x) for x in range(N)] for i in range(q)]
        self.piv=[next((j for j,x in enumerate(digits(a,q,4)) if x),None) for a in range(N)]
        self.pivotvalue=[(a//q**self.piv[a])%q if a else 0 for a in range(N)]
        self.point=[self.scale[self.inv(self.pivotvalue[a])][a] if a else 0 for a in range(N)]
        assert self.point[1]==1
        assert all(self.mul(i,j)==B[i][j] for i in range(q) for j in range(q))

    def trace(self,x):
        f=self.frob
        return self.add(self.add(x,f[x]),self.add(f[f[x]],f[f[f[x]]]))

    def delta(self,x,y):
        return self.add(self.mul(x,self.frob[y]),self.neg(self.mul(self.frob[x],y)))

    def reduced(self,a,b):
        return (0<a and 0<b and self.point[a]==a and self.point[b]==b
                and self.piv[a]<self.piv[b] and (a//self.q**self.piv[b])%self.q==0)

    def project(self,a,b):
        # Reduced basis => all listed points already normalized.
        assert self.reduced(a,b)
        return [self.add(a,self.scale[t][b]) for t in range(self.q)]+[b]

def check(q,dat):
    N=q**4
    F=range(q)
    K=range(N)
    assert set(dat)=={'W','f','E','core','select','options'}
    G=Geometry(q,dat['f'])
    add, mul, inv, neg, delta=G.add,G.mul,G.inv,G.neg,G.delta
    sc,pt=G.scale,G.point
    basis=dat['W']
    assert len(basis)==3
    assert all(type(i)==int and i in K for i in basis)
    W=[add(add(sc[a][basis[0]],sc[b][basis[1]]),sc[c][basis[2]])
       for c in F for b in F for a in F]
    assert len(set(W))==q**3
    assert set(W)=={x for x in K if G.trace(x)==0}
    left=[p for p in range(q**3) if p and pt[p]==p]
    right=[r for r in K if r and pt[r]==r]
    assert len(left)==q*q+q+1 and len(right)*(q-1)==N-1
    # Deletion criterion on (A,B) with B != 0 is A/B in this set.
    ratios={mul(neg(G.frob[u]),inv(u)) for u in right if G.trace(u)}
    assert len(ratios)==q**3 and 0 not in ratios
    removed=len(ratios)*(N-1)
    graphs=N*N-removed
    core,opts,select,E=(dat[s] for s in ('core','options','select','E'))
    assert len(right)==len(select)
    assert all(type(i)==int and i in range(len(opts)) for i in select)

    # A plane whose projection has rank two has q^2 complements to its
    # right point. Normalize each complement under all right K* scalings.
    complements=set()
    vertical=set()
    optionlines=[]
    optionmaps=[]
    multiplicity=Counter()
    for index,(a,b,x,y,u) in enumerate(core+opts):
        assert all(type(i)==int and i in K for i in (a,b,x,y,u))
        assert a<len(W) and b<len(W) and G.reduced(a,b) and G.trace(u)
        d=delta(W[a],W[b])
        assert d
        for t in F:
            for s in F:
                w=add(add(u,sc[s][W[a]]),neg(sc[t][W[b]]))
                assert G.trace(w)
                X,Y=add(x,t),add(y,s)
                assert X and Y and mul(d,X)==delta(w,W[a]) and mul(d,Y)==delta(w,W[b])
                assert mul(neg(G.frob[w]),inv(w)) in ratios
                key=(a,b,mul(Y,inv(X)))
                assert key not in complements
                complements.add(key)
        # Vertical lines at r=1 are RREF keys (p, image with first digit erased).
        # All nonzero c are included, so no projective scalar is discarded.
        images=dict(zip(G.project(a,b),[add(x,sc[t][y]) for t in F]+[y]))
        assert len(images)==q+1 and all(pt[p]==p for p in images)
        lines={(p,sc[c][v]//q) for p,v in images.items() for c in range(1,q)}
        assert len(lines)==q*q-1 and all(h for _,h in lines)
        assert lines.isdisjoint(vertical)
        if index<len(core):
            vertical.update(lines)
            multiplicity.update(images.keys())
        else:
            optionlines.append(lines)
            optionmaps.append(images)
    planes=len(right)*(q-1)*(len(core)+1)
    # Count point incidences of every graph and complete core orbit in closed form.
    incidence={p:[N]+[N-q**3+q*multiplicity[p]]*(N-1) for p in left}
    at_right={r:(q-1)*(len(core)+1) for r in right}
    choice=dict(zip(right,select))
    for r in right:
        for p,v in optionmaps[choice[r]].items():
            for c in range(1,q):
                for h in F:
                    incidence[p][mul(r,add(sc[c][v],h))]+=1
    rightlines=set()
    flags=set()
    for p,a,b in E:
        assert all(type(i)==int and i in K for i in (p,a,b))
        assert p in incidence and G.reduced(a,b)
        assert (a,b) not in rightlines
        rightlines.add((a,b))
        incidence[p][0]+=1
        for r in G.project(a,b):
            assert r in choice and (p,r) not in flags
            flags.add((p,r))
            for c in range(1,q):
                incidence[p][sc[c][r]]+=1
            at_right[r]+=1
            # R/<r> has q cosets, represented by multiples of one independent vector.
            z=mul(inv(r),b if r!=b else a)
            assert z>=q
            for h in F:
                key=(p,sc[h][z]//q)
                assert key not in vertical and key not in optionlines[choice[r]]
    M=graphs+planes+len(E)
    counts=Counter(at_right.values())
    for values in incidence.values(): counts.update(values)
    assert sum(counts.values())==(q**7-1)//(q-1)
    assert sum(n*m for n,m in counts.items())==M*len(left)
    rank5=sum(n*(n-1)//2*m for n,m in counts.items())
    pairs=M*(M-1)//2
    assert 0<rank5<pairs
    return dict(q=q,f=dat['f'],basis=basis,primitive=G.g,deleted=removed,graphs=graphs,
                right=len(right),core=len(core),options=len(opts),chosen=len(set(select)),
                complements=len(complements),vertical=len(vertical),added=planes,E=len(E),
                flags=len(flags),e_checks=q*len(flags),M=M,points=sum(counts.values()),
                incidences=M*len(left),pairs=pairs,rank5=rank5,rank6=pairs-rank5)

def nodup(pairs):
    assert len(pairs)==len(dict(pairs))
    return dict(pairs)


if not __debug__:
    raise SystemExit('assertions required')
data = Path('object/hk9.json').read_bytes()
record = check(9, json.loads(data, object_pairs_hook=nodup))
assert record['M'] == 43115393
assert (record['rank5'],record['rank6']) == (12872111042703,916596424171825)
assert hashlib.sha256(data).hexdigest() == '1791e7e5773951989e56852985be1879ab5dec9efe16b544f3503ebde73f0da9'
print('planes',record['M'],'rank 5',record['rank5'],'rank 6',record['rank6'])
print('all pairs',record['pairs'],'minimum distance',4)
