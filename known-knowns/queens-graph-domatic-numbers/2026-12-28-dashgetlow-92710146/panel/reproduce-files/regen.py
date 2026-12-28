# Independent formula reconstruction from own census. Match numbering, signs,
# and order for byte comparison with the four saved DIMACS files.
from own import *
from itertools import combinations
from subprocess import run
G=list(map(int,(claim/'board.txt').read_text().split()))
T=census()
P=range(169)
D=[{p} for p in P]
for p in P:
    i,j=divmod(p,13)
    for r in range(13):
        for c in (j,j+r-i,j-r+i):
            if 0<=c<=12:D[p].add(13*r+c)
        D[p].add(13*i+r)
    assert D[p]=={q for q in P if covers(p,q)}
marks=[0,1,12,16,22,25,40,84,118,143,156,167,168]
print('Multiplicity of hits',Counter(len(set(marks)&set(t)) for t in T))
assert all(set(marks)&set(t) for t in T)
assert len(marks)<8*23-169
for p in T:
    assert not any(all(any(covers(q,x) for q in p if q!=y) for x in P) for y in p)
for c in range(22):
    p=tuple(i for i in P if G[i]==c)
    assert len(p)>7 or p in T
def A(k):
    # x(i,c) label indicator. Only 22 uses inverted polarities.
    x=lambda i,c:(k*i+1+c)*(-1 if k==22 and c==G[i] else 1)
    for i in P:
        row=[x(i,c) for c in range(k)]
        yield row
        for v,w in combinations(row,2):yield [-v,-w]
    for i in P:
        for c in range(k):
            yield [x(j,c) for j in sorted(D[i])]
    bymark={m:[] for m in marks}
    for h,t in enumerate(T,1):
        flag=169*k+h
        if k==22 and all(G[q]==G[t[0]] for q in t):flag=-flag
        bymark[min(set(t)&set(marks))].append(flag)
        for c in range(k):
            for q in t[1:]:yield [-flag,-x(t[0],c),x(q,c)]
    offset=k*169+len(T)+1
    for level in range(8*k-169):
        row=list(range(offset,offset+13))
        yield row
        for j,m in enumerate(marks):
            yield [-row[j]]+bymark[m]
            if level:yield [-row[j]]+list(range(offset-13,offset-13+j))
        offset+=13

def B(k):
    def bit(i,j):
        return (5*i+j+1)*(-1 if k==22 and G[i]>>j&1 else 1)
    eq=lambda i,c:846+i*k+c
    all_lines=set()
    through=[]
    members={}
    for i in P:
        r,c=divmod(i,13)
        # Ordered insertion for matching interpreter-dependent line indices.
        through.append([(0,r),(1,c),(2,r+c),(3,r-c)])
        for line in through[i]:
            all_lines.add(line)
            members.setdefault(line,[]).append(i)
        for c in range(32):
            mismatch=[bit(i,j)*(-1 if c>>j&1 else 1) for j in range(5)]
            if c<k:
                for lit in mismatch:yield [-eq(i,c),-lit]
                yield [eq(i,c)]+mismatch
            else:yield mismatch
    assert len(all_lines)==76
    for p in P:
        assert {q for l in through[p] for q in members[l]}==D[p]
    first=846+169*k
    for c in range(k):
        labels={l:first+idx for idx,l in enumerate(all_lines)}
        first+=76
        for l in all_lines:yield [-labels[l]]+[eq(q,c) for q in members[l]]
        for lines in through:yield [labels[l] for l in lines]
    for h,t in enumerate(T):
        for q,r in zip(t[:-1],t[1:]):
            for j in range(5):
                yield [-(first+h),bit(q,j),-bit(r,j)]
                yield [-(first+h),-bit(q,j),bit(r,j)]
    overlap=set()
    for p in P:
        overlap.update(combinations([first+i for i,t in enumerate(T) if p in t],2))
    for a,b in sorted(overlap):yield [-a,-b]
    quota=8*k-169
    pending=[]
    var=first+len(T)
    def total(rows):
        nonlocal var
        if len(rows)==1:return rows[0]
        split=len(rows)//2
        L=total(rows[:split])
        R=total(rows[split:])
        cap=min(quota,len(L)+len(R))
        out=list(range(var,var+cap))
        var+=cap
        # At most i and at most j implies at most i+j.
        # At least i and at least j implies at least i+j.
        for i in range(len(L)+1):
            for j in range(len(R)+1):
                s=i+j
                if s<cap:
                    clause=[-out[s]]
                    if i<len(L):clause.append(L[i])
                    if j<len(R):clause.append(R[j])
                    pending.append(clause)
                if 1<=s<=cap:
                    clause=[out[s-1]]
                    if i:clause.append(-L[i-1])
                    if j:clause.append(-R[j-1])
                    pending.append(clause)
        return out
    remaining=dict(enumerate(T,first))
    groups=[]
    while remaining:
        incidence={}
        for v,t in remaining.items():
            for q in t:incidence.setdefault(q,[]).append(v)
        group=max(incidence.values(),key=len)
        assert set(combinations(group,2))<=overlap
        for v in group:remaining.pop(v)
        node=total([[v] for v in group])
        if len(node)>=2:pending.append([-node[1]])
        groups.append(node)
    target=total(groups)[-1]
    print('B',k,'overlaps',len(overlap),'groups',len(groups))
    yield from pending
    yield [target]
def propagation(C):
    # Independently require refutation by unit propagation on the inputs.
    units=set()
    while True:
        unresolved=[]
        n=len(units)
        for row in C:
            if units.isdisjoint(row):
                rest=[v for v in row if -v not in units]
                if not rest:
                    print('Contradiction from',len(units),'propagated literals')
                    return
                if len(rest)==1:units.add(rest[0])
                else:unresolved.append(rest)
        assert len(units)>n
        C=unresolved
def model(f,C,n,a):
    lines=f.read_text().splitlines()
    assert [s for s in lines if s.startswith('s ')]==['s SATISFIABLE']
    values=[int(v) for s in lines if s.startswith('v ') for v in s.split()[1:]]
    assert values[-1]==0 and len(values)==n+1
    true=set(values[:-1])
    assert set(map(abs,true))==set(range(1,n+1))
    assert all(not true.isdisjoint(clause) for clause in C)
    board=[]
    for i in P:
        if a=='A':
            selected=[j for j in range(22) if ((22*i+j+1 in true)^(G[i]==j))]
            assert len(selected)==1
            board.append(selected[0])
        else:
            board.append(G[i]^sum(1<<j for j in range(5) if 5*i+j+1 in true))
    assert board==G
    validate_board(board,22)
def solve(name,args,rc):
    f=Path(name+'.out')
    with f.open('wb') as log:r=run(args,stdout=log,stderr=-2)
    assert r.returncode==rc,(name,r.returncode)
    return f
assert __debug__
for encoder in A,B:
    a=encoder.__name__
    for k in 22,23:
        C=list(encoder(k))
        n=max(abs(v) for row in C for v in row)
        label=a+str(k)
        dst=Path(label+'.cnf')
        with dst.open('w') as out:
            print('p cnf',n,len(C),file=out)
            for row in C:print(*row,0,file=out)
        assert dst.read_bytes()==(claim/'proof'/dst).read_bytes()
        print(dst,n,len(C),'bytes match')
        args=[claim/'tools/cadical','-q']
        old=claim/'jobs'/('audit-solve'+label+'.out')
        if k==22:
            new=solve(label,args+['--plain','--forcephase','--no-phase',dst],10)
            for f in old,new:model(f,C,n,a)
        else:
            propagation(C)
            proof=Path(a+'.drat')
            new=solve(label,args+[dst,proof],20)
            assert new.read_text().strip()=='s UNSATISFIABLE'
            for tag,src in [('saved',claim/'proof'/proof),('fresh',proof)]:
                log=solve(tag+a,[claim/'tools/drat-trim',dst,src],0)
                assert 's VERIFIED' in log.read_text().splitlines()
                print(tag,a,'DRAT verified')
            assert proof.read_bytes()==(claim/'proof'/proof).read_bytes()
        assert new.read_bytes()==old.read_bytes()
        print(label,'solver output matches')
