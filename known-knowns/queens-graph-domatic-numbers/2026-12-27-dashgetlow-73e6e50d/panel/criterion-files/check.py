"""Run with assertions enabled. Only evidence in claim/ is used."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from hashlib import sha256
from struct import iter_unpack
import json

if not __debug__:
    raise SystemExit("Enable assertions")
C = Path(__file__).resolve().parents[2] / "claim"
V = set(range(144))
def labels(i):
    r,c = divmod(i,12)
    return (r,c+12,r+c+24,r-c+58)
N = [{x for x in V if set(labels(x)).intersection(labels(y))} for y in range(144)]
def team(t):
    t=set(t)
    return all(len(t & N[x]) == 1 if x in t else bool(t & N[x]) for x in V)
def board(path):
    rows=[list(map(int,l.split())) for l in (C/path).read_text().splitlines()]
    assert len(rows)==12 and all(len(r)==12 for r in rows)
    return sum(rows,[])
def classes(b,k):
    assert len(b)==144 and set(b)==set(range(k))
    return [{x for x in V if b[x]==c} for c in range(k)]
def catalog(k):
    data=(C/f"data/pivot-12-{k}.bin").read_bytes()
    assert data==(C/f"data/n12-k{k}.bin").read_bytes()
    return list(iter_unpack(f"{k}B",data))
for line in (C/'sources/public-reads.jsonl').read_text().splitlines():
    receipt=json.loads(line)
    assert receipt['code']==200
    assert sha256((C/'sources'/receipt['file']).read_bytes()).hexdigest()==receipt['sha256']
for line in (C/'audit/certified-inputs.sha256').read_text().splitlines():
    h,path=line.split()
    assert sha256((C/path).read_bytes()).hexdigest()==h
for stem in ['A-tree-20-cert','B-20-cert']:
    assert 's UNSATISFIABLE' in (C/f'jobs/{stem}.out').read_text().splitlines()
    assert 's VERIFIED' in (C/f'jobs/trim-{stem}.out').read_text().splitlines()
print("Receipts and proof input hashes matched. Both logs report UNSAT and VERIFIED.")
profiles=[p for p in combinations_with_replacement(range(7,13),4) if sum(p)==32]
assert len(profiles)==5 and all(p[1]<=8 and p[-1]<=11 for p in profiles)
print("Profiles after sixteen 7s",profiles)
T=catalog(7)+catalog(8)
assert len(T)==len(set(T))==287928 and len(T[839])==7 and len(T[840])==8
assert all(team(t) for t in T[:840])
B=[tuple(map(int,row.split())) for row in (C/'proof/B/groups.txt').read_text().splitlines()]
def image(x,h):
    a,b=divmod(x,12)
    if h&4: a,b=b,a
    if h&1: a=11-a
    if h&2: b=11-b
    return a*12+b
byT={g:i for i,g in enumerate(T)}
orbits={min(tuple(sorted(image(x,h) for x in g)) for h in range(8)) for g in T[:840]}
assert len(orbits)==105
print("D4 orbits of seven-classes",len(orbits))
def projected():
    rows=(C/'attempts/packing/A16.bin').read_bytes()
    support=(C/'proof/A/supports.txt').read_text().splitlines()
    assert len(rows)==64*len(support) and len(support)==34414
    for j,p in enumerate(iter_unpack('<16i',rows)):
        assert all(0<=i<840 for i in p)
        H=sorted(V.difference(*(T[i] for i in p)))
        assert len(H)==32
        k,n,*m=map(int,support[j].split())
        assert k==j and n==len(m)
        small=[w for w in m if bin(w).count('1')<=8]
        for a,b in combinations(small,2):
            if a&b: continue
            U=[T[i] for i in p]+[tuple(x for z,x in enumerate(H) if w>>z & 1) for w in [a,b]]
            for h in range(8):
                yield tuple(sorted(byT[tuple(sorted(image(x,h) for x in g))] for g in U))
assert len(set(B))==len(B)==7040 and set(projected())==set(B)
print("All disjoint small pairs from A supports, with D4 closure, exactly equal B rows",len(B))
def odd(edges,H):
    graph={i:set() for i in H}
    for a,b in edges:
        graph[a].add(b)
        graph[b].add(a)
    colour={}
    for v in H:
        if v in colour: continue
        todo=[v]
        colour[v]=0
        while todo:
            u=todo.pop()
            for w in graph[u]:
                if w not in colour:
                    colour[w]=1-colour[u]
                    todo.append(w)
                elif colour[w]==colour[u]:
                    return True
    return False
def obstruction(g):
    assert len(g)==18 and sum(i<840 for i in g)==16
    H=V.difference(*(T[i] for i in g))
    assert len(H)==16
    cuts=[n & H for n in N]
    if min(map(len,cuts))<2:
        return "closed neighborhood below two"
    conflicts=[(i,j) for i,j in combinations(H,2) if i in N[j]]
    if odd(conflicts,H): return "attack odd cycle"
    forced=[tuple(c) for c in cuts if len(c)==2]
    assert odd(conflicts+forced,H)
    return "odd cycle including domination obligations"
print("B two-colour obstructions",dict(Counter(map(obstruction,B))))
seed=board('candidates/half19.txt')
assert all(team(t) for t in classes(seed,19))
old=json.loads((C/'sources/comparison.json').read_text())
for name,k,expected in [('Lauri 2025 Figure 3.4c',18,True),('Lauri 2025 Figure 3.2c',20,False),('V3R1T4S PR 1062',21,False)]:
    groups=classes(sum(old[name],[]),k)
    assert all(all(t&n for n in N) for t in groups)
    attacks=sum(j in N[i] for t in groups for i,j in combinations(t,2))
    assert (attacks==0)==expected
    print(name,"attacking pairs",attacks)
def satisfies(cnf,values):
    with cnf.open() as f:
        p,c,n,m=f.readline().split()
        assert (p,c)==('p','cnf') and len(values)==int(n) and set(map(abs,values))==set(range(1,int(n)+1))
        for i,line in enumerate(f,1):
            a=list(map(int,line.split()))
            assert a.pop()==0 and any(v in values for v in a)
        assert i==int(m)
        return i
for family in ('A','B'):
    for mode in ('whole','slice'):
        tag=('tree-' if family=='A' else '')+mode+'19'
        path=C/'proof'/family
        log=(C/'jobs'/f"{family}-{tag}-{'check' if family=='A' else 'test'}.out").read_text().splitlines()
        assert 's SATISFIABLE' in log
        values=[int(v) for l in log if l.startswith('v ') for v in l[2:].split()]
        assert values.pop()==0 and len(values)==len(set(values))
        vals=set(values)
        cnf=path/(tag+'.cnf')
        count=satisfies(cnf,vals)
        dec=board(path/(tag+'-0.txt'))
        groups=classes(dec,19)
        assert all(team(t) for t in groups)
        if mode=='whole':
            def slot(i,c): return 1+c*144+i if family=='A' else 2+i*19+c
            for i in V:
                for c in range(19):
                    assert (slot(i,c) in vals)==((dec[i]==c) != (seed[i]==c))
            # New assignment under a cyclic relabeling. Permute A line flags as well.
            revised=set(vals)
            for i in V:
                for c in range(19):
                    v=slot(i,c)
                    if (dec[i]==c) != ((dec[i]+1)%19==c):
                        revised.symmetric_difference_update([v,-v])
            if family=='A':
                for c in range(19):
                    for j in range(70):
                        v=2881+70*c+j
                        old=2881+70*((c-1)%19)+j
                        if (v in vals)!=(old in vals): revised.symmetric_difference_update([v,-v])
            assert revised!=vals and satisfies(cnf,revised)==count
        elif family=='A':
            first=[sorted(t) for t in groups[:15]]
            assert any(json.loads(line)[0]==first for line in (path/'slice.txt').read_text().splitlines())
            for i in V:
                for c in range(4):
                    assert (1+144*c+i in vals)==(dec[i]==15+c)
        else:
            pre=[[set(T[i]) for i in g[:17]] for g in B]+[classes(seed,19)[:17]]
            start=1
            active=0
            for fix in pre:
                H=sorted(V.difference(*fix))
                if start in vals:
                    active+=1
                    assert fix==groups[:17]
                    for j,i in enumerate(H):
                        for c in range(2): assert (start+1+2*j+c in vals)==(dec[i]==17+c)
                start+=1+2*len(H)
            assert active==1 and start==len(vals)+1
        print(family,tag,count,"clauses satisfied, decoded profile",dict(Counter(map(len,groups))),"cyclic relabel also SAT" if mode=='whole' else "prefix and residual match")
