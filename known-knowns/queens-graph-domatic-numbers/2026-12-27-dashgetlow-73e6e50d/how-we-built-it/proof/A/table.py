"""Partition as a chosen prefix + exact cover by r maximal independent sets.
The free sets share a 144-column incidence array across all choices.
Only short domains receive additional extensional support clauses."""
import sys,struct,itertools
from pathlib import Path
root=Path('proof/A')
def readprefix():
 d=Path('data/n12-k7.bin').read_bytes()
 assert len(d)==5880
 T=[tuple(d[i:i+7]) for i in range(0,len(d),7)]
 for r in struct.iter_unpack('<16i',Path('attempts/packing/A16.bin').read_bytes()):
  yield [T[i] for i in r]
def num(x):return bin(x).count('1')
def columns(tag):
 if tag=='whole19':
  yield [],None
 elif tag=='20':
  with (root/'supports.txt').open() as data:
   for i,p in enumerate(readprefix()):
    j,n,*m=map(int,next(data).split())
    assert j==i and len(m)==n and len(set(m))==n
    yield p,m
   assert not data.read()
 else:
  assert tag=='slice19'
  for line in (root/'slice.txt').read_text().splitlines():
   import json
   yield json.loads(line)
def known():
 b=list(map(int,Path('candidates/half19.txt').read_text().split()))
 return [[i for i,c in enumerate(b) if c==a] for a in range(19)]
def generate(tag):
 K=20 if tag=='20' else 19
 r=19 if tag=='whole19' else 4
 seq=0;count=0;sign=set()
 def var():
  nonlocal seq
  seq+=1;return seq
 stem='tree-'+tag
 file=(root/(stem+'.cnf')).open('w+')
 file.write(' '*64+'\n')
 def add(*a):
  nonlocal count
  file.write(' '.join(str(-x if abs(x) in sign else x) for x in a)+' 0\n');count+=1
 def amo(xs):
  for a,b in itertools.combinations(xs,2):add(-a,-b)
 # x[c][s] means column c contains square s. h[s] is the union.
 x=[[var() for s in range(144)] for c in range(r)]
 h=[var() for i in range(144)]
 if tag=='whole19':
  for i,t in enumerate(known()):sign.update(x[i][j] for j in t)
 for i in range(144):
  cells=[row[i] for row in x];amo(cells);add(-h[i],*cells)
  for v in cells:add(-v,h[i])
 def keys(i):
  a,b=divmod(i,12);return a,b+12,a+b+24,a-b+58
 lines=[[] for _ in range(70)]
 for i in range(144):
  for j in keys(i):lines[j].append(i)
 for col in x:
  flags=[]
  for line in lines:
   vs=[col[s] for s in line];amo(vs)
   y=var();flags.append(y);add(-y,*vs)
   for v in vs:add(-v,y)
  for i in range(144):add(*(flags[j] for j in keys(i)))
 # Cache row patterns and support implications. The base system above already
 # enforces maximality even when a candidate table is left implicit.
 patterns={};sets={};active=[];nonempty=0
 for row,masks in columns(tag):
  assert len(row)+r==K
  used=set(itertools.chain.from_iterable(row));assert sum(map(len,row))==len(used)
  left=[i for i in range(144) if i not in used]
  a=var();active.append(a)
  for j in range(12):
   vs=tuple(-h[s] if s in used else h[s] for s in range(12*j,12*j+12))
   if vs not in patterns:
    z=var();patterns[vs]=z
    for v in vs:add(-z,v)
   add(-a,patterns[vs])
  if masks is None:continue
  assert all(0<t<1<<len(left) for t in masks)
  # Each chosen set must leave enough for r-1 others, all at least the local minimum.
  minimum=min(map(num,masks),default=7)
  feasible=[tuple(s for b,s in enumerate(left) if (t>>b)&1) for t in masks if num(t)+(r-1)*minimum<=len(left)]
  if feasible:nonempty+=1
  for c in range(r):
   choices=[]
   for team in feasible:
    key=c,team
    if key not in sets:
     v=var();sets[key]=v
     for i in team:add(-v,x[c][i])
    choices.append(sets[key])
   add(-a,*choices)
 assert active
 totalprefixes=len(active)
 while len(active)>64:
  layer=[]
  for j in range(0,len(active),64):
   y=var();layer.append(y);add(-y,*active[j:j+64])
  active=layer
 add(*active)
 file.seek(0);file.write('p cnf %d %d'%(seq,count));file.close()
 print('A',tag,'prefixes',totalprefixes,'nonempty',nonempty,'pattern flags',len(patterns),'support flags',len(sets),'variables',seq,'clauses',count,'sign flips',len(sign))
if __name__=='__main__':
 for tag in sys.argv[1:]:generate(tag)
