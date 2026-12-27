"""Independent direct DIMACS checker and SAT assignment decoding."""
import json,itertools
from pathlib import Path
p=Path('../../claim')
def check(cls):
    board=[None]*144
    for j,group in enumerate(cls):
        for x in group:
            assert board[x] is None
            board[x]=j
        represented=lambda q: (q//12,q%12,q//12+q%12,q//12-q%12)
        flags=list(map(set,zip(*map(represented,group))))
        assert len(flags)==4 and all(len(f)==len(group) for f in flags)
        for q in range(144):
            assert any(x in f for x,f in zip(represented(q),flags))
    assert None not in board and len(cls)==19
    return board
def verify(cnf,sol):
    with sol.open() as f:
        assert next(f).strip()=='s SATISFIABLE'
        lits=[]
        for line in f:
            assert line.startswith('v ')
            lits.extend(map(int,line.split()[1:]))
    assert lits.pop()==0
    with cnf.open() as f:
        h=next(f).split()
        assert h[:2]==['p','cnf']
        n,m=map(int,h[2:])
        assert sorted(map(abs,lits))==list(range(1,n+1))
        pos=set(lits)
        for i,line in enumerate(f,1):
            clause=list(map(int,line.split()))
            assert clause.pop()==0 and all(0<abs(y)<=n for y in clause)
            assert pos.intersection(clause)
        assert i==m
    return pos
seed=list(map(int,(p/'candidates/half19.txt').read_text().split()))
classes=[[q for q in range(144) if seed[q]==c] for c in range(19)]
teams=[]
for k in (7,8):
    data=(p/f'data/pivot-12-{k}.bin').read_bytes()
    teams.extend(data[j:j+k] for j in range(0,len(data),k))
def Bs():
    for line in (p/'proof/B/groups.txt').open():
        yield [teams[int(x)] for x in line.split()[:17]]
    yield classes[:17]
for code,stem,suffix in (('A','tree-','check'),('B','','test')):
    for tag in ('whole19','slice19'):
        prefix=p/'proof'/code/(stem+tag)
        pos=verify(prefix.with_suffix('.cnf'),p/'jobs'/f'{code}-{stem}{tag}-{suffix}.out')
        whole=tag=='whole19'
        def selected(var,s,c):
            return (var in pos)^(whole and seed[s]==c)
        answers=[]
        if code=='B':
            first=1
            for j,g in enumerate([[]] if whole else Bs()):
                holes=sorted(set(range(144)).difference(*g))
                r=19-len(g)
                if first in pos:
                    answers.append(check(g+[[s for a,s in enumerate(holes) if selected(first+1+a*r+c,s,c)] for c in range(r)]))
                    print('B',tag,'active',j)
                first+=1+r*len(holes)
            assert first==len(pos)+1
        else:
            r=19 if whole else 4
            groups=[[s for s in range(144) if selected(1+c*144+s,s,c)] for c in range(r)]
            seen=set(itertools.chain(*groups))
            h=144*r+1
            assert {q for q in range(144) if h+q in pos}==seen
            start=h+144+70*r
            assert whole and start in pos or not whole
            if whole:answers.append(check(groups))
            else:
                n=start
                patterns=set(); flags=set()
                for j,(g,masks) in enumerate(map(json.loads,(p/'proof/A/slice.txt').open())):
                    used=set(itertools.chain(*g))
                    left=sorted(set(range(144))-used)
                    if n in pos:
                        assert set(left)==seen
                        answers.append(check(g+groups))
                        print('A',tag,'active',j)
                    n+=1
                    for row in range(12):
                        pattern=(row,tuple(q in used for q in range(row*12,row*12+12)))
                        if pattern not in patterns:patterns.add(pattern); n+=1
                    lower=min((mask.bit_count() for mask in masks),default=7)
                    for mask in masks:
                        if mask.bit_count()+3*lower<=len(left):
                            t=tuple(x for b,x in enumerate(left) if mask>>b&1)
                            if t not in flags:flags.add(t); n+=4
                assert n+3==len(pos)
        assert answers==[list(map(int,prefix.with_name(prefix.name+'-0.txt').read_text().split()))]
        print(code,tag,'verified')
