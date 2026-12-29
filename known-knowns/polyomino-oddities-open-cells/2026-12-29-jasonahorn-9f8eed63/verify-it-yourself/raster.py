from collections import Counter
from pathlib import Path
import json,sys,copy

def demand(v,reason):
    if not v:raise ValueError(reason)
def point(z):
    demand(type(z)==list and len(z)==2 and all(type(x)==int for x in z),'cell dtype');return tuple(z)
def arr(a):
    demand(type(a)==list and a,'nonempty list');return [point(p) for p in a]
def unique(a):
    o=dict(a);demand(len(o)==len(a),'duplicate keys');return o
def load(path):return json.loads(Path(path).read_bytes(),object_pairs_hook=unique)
def alt(data,key):
    demand(type(data)==dict and sorted(data)==['centre','figure','k','mask','tiles'],'bad fields');demand(data['mask']==key,'source');kk=data['k'];T=data['tiles'];demand(type(T) is list and type(kk)==int and len(T)==kk and kk%2==1,'count');h,k=point(data['centre']);raw=arr(data['figure']);F=set(raw);demand(len(raw)==len(F)==7*kk,'area');
    tile=[(a,b) for b,s in enumerate(key.split('/')) for a,ch in enumerate(s) if ch=='#'];demand(len(tile)==7,'source size');tot=Counter()
    # Compare signed coordinates relative to the centroid. No translated copies enumerated.
    def scaled(t):
        sx,sy=map(sum,zip(*t));return frozenset((7*x-sx,7*y-sy) for x,y in t)
    dirs={(1,0),(0,1),(-1,0),(0,-1)}
    allowed={frozenset((a*x+b*y,sgn*(a*y-b*x)) for x,y in scaled(tile)) for a,b in dirs for sgn in [1,-1]}
    for t in T:
        b=arr(t);demand(len(b)==7 and scaled(b) in allowed,'shape');tot.update(b)
    demand(tot==Counter(raw),'multiplicity mismatch');demand((h,k) in F,'pivot')
    # Raster each horizontal slice; compare its reverse at the other height.
    X,Y=zip(*F);l,r=min(X),max(X);b,t=min(Y),max(Y);demand(r+l==2*h and b+t==2*k,'centre');demand(r-l<len(F) and t-b<len(F),'span')
    rows=[''.join('1' if (x,y) in F else '0' for x in range(l,r+1)) for y in range(b,t+1)];demand(rows==[s[::-1] for s in rows[::-1]],'half turn');demand(rows!=rows[::-1],'lateral');
    if r-l==t-b:
        trans=[''.join(c) for c in zip(*rows)];demand(trans!=rows and trans[::-1]!=rows,'diagonal or quarter turn')
    reached={(h,k)}
    while True:
        q={(x+i,y+j) for x,y in reached for i,j in dirs}&F-reached
        if not q:break
        reached.update(q)
    demand(reached==F,'connectivity');return f'k={kk} area={len(F)} dimensions={r-l+1}x{t-b+1} centre=({h},{k}) exact C2'
if __name__=='__main__':
    try:
        if len(sys.argv)!=3:raise ValueError('usage: raster.py mask witness.json')
        print(alt(load(sys.argv[2]),sys.argv[1]));print('PASS')
    except Exception as exc:print(exc);print('FAIL');sys.exit(1)
