"""Confirm listed games through legal play beside an ordinary Nim heap."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from oracle import audit,sequence,require


def partner(moves):
    """Exactly one losing Nim partner per row. Store losing pairs explicitly."""
    losses = set()
    representatives = []
    width=max(moves)
    seen={}
    for_step = range(len(moves)+1)
    while True:
        heap=len(representatives)
        losing=[]
        for k in for_step:
            # A turn can reduce only one of the two heaps.
            if any((heap,smaller) in losses for smaller in range(k)):
                continue
            if any((heap-d,k) in losses for d in moves if heap>=d):
                continue
            losses.add((heap,k))
            losing.append(k)
        require(len(losing)==1,'not exactly one losing partner')
        representatives.append(losing[0])
        if len(representatives)<width:
            continue
        tail=tuple(representatives[-width:])
        index=len(representatives)-width
        if tail in seen:
            start=seen[tail]
            return start,index-start,representatives
        seen[tail]=index


def confirm(moves):
    t,p,g = sequence(moves)
    require(audit(moves,t,p),'period check')
    require(partner(moves)==(t,p,g),'independent disjunctive game')
    return t,p


if __name__=='__main__':
    lines=Path('object/A389690_29.txt').read_text('ascii').splitlines()
    require(lines[:2]==['sequence A389690','n 29'],'object')
    expected=int(lines[2].split()[1])
    cases=[tuple(map(int,line.split()[1:])) for line in lines if line.startswith('maximising ')]
    require(cases and len(cases)==len(set(cases)),'need distinct witnesses')
    for s in cases:
        require(s==tuple(sorted(set(s))) and min(s)>0 and max(s)==29,'invalid moves')
        onset,period=confirm(s)
        require(period==expected,'period mismatch')
        print('witness',s,'onset',onset,'period',period)
    print('individual witness check only, no upper bound')
