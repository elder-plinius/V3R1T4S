import sys,itertools,collections
from pathlib import Path
sys.path.insert(0,'attempts/census/code')
from pack import rotate
def search(avail,sel):
 global nodes
 nodes+=1
 if not avail:
  assert len(sel)==22
  g=[-1]*169
  for j,t in enumerate(sel):
   for v in t:assert g[v]<0;g[v]=j
  assert g[84]<0 and g.count(-1)==1
  g[84]=21
  with open('board.txt','x') as f:
   for r in range(0,169,13):print(*g[r:r+13],file=f)
  print('found',nodes);return True
 if nodes>limit:return False
 best=None
 for i in indices:
  if (avail>>i)&1:
   can=[(m,s) for m,s in choices[i] if m&avail==m]
   if not can:return False
   if best is None or len(can)<len(best):best=can
 for m,s in best:
  if search(avail^m,sel+s):return True
  if nodes>limit:break
 return False
root=int(sys.argv[1])
p=list(map(int,Path('data/roots.txt').read_text().splitlines()[root].split()))
start=[tuple(p[i:i+7]) for i in range(0,56,7)]
b=Path('data/root-%d-8.bin'%root).read_bytes()
T={tuple(b[i:i+8]) for i in range(0,len(b),8)}
for n in map(int,sys.argv[2:]):
 limit=100000 if n==4 else 3000
 nodes=0
 def orb(x):
  z={x}
  for i in range(n-1):
   x=rotate(x) if n==4 else rotate(rotate(x));z.add(x)
  return sorted(z)
 left=set(range(169))-set(p)-{84}
 indices=sorted({orb((x,))[0][0] for x in left})
 rows={}
 for t in sorted(T):
  L=orb(t)
  if L[0]!=t:continue
  pts=set(sum(L,()))
  if len(pts)!=len(L)*8:continue
  rows[sum(1<<i for i in pts if i in indices)]=L
 choices={i:[(m,s) for m,s in rows.items() if m>>i&1] for i in indices}
 print('order',n,'rows',len(rows),collections.Counter(map(len,rows.values())), 'degrees',sorted(map(len,choices.values()))[:8],flush=True)
 if search(sum(1<<i for i in indices),start):break
 print('no hit nodes',nodes,'cap',limit)
