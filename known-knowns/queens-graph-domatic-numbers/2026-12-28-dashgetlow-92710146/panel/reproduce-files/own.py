# "every square holds a queen of the set or is attacked by one" (CLAIM.md)
from pathlib import Path
from collections import Counter
import itertools
claim=Path('../../claim')
squares=set(range(169))
def covers(a,b):
    y,x=divmod(a,13)
    r,c=divmod(b,13)
    return y==r or x==c or abs(y-r)==abs(x-c)
def validate(team):
    assert len(team)==len(set(team)) and set(team)<=squares
    assert all(any(covers(a,b) for a in team) for b in squares)
def validate_board(labels,k):
    assert len(labels)==169 and set(labels)==set(range(k))
    for label in set(labels):
        validate([i for i,x in enumerate(labels) if x==label])
    print(k,'classes, size histogram',sorted(Counter(Counter(labels).values()).items()))
def census():
    binary=Path('own.bin').read_bytes()
    assert binary and len(binary)%7==0
    teams=[tuple(binary[i:i+7]) for i in range(0,len(binary),7)]
    assert teams==sorted(set(teams))
    for team in teams:
        validate(team)
    for f in ('pivot-13-7','suffix'):
        assert binary==(claim/'data'/(f+'.bin')).read_bytes()
    print(len(teams),'validated and matched in both files')
    return teams
def check_disjoint(teams):
    # Maximum clique via greedy vertex coloring of compatibility graph
    n=len(teams)
    adj=[sum(1<<j for j,s in enumerate(teams) if set(t).isdisjoint(s)) for t in teams]
    best=[]
    def extend(path,p):
        nonlocal best
        if len(path)>len(best):best=path
        order=[]
        count=0
        rest=p
        while rest:
            count+=1
            layer=rest
            while layer:
                bit=layer&-layer
                i=bit.bit_length()-1
                order.append((count,i))
                rest^=bit
                layer&=rest&~adj[i]
        for colors,i in reversed(order):
            if len(path)+colors<=len(best):break
            p^=1<<i
            extend(path+[i],p&adj[i])
    extend([], (1<<n)-1)
    for i,j in itertools.combinations(best,2):assert set(teams[i]).isdisjoint(teams[j])
    print('Maximum disjoint seven-square teams:',len(best),best)
    assert len(best)<8*23-169
if __name__=='__main__':
    assert __debug__
    for p,k in [(claim/'board.txt',22),(claim/'data/baseline.txt',21)]:
        rows=[list(map(int,s.split())) for s in p.read_text().splitlines()]
        assert len(rows)==13 and all(len(row)==13 for row in rows)
        validate_board(sum(rows,[]),k)
    check_disjoint(census())
