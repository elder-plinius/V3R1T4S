# Run in this directory using Python 3 with pypdf, assertions on.
import json, re
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from pypdf import PdfReader
claim=Path('../../claim')
def article(y):
    return '\n'.join(pg.extract_text() for pg in PdfReader(str(y)+'.pdf').pages)
def read(s): return list(map(int,s.split()))
def fig(y,n,caption):
    text=article(y).split(caption)[0]
    assert len(text)<len(article(y))
    a=[read(line) for line in text.rstrip().splitlines()[-n:]]
    assert all(len(r)==n for r in a)
    return sum(a,[])
def added(n,tail):
    p,=[o['patch'] for o in json.load(open(f'files-{n}.json')) if o['filename'].endswith(tail)]
    return read(' '.join(x[1:] for x in p.splitlines() if x.startswith('+')))
def attack(q,p,n=12):
    a,b=divmod(p,n); c,d=divmod(q,n)
    return p!=q and (a==c or b==d or abs(a-c)==abs(b-d))
def stats(s,n=12):
    edges=sum(attack(p,q,n) for p,q in combinations(s,2))
    misses=[q for q in range(n*n) if not any(attack(p,q,n) for p in s)]
    return edges,len(set(misses)-set(s)),len(misses)
def sym(q,h):
    a,b=divmod(q,12)
    if h&1: a,b=b,a
    return (11-a if h&2 else a)*12+(11-b if h&4 else b)
def normalize(b):
    return min(sorted(sorted(sym(i,h) for i,c in enumerate(b) if c==k) for k in set(b)) for h in range(8))
control=read((claim/'candidates/half19.txt').read_text())
for title,n,b in [
 ('Fig 3.2c',12,fig(2025,12,'(c)dom(Q 12)')),
 ('Fig 3.3c',12,fig(2025,12,'(c)tdom(Q 12)')),
 ('Fig 3.4c',12,fig(2025,12,'(c)idom(Q 12)')),
 ('Corr. 2b',10,fig(2026,10,'(b)idom(Q 10)')),
 ('Corr. 2c',11,fig(2026,11,'(c)idom(Q 11)')),
 ('PR 1062',12,added(1062,'object/dom-Q12-21-partition.txt')),
 ('PR 1609',12,added(1609,'object/board.txt')),
 ('PR 1610 control',12,added(1610,'result/board.txt')),
 ('p2 control',12,control)]:
    assert len(b)==n*n
    teams=[[i for i,x in enumerate(b) if x==t] for t in set(b)]
    e,m,g=[sum(a) for a in zip(*(stats(t,n) for t in teams))]
    match=n==12 and normalize(b)==normalize(control)
    print(title,n,len(teams),'attacking pairs',e,'closed misses',m,'open misses',g,'D4 and relabelling equivalent',match)
    assert match==(title=='p2 control')
assert (e,m,len(teams))==(0,0,19)
marks=set(added(1610,'object/marks.txt'))
assert len(marks)==12
for h in range(8):
    mask={sym(q,h) for q in marks}
    raw=(claim/'data/n12-k7.bin').read_bytes()
    teams=[list(raw[i:i+7]) for i in range(0,len(raw),7)]
    misses=[s for s in teams if not mask.intersection(s)]
    assert stats(misses[0])[:2]==(0,0)
    print('PR 1610 transform',h,'missed sevens',len(misses),'example',misses[0])
# Check a near-partition geometrically, independently of team index conventions.
raw8=(claim/'data/n12-k8.bin').read_bytes()
for ids,*triples,holes in json.load(open(claim/'audit/triples.json')):
    cover=[teams[i] for i in ids]+[list(raw8[8*(i-len(teams)):8*(i-len(teams)+1)]) for i in triples]
    assert len(ids)==16 and len(triples)==3 and all(stats(s)[:2]==(0,0) for s in cover)
    assert sorted(sum(cover,[])+holes)==list(range(144))
    print('16 sevens + 3 eights, leftover',holes,stats(holes))
# Exact rational check with no dependence on the search or submitted domains.
weights=Counter()
for team,mass in json.load(open('fraction.json')):
    assert F(mass)>0 and len(team)==len(set(team))
    for h in range(8):
        s=[sym(q,h) for q in team]
        assert all(0<=q<144 for q in s) and stats(s)[:2]==(0,0)
        weights[tuple(sorted(s))]+=F(mass)/8
assert sum(weights.values())==20 and sum(w for s,w in weights.items() if len(s)==7)==16
assert all(sum(w for s,w in weights.items() if i in s)==1 for i in range(144))
print('fractional exact partition, total 20, mass 16 on sevens and 4 on eights')
