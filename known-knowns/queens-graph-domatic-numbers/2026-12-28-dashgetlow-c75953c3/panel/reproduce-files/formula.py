"""Match multisets of clauses (including duplicates), ignoring order only."""
from board import *
from itertools import combinations
import sys
V=range(169)
marks=[0,12,84,156,168]
sees=[[w for w in V if closed(p,pos[w])] for p in pos]
edges=[(i,j) for i,j in combinations(V,2) if closed(pos[i],pos[j])]
lineSets=[[i for i in V if f(*pos[i])==b] for f,n in [(lambda r,c:r+c,25),(lambda r,c:c,13),(lambda r,c:12+r-c,25),(lambda r,c:r,13)] for b in range(n)]
inc=[[b for b,L in enumerate(lineSets) if i in L] for i in V]
assert all(len(ids)==4 for ids in inc)
def verify(side,k,interval):
    A=side=='A'
    groups=range(37 if interval else k)
    L=k-1
    cap=(174 if A else 169)//k
    ncore=169*k+(26+2*sum(min(i,cap+1) for i in range(1,19)) if A else 76*k)
    extra=ncore+1716
    def Q(c,i):
        if c<k: return 1+(169*c+i if A else k*i+c)
        return extra+1+(c-k)*(169 if A else 245)+i
    def F(c):
        if not A: return 1+extra+245*(37-k)+c
        return 1+extra+169*(37-k)+(c+1-k if c else 0)
    def Y(c,b):
        assert not A
        return (1+169*k+76*c+b if c<k else Q(c,0)+169+b)
    def norm(clause):return tuple(sorted(clause))
    clauses=Counter()
    def add(*z):clauses[norm(z)]+=1
    def gate(y,xs):
        add(-y,*xs)
        for x in xs:add(-x,y)
    optional=({0,*range(k,37)} if interval else set())
    if optional:add(*(F(c) for c in optional))
    for i in V:
        terms=[Q(c,i) for c in groups]
        add(*terms)
        for x,y in combinations(terms,2):add(-x,-y)
    for c in groups:
        if interval and not A and c not in optional:add(F(c))
        for i in V:
            if interval and (not A or c in optional):add(F(c),-Q(c,i))
            terms=[Q(c,j) for j in sees[i]] if A else [Y(c,b) for b in inc[i]]
            if c in optional:terms.append(-F(c))
            add(*terms)
        for i,j in edges:add(-Q(c,i),-Q(c,j))
        if not A:
            for b,line in enumerate(lineSets):gate(Y(c,b),[Q(c,i) for i in line])
    if A:
        high=169*k
        for base in [63,25]:
            entries=[Q(L,i) for i in marks]
            for b in range(base,base+13):
                high+=1
                gate(high,[Q(L,i) for i in lineSets[b]])
                entries.append(high)
            # W(t,j) is true for >= j hits in prefix of length t.
            W={}
            for t,x in enumerate(entries,1):
                for j in range(1,min(t,cap+1)+1):
                    high+=1
                    z=W[t,j]=high
                    same=[W[t-1,j]] if t>j else []
                    need=[x]+([W[t-1,j-1]] if j>1 else [])
                    for a in same:add(-a,z)
                    add(z,*[-a for a in need])
                    for b in need:add(-z,b,*same)
            add(-W[18,cap+1])
        assert ncore==high
    else:
        for b in [25,63]:
            terms=[Y(L,j) for j in range(b,b+13)]
            for subset in combinations(terms,cap+1):add(*[-x for x in subset])
            for subset in combinations(terms,cap):
                for p in marks:add(-Q(L,p),*[-x for x in subset])
    def compare(path):
        with path.open() as f:
            p,cn,n,m=next(f).split()
            assert p=='p' and cn=='cnf' and int(n)==(F(36) if interval else ncore)
            assert int(m)==sum(clauses.values())
            for line in f:
                row=list(map(int,line.split()))
                assert row.pop()==0
                key=norm(row)
                assert clauses[key]>0,(path,key)
                clauses[key]-=1
            assert not any(clauses.values())
        print(path,n,m,'all clauses agree')
    if interval:
        compare(claim/f'proof/range/{side}{k}.cnf')
        return
    base=clauses.copy()
    compare(claim/f'proof/{side}/{k}.cnf')
    clauses=base
    if A:
        for p in V:
            if (sum(pos[p])%2):add(-Q(L,p),W[18,8])
    else:
        for b in [25,63]:
            for subset in combinations(range(13),6):
                if len({i%2 for i in subset})>1:add(*(Y(L,i+b) for i in subset))
    compare(claim/f'proof/{side}/{"shade" if A else "holes"}{k}.cnf')
for s,k,it in product('AB',(21,22),(False,True)):verify(s,k,it)
