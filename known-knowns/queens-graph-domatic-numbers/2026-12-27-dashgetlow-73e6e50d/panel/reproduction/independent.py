from collections import Counter, defaultdict
import hashlib, json, struct, itertools, re
from pathlib import Path
p=Path('../../claim')
for row in map(json.loads, (p/'sources/public-reads.jsonl').open()):
    data=(p/'sources'/row['file']).read_bytes()
    assert len(data)==row['size'] and hashlib.sha256(data).hexdigest()==row['sha256']
def hit(q,w):
    x,y=divmod(q,12); a,b=divmod(w,12)
    return x==a or y==b or x+y==a+b or x-y==a-b
def isgood(t):
    return len(set(t))==len(t) and not any(hit(a,b) for a,b in itertools.combinations(t,2)) and all(any(hit(x,y) for y in t) for x in range(144))
def board(file):
    f=file.read_text().splitlines()
    assert len(f)==12 and all(len(r.split())==12 for r in f)
    toks=[t for row in f for t in row.split()]
    assert all(re.fullmatch('0|[1-9][0-9]*',t) for t in toks)
    nums=list(map(int,toks))
    assert set(nums)==set(range(19))
    groups=[tuple(x for x,c in enumerate(nums) if c==j) for j in range(19)]
    assert all(map(isgood,groups))
    print(file.name,Counter(map(len,groups)))
    return groups
seed=board(p/'candidates/half19.txt')
for pref in ('A/tree-','B/'):
    for typ in ('slice19','whole19'):
        board(p/f'proof/{pref}{typ}-0.txt')
allcells=set(range(144))
for line in (p/'proof/A/slice.txt').open():
    prefix,masks=json.loads(line); assert len(prefix)==15 and all(map(isgood,prefix))
    used=list(itertools.chain(*prefix)); assert len(set(used))==len(used)
    free=sorted(allcells-set(used))
    assert len(masks)==len(set(masks))
    for m in masks:
        assert 0<m<2**len(free)
        assert isgood([q for j,q in enumerate(free) if m>>j&1])
teams=sorted((tuple(map(int,row.split())) for row in open('mine.txt')),key=lambda x:(len(x),x))
assert len(set(teams))==len(teams)==287928
for k in (7,8):
    have=b''.join(bytes(t) for t in teams if len(t)==k)
    assert have==(p/f'data/n12-k{k}.bin').read_bytes()==(p/f'data/pivot-12-{k}.bin').read_bytes()
print('Both catalogs identical')
def transform(i,s):
    a,b=divmod(i,12)
    if s>=4:a,b=b,a
    for j in range(s%4):a,b=11-b,a
    return a*12+b
catalog={t:i for i,t in enumerate(teams[:840])}
maps=[[catalog[tuple(sorted(transform(x,s) for x in t))] for t in teams[:840]] for s in range(8)]
assert all(sorted(h)==list(range(840)) for h in maps)
assert len({min(h[i] for h in maps) for i in range(840)})==105
masks=[sum(1<<x for x in t) for t in teams]
prefixes=set()
for ids in struct.iter_unpack('<16i',(p/'attempts/packing/A16.bin').read_bytes()):
    assert all(0<=j<840 for j in ids)
    for h in maps: prefixes.add(tuple(sorted(h[v] for v in ids)))
print('D4 coverage',len(prefixes))
for s in (p/'attempts/packing/B16.txt').open():
    ids=tuple(sorted(map(int,s.split())))
    assert len(ids)==16
    prefixes.remove(ids)
assert not prefixes
# Independent route to every 18-team prefix. Project A's checked support tables
# onto seven/eight classes and expand D4 only after forming unordered pairs.
index={m:i for i,m in enumerate(masks)}
expected=set()
board=(1<<144)-1
nsmall=nsmallpair=0
for i,(ids,line) in enumerate(zip(struct.iter_unpack('<16i',(p/'attempts/packing/A16.bin').read_bytes()),(p/'proof/A/supports.txt').open(),strict=True)):
    left=board^sum(masks[x] for x in ids)
    pos=[j for j in range(144) if left>>j&1]
    assert len(pos)==32
    j,n,*support=map(int,line.split())
    assert i==j and len(set(support))==len(support)==n
    small=[m for m in support if m.bit_count()<=8];nsmall+=len(small)
    for a,b in itertools.combinations(small,2):
        if a&b:continue
        nsmallpair+=1
        assert a.bit_count()==b.bit_count()==8
        for z,h in enumerate(maps):
            u,v=[index[sum(1<<transform(q,z) for j,q in enumerate(pos) if mask>>j&1)] for mask in (a,b)]
            expected.add(tuple(sorted([h[x] for x in ids]+[u,v])))
print('A small choices / pairs / D4 extensions',nsmall,nsmallpair,len(expected))
geometry=Counter()
triples=set()
links=defaultdict(list)
for j,t in enumerate(teams):
    if j>=840:links[t[:3]].append(j)

A=lambda ids: [x for j in ids for x in teams[j]]
def bicoloring(H):
    stack=[([],[])]
    for x in H:
        stack=[(a+[x],b) for a,b in stack if not any(hit(x,y) for y in a)] + [(a,b+[x]) for a,b in stack if not any(hit(x,y) for y in b)]
    return any(isgood(a) and isgood(b) for a,b in stack)
for i,(row,desc) in enumerate(zip((p/'proof/B/groups.txt').open(),(p/'audit/geometry.jsonl').open(),strict=True)):
    ids=list(map(int,row.split()))
    assert len(ids)==18 and ids==sorted(set(ids)) and ids[15]<840<=ids[16] and ids[0]>=0
    expected.remove(tuple(ids))
    occupied=A(ids)
    assert len(set(occupied))==len(occupied)==128
    H=sorted(allcells-set(occupied))
    assert not bicoloring(H)
    holes=sum(1<<x for x in H)
    for key in itertools.combinations(H,3):
        for j in links.get(key,()):
            if masks[j]&~holes:continue
            tail=tuple(sorted(set(H)-set(teams[j])))
            assert not isgood(tail)
            triples.add((tuple(ids[:16]),*sorted(ids[16:]+[j]),tail))
    j,typ,items=json.loads(desc)
    assert i==j
    geometry[typ]+=1
    if typ=='domination':
        assert len(items)==1 and sum(hit(items[0],x) for x in H)<2
    elif typ=='other':assert items==H
    else:
        assert len(set(items))==len(items)==3 and set(items)<=set(H)
        assert all(hit(a,b) for a,b in itertools.combinations(items,2))
        if typ!='triangle':
            assert len({dict(row=x//12,column=x%12,sum=x//12+x%12,difference=x//12-x%12)[typ] for x in items})==1
assert not expected
print('B exhaustive two-color failures',geometry)
given=json.loads((p/'audit/triples.json').read_text())
assert len(given)==len(triples)==8
assert {(tuple(h),a,b,c,tuple(t)) for h,a,b,c,t in given}==triples
for *_,t in sorted(triples):
    print(t,'attacks',sum(hit(x,y) for x,y in itertools.combinations(t,2)),'undominated',sum(not any(hit(x,y) for x in t) for y in range(144)))
print('All independent checks passed')
