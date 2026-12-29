#!/usr/bin/env python3
"""Exact finite checker for an odd, connected, half-turn heptomino figure. Coordinates are cell centres."""
from pathlib import Path
import json,sys

def require(b,why):
    if not b:raise ValueError(why)
def unique(pairs):
    require(len(dict(pairs))==len(pairs),'duplicate field');return dict(pairs)
def parse(path):return json.loads(Path(path).read_text('utf-8'),object_pairs_hook=unique)
def pts(raw):
    require(type(raw) is list and raw,'array')
    for v in raw:require(type(v) is list and len(v)==2 and all(type(x) is int for x in v),'integer pair')
    s=set(map(tuple,raw));require(len(s)==len(raw),'duplicate cell');return s
def connected(s):
    left=set(s);q=[left.pop()]
    while q:
        x,y=q.pop()
        for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if p in left:left.remove(p);q.append(p)
    return not left
def norm(s):
    a=min(x for x,y in s);b=min(y for x,y in s);return tuple(sorted((x-a,y-b) for x,y in s))
def images(s):
    for i in range(4):
        yield norm(s);yield norm({(-x,y) for x,y in s});s={(-y,x) for x,y in s}
def shape(mask):
    rows=mask.split('/');require(all(len(r)==len(rows[0]) and not set(r)-set('#.') for r in rows),'mask')
    t={(x,y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='#'};require(len(t)==7 and connected(t),'shape');return t
def check(d,mask,only=True):
    require(type(d) is dict and set(d)=={'mask','k','figure','tiles','centre'},'fields')
    require(d['mask']==mask,'wrong source mask');t=shape(mask);orbit=set(images(t));k=d['k'];require(type(k) is int and k>0 and k%2==1,'odd k')
    require(type(d['tiles']) is list and len(d['tiles'])==k,'tile count');s=pts(d['figure']);require(len(s)==7*k,'area')
    u=set()
    for cells in d['tiles']:
        a=pts(cells);require(norm(a) in orbit,'not congruent');require(not a&u,'overlap');u.update(a)
    require(s==u,'cover');require(connected(s),'not edge-connected')
    (h,j),=pts([d['centre']]);require((h,j) in s,'centre empty');require({(2*h-x,2*j-y) for x,y in s}==s,'rotation')
    eq=[i for i,b in enumerate(images(s)) if b==norm(s)];require(not only or eq==[0,4],'extra symmetry')
    a,b=zip(*s);return dict(k=k,area=len(s),bbox=[max(a)-min(a)+1,max(b)-min(b)+1],centre=[h,j],D4=eq)
if __name__=='__main__':
    try:
        if len(sys.argv)!=3:raise ValueError('usage: check.py shape-mask witness.json')
        print(check(parse(sys.argv[2]),sys.argv[1]));print('PASS')
    except Exception as exc:print(str(exc));print('FAIL');sys.exit(1)
