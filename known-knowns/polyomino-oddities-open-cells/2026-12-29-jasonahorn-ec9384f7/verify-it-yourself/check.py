"""Strict JSON, integer grid, exact D4 checks. Standard library only."""
import sys,json,hashlib
from pathlib import Path
MASK='#../###/.#./##.'
SHA='ec9384f7a6c6cf15347ff07790043b54dc31ef0a64052e23284f9a6160d74157'
def require(ok,what):
    if not ok:raise ValueError(what)
def unique(pairs):
    d=dict(pairs);require(len(d)==len(pairs),'duplicate JSON key');return d
def parse(raw):return json.loads(raw.decode('utf-8'),object_pairs_hook=unique)
def point(p):
    require(type(p)==list and len(p)==2 and all(type(i)==int for i in p),'not an integer pair');return tuple(p)
def cells(seq):
    require(type(seq)==list and seq,'empty or not list');x=set(map(point,seq));require(len(x)==len(seq),'repeated cell');return x
def move_to_origin(S):
    x0=min(x for x,y in S);y0=min(y for x,y in S)
    return frozenset((x-x0,y-y0) for x,y in S)
def orbit(s):
    for i in range(4):
        yield 'turn'+str(90*i),move_to_origin(s)
        yield 'flip'+str(90*i),move_to_origin({(-x,y) for x,y in s})
        s={(-y,x) for x,y in s}
def connected(S):
    todo=[next(iter(S))];seen=set(todo)
    while todo:
        x,y=todo.pop()
        for p in ((x+1,y),(x-1,y),(x,y-1),(x,y+1)):
            if p in S and p not in seen:seen.add(p);todo.append(p)
    return seen==S
def verify(d,mask=MASK,k=17,centre=(0,0)):
    require(type(d)==dict and set(d)=={'k','mask','centre','tiles','figure'},'schema')
    require(d['mask']==mask,'wrong mask')
    tile={(x,y) for y,row in enumerate(mask.split('/')) for x,ch in enumerate(row) if ch=='#'}
    require(len(tile)==7 and connected(tile),'not a heptomino')
    allowed={a for _,a in orbit(tile)}
    require(type(d['k'])==int and d['k']==k and k>0 and k%2==1,'odd count')
    require(type(d['tiles'])==list and len(d['tiles'])==k,'tile list')
    pivot=point(d['centre']);require(pivot==centre,'wrong pivot');a,b=pivot
    F=cells(d['figure']);cover=set()
    for block in d['tiles']:
        p=cells(block); require(move_to_origin(p) in allowed,'not congruent')
        require(cover.isdisjoint(p),'overlap');cover.update(p)
    require(cover==F and len(F)==7*k,'union')
    require(pivot in F,'uncovered pivot');require(connected(F),'disconnected')
    require({(2*a-x,2*b-y) for x,y in F}==F,'half turn')
    stab=[op for op,S in orbit(F) if S==move_to_origin(F)]
    require(stab==['turn0','turn180'],'not exact C2')
    W,H=[max(p[i] for p in F)-min(p[i] for p in F)+1 for i in (0,1)]
    return f'{mask} k={k} cells={len(F)} box={W}x{H} connected centre={pivot} stabilizer={",".join(stab)}'
def main(path):
    raw=Path(path).read_bytes();d=parse(raw);print(verify(d))
    digest=hashlib.sha256(raw).hexdigest(); require(digest==SHA,'different object bytes'); print('sha256',digest)
if __name__=='__main__':
    try:main(sys.argv[1]);print('PASS')
    except Exception as err:print('rejected:',err);print('FAIL');sys.exit(1)
