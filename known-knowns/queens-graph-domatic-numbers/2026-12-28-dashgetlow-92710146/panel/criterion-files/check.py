from pathlib import Path
from itertools import combinations
from collections import Counter
import subprocess as sp
base=Path('../../claim')
def reaches(x):
    r,c=divmod(x,13)
    return {13*i+j for i in range(13) for j in range(13) if i==r or j==c or abs(i-r)==abs(j-c)}
N=[reaches(i) for i in range(169)]
def board(file,k):
    a=[list(map(int,l.split())) for l in (base/file).read_text().splitlines()]
    assert len(a)==13 and all(len(row)==13 for row in a)
    g=sum(a,[])
    assert set(g)==set(range(k))
    assert all({g[j] for j in n}==set(range(k)) for n in N)
    shared=[sum(g[j]==g[i] for j in n)-1 for i,n in enumerate(N)]
    print(file,k,'size histogram',dict(Counter(Counter(g).values())),'same-class edges',sum(shared)//2,'isolated',shared.count(0))
    return g
board('data/baseline.txt',21)
g=board('board.txt',22)
S=[tuple(map(int,x.split())) for x in Path('sets.txt').read_text().splitlines()]
assert S==sorted(set(S))
for t in S:
    assert len(set(t))==len(t)==7 and all(set(t)&n for n in N)
for f in ['suffix','pivot-13-7']:
    assert bytes(sum(map(list,S),[]))==(base/('data/'+f+'.bin')).read_bytes()
M=[0,1,12,16,22,25,40,84,118,143,156,167,168]
assert all(set(t)&set(M) for t in S)
assert all(tuple(i for i,x in enumerate(g) if x==j) in S for j,n in Counter(g).items() if n==7)
print('7-sets',len(S),'hits',sorted(Counter(len(set(t)&set(M)) for t in S).items()),'upper bound',(169+len(M))//8)
# Independent A generation. A selected labelled support uses its earliest mark.
def build(k):
    def color(p,c):
        return (k*p+c+1)*(-1 if k==22 and g[p]==c else 1)
    for p in range(169):
        row=[color(p,c) for c in range(k)]
        yield row
        for a,b in combinations(row,2):yield [-a,-b]
    for n in N:
        for c in range(k):yield [color(q,c) for q in sorted(n)]
    T=169*k
    for i,t in enumerate(S,1):
        v=(T+i)*(-1 if k==22 and len({g[p] for p in t})==1 else 1)
        for c in range(k):
            for p in t[1:]: yield [-v,-color(t[0],c),color(p,c)]
    for h in range(k*8-169):
        first=T+len(S)+1+h*13
        yield list(range(first,first+13))
        for j,m in enumerate(M):
            yield [-first-j]+[(T+i)*(-1 if k==22 and len({g[p] for p in t})==1 else 1)
                              for i,t in enumerate(S,1) if min(set(M)&set(t))==m]
            if h:yield [-first-j]+list(range(first-13,first-13+j))
def propagate(cnf):
    fixed=set()
    while True:
        rest=[]
        for c in cnf:
            if any(v in fixed for v in c):continue
            left=[v for v in c if -v not in fixed]
            if not left:return True
            if len(left)==1:fixed.update(left)
            else:rest.append(left)
        if len(rest)==len(cnf):return False
        cnf=rest
for k in [22,23]:
    for name in 'AB':
        key=name+str(k)
        path=base/'proof'/(key+'.cnf')
        header,*lines=path.read_text().splitlines()
        n,m=map(int,header.split()[2:])
        C=[list(map(int,line.split())) for line in lines]
        assert len(C)==m and all(x.pop()==0 and all(1<=abs(v)<=n for v in x) for x in C)
        if name=='A':
            regen=list(build(k))
            assert C==regen
            path=Path(key+'.cnf')
            with path.open('w') as f:
                print('p cnf',max(abs(v) for c in regen for v in c),len(regen),file=f)
                for c in regen: print(*c,0,file=f)
            assert path.read_bytes()==(base/'proof'/path).read_bytes()
        assert propagate(C)==(k==23)
        print(key,'vars',n,'clauses',len(C),'unit conflict',k==23)
        solver=base/'tools/cadical'
        if k==22:
            run=sp.run([solver,'-q','--plain','--forcephase','--no-phase',path],capture_output=True,text=True)
            assert run.returncode==10
            truth={int(x) for l in run.stdout.splitlines() if l.startswith('v ') for x in l.split()[1:] if int(x)}
            assert len(truth)==n and {abs(v) for v in truth}==set(range(1,n+1))
            assert all(any(v in truth for v in c) for c in C)
            assert all(-v in truth for v in range(1,(k if name=='A' else 5)*169+1))
            print(key,'model verified, matches board')
        else:
            proof=Path(key+'.drat')
            run=sp.run([solver,'-q',path,proof],capture_output=True,text=True)
            assert run.returncode==20 and 's UNSATISFIABLE' in run.stdout
            for p in [proof,base/'proof'/(name+'.drat')]:
                trim=sp.run([base/'tools/drat-trim',path,p],capture_output=True,text=True)
                assert trim.returncode==0 and 's VERIFIED' in trim.stdout
                print(key,'UNSAT, verified',p)
