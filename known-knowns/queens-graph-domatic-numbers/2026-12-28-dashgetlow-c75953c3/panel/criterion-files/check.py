"""Run in criterion-files after ./census > teams.txt. No checker imports."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json,subprocess
root=Path('../../claim')
V=range(169)
def sees(a,b):
    q=complex(a//13-b//13,a%13-b%13)
    return (q**4).imag==0 # multiples of pi/4, including zero by continuity
nb=[{b for b in V if sees(a,b)} for a in V]
def independent_dominating(team):
    return all((len(u & team)==1 if a in team else bool(u & team)) for a,u in enumerate(nb))
def check(board):
    assert len(board)==169 and set(board)==set(range(21))
    assert all(independent_dominating({a for a in V if board[a]==c}) for c in range(21))
    print("class sizes",dict(Counter(Counter(board).values())))
rows=(root/'candidates/quarter.txt').read_text().splitlines()
assert len(rows)==13 and all(len(r.split())==13 for r in rows)
board=[int(i) for r in rows for i in r.split()]
check(board)
b=board[:];b[0]=b[1]
assert any(not independent_dominating({a for a in V if b[a]==c}) for c in (board[0],board[1]))
teams=sorted(tuple(map(int,row.split())) for row in Path('teams.txt').read_text().splitlines())
assert len(teams)==len(set(teams))==24
for t in teams:
    assert len(set(t))==7 and independent_dominating(set(t))
    assert len(set(t)&{0,12,84,156,168})==1
    assert all(v%2==0 for v in t)
    for i in (0,1):
        empty=set(range(13))-{divmod(v,13)[i] for v in t}
        assert len(empty)==6 and len({x%2 for x in empty})==1
for source in ('n13-k7','pivot-13-7'):
    data=(root/'data'/(source+'.bin')).read_bytes()
    assert data==bytes(x for t in teams for x in t)
print("Teams and both parity lemmas verified. Minimum squares for >=22 classes",22*8-5)
def cnf(p):
    with p.open() as f:
        _,_,n,m=next(f).split()
        for j,row in enumerate(f,1):
            clause=list(map(int,row.split()))
            assert clause.pop()==0 and all(0<abs(a)<=int(n) for a in clause)
            yield clause
        assert j==int(m)
def canon(row):return tuple(sorted(row))
def rebuild(k):
    # Independent geometric line groups in B's numbering.
    col=lambda a,s:k*a+1+s
    line=lambda j,s:169*k+1+76*s+j
    lines=[[a for a in V if a//13+a%13==z] for z in range(25)]
    lines+=[list(range(c,169,13)) for c in range(13)]
    lines+=[[a for a in V if a//13-a%13==z] for z in range(-12,13)]
    lines+=[list(range(r,r+13)) for r in range(0,169,13)]
    for a in V:
        yield [col(a,s) for s in range(k)]
        yield from combinations([-col(a,s) for s in range(k)],2)
    for s in range(k):
        for j,sq in enumerate(lines):
            yield [-line(j,s)]+[col(a,s) for a in sq]
            for a in sq: yield [-col(a,s),line(j,s)]
        for a in V:
            yield [line(j,s) for j,sq in enumerate(lines) if a in sq]
            for b in nb[a]:
                if a<b:yield [-col(a,s),-col(b,s)]
    t=169//k
    for start in (25,63):
        hits=[line(j,k-1) for j in range(start,start+13)]
        yield from combinations([-u for u in hits],t+1)
        for sub in combinations(hits,t):
            for a in (0,12,84,156,168):yield [-u for u in sub]+[-col(a,k-1)]
        for sub in combinations(hits,6):
            if any((x-sub[0])%2 for x in sub):yield sub
for k in (21,22):
    clauses=Counter(map(canon,rebuild(k)))
    clauses.subtract(map(canon,cnf(root/f'proof/B/holes{k}.cnf')))
    assert all(v==0 for v in clauses.values())
    del clauses
    print("Independent B clause comparison passed",k)
for side,extra in (('A','shade'),('B','holes')):
    p=root/'proof'/side
    flip=set(json.loads((p/'flip.json').read_text()))
    source=p/(extra+'21.cnf')
    for path in (p/'21.cnf',source):
        assert all(any((x>0)==(abs(x) in flip) for x in c) for c in cnf(path))
    # Uniform sign changes on the strengthened positive control, zero clauses added.
    changed=Path(side+'-signed21.cnf')
    with changed.open('w') as f:
        with source.open() as stream:f.write(next(stream))
        for c in cnf(source):print(*[-x if abs(x) in flip else x for x in c],0,file=f)
    job=subprocess.run([root/'tools/cadical','-q','--plain','--forcephase','--no-phase',changed],capture_output=True,text=True,timeout=10)
    assert job.returncode==10 and 's SATISFIABLE' in job.stdout
    signed=[int(x) for row in job.stdout.splitlines() if row.startswith('v ') for x in row.split()[1:]]
    assert signed.pop()==0
    n=int(source.open().readline().split()[2])
    assert sorted(map(abs,signed))==list(range(1,n+1))
    truth={-x if abs(x) in flip else x for x in signed}
    assert all(any(x in truth for x in c) for c in cnf(source))
    labels=[]
    for a in V:
        s,=[s for s in range(21) if 1+(a+169*s if side=='A' else 21*a+s) in truth]
        labels.append(s)
    check(labels)
    assert len(set(zip(board,labels)))==21
    print(side,"strengthened SAT control verified up to permutation")
    changed.unlink()
