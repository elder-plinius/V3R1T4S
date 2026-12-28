"""Independent cross-check of geometry, schedule and row sequence. Run from adjudication directory."""
from pathlib import Path
from itertools import product, combinations, chain
from collections import defaultdict

F=range(9)
def add(x,y):
    return (x+y)%3 + 3*((x//3+y//3)%3)
# Multiply by the generator (1+i) and enumerate discrete exponents for this 9-element field.
g=[1]
for u in range(8):
    b,a=divmod(g[-1],3)
    g.append((a-b)%3 + 3*((a+b)%3))
assert g[-1]==1 and set(g[:8])==set(range(1,9))
def mul(x,y):
    return 0 if not x or not y else g[(g.index(x)+g.index(y))%8]
def sub(x,y):
    return add(x,mul(y,2))
assert all(sub(sub(mul(x,mul(x,x)),x),1) for x in F)
def reduce_row(r):
    lead=next(c for c in r if c)
    return tuple(mul(z,g[8-g.index(lead)]) for z in r)
def inv(poly):
    # Matrix of multiplying by poly in the basis (1,T,T²), with T³ = T+1.
    a,b,c=poly
    m=[[a,c,b,1],[b,add(a,c),add(b,c),0],[c,b,add(a,c),0]]
    for i in range(3):
        j=next(t for t in range(i,3) if m[t][i])
        m[i],m[j]=m[j],m[i]
        m[i]=reduce_row(m[i])
        for k in range(3):
            if k!=i:
                m[k]=[sub(x,mul(m[k][i],y)) for x,y in zip(m[k],m[i])]
    return tuple(row[3] for row in m)
points=set(product(F,repeat=3))-{(0,0,0)}
assert all(inv(inv(p))==p for p in points)
P=[(1,i,0) for i in F]+[(0,1,0)]+[(i,j,1) for i in F for j in F]
Q=[inv(p) for p in P]
def dependent(points):
    pos={reduce_row(v):i for i,v in enumerate(points)}
    assert len(pos)==91
    lines=set()
    for i,j in combinations(range(91),2):
        line={j}
        for t in F:
            v=tuple(add(a,mul(t,b)) for a,b in zip(points[i],points[j]))
            line.add(pos[reduce_row(v)])
        assert len(line)==10
        lines.add(tuple(sorted(line)))
    assert len(lines)==91
    return set(chain.from_iterable(combinations(z,3) for z in lines))
A,B=dependent(P),dependent(Q)
assert not (A&B) and len(A)==len(B)==10920
print('dependent counts',len(A),len(B),'both',len(A&B),'inverse checked',len(points))
C=range(11)
special=sorted(t for t in B if max(t)<11)
assert all(t[2]==10 for t in special)
edges=[(a,b) for a,b,_ in special]
pairs=edges+[tuple(sorted(set(range(10))-set(chain.from_iterable(edges))))]
collisions=pairs+pairs[:2]
assert len(edges)==4 and sorted(chain.from_iterable(pairs))==list(range(10))
print('special',special,'collision order',collisions)
H=range(7)
def targets(cols):
    return set(product((0,1),repeat=len(cols)))
def covers(cols,assigned):
    bits=set()
    for h in H:
        if set(cols).isdisjoint(collisions[h]):
            for flip in (0,1):
                bits.add(tuple(flip ^ ((assigned[x]>>h)&1) for x in cols))
    return bits==targets(cols)
# Search via direct orientation coverage, independently of the author's bitmask predicates.
position=list(chain.from_iterable(pairs))
trials=0
def schedule(assigned):
    global trials
    if len(assigned)==11:
        return assigned
    i=position[len(assigned)-1]
    allowed=[h for h in H if i not in collisions[h]]
    for bits in product((0,1),repeat=len(allowed)-1):
        trials+=1
        word=sum(b*(2**h) for b,h in zip(bits,reversed(allowed[1:])))
        nxt={**assigned,i:word}
        if all(covers((j,i),nxt) for j in assigned) and all(covers(t,nxt) for t in special if i in t and set(t)<=set(nxt)):
            sol=schedule(nxt)
            if sol is not None:return sol
W=schedule({10:0})
tested=list(combinations(C,2))+special
assert all(covers(cols,W) for cols in tested)
words=[W[i] for i in C]
assert (' '.join(map(str,words))+'\n').encode()==Path('claim/words.txt').read_bytes()
print('trials',trials,'orientations',sum(len(targets(t)) for t in tested),'words',words)
def lines():
    for shift,pts in enumerate([P,Q]):
        for a,b,c in product(F,repeat=3):
            if not (a or b or c or shift): continue
            main=[add(add(mul(a,u),mul(b,v)),mul(c,w)) for u,v,w in pts]
            yield main+[add(e,shift) for e in main[:11]]
    for d in range(2,9):
        hit=collisions[d-2]
        slopes=sorted(set(C).difference(hit))
        for x,y in product(F,repeat=2):
            main=[x]*91
            for slope,i in enumerate(slopes):
                s=add(mul(slope,x),y)
                port=mul(2,d)
                if s<2:
                    main[i]=port if (s^((W[i]>>(d-2))&1)) else 0
                else:
                    main[i]=s-1+int(s>port)
            yield main+[add(z,d) for z in main[:11]]
    for ds in [(2,3,4,5),(6,7,8)]:
        assert len(set(chain.from_iterable(collisions[d-2] for d in ds)))==2*len(ds)
        for x,t in product(F,range(1,9)):
            main=[0]*11+[x]*80+[0]*11
            for d in ds:
                i,j=collisions[d-2]
                main[i],main[j]=add(x,t),sub(x,t)
                main[91+i],main[91+j]=add(main[i],d),add(main[j],d)
            yield main
assert {(add(x,t),sub(x,t)) for x,t in product(F,range(1,9))}=={(x,y) for x,y in product(F,repeat=2) if x!=y}
rows=list(lines())
assert len(rows)==2168
assert ''.join(' '.join(map(str,r))+'\n' for r in rows).encode()==Path('claim/array.txt').read_bytes()
print('Independent expansion matches, rows',len(rows),'distinct rows',len(set(map(tuple,rows))))
