"""Color a remaining induced subgraph and dominate the WHOLE graph.
Any one activated admissible prefix suffices. Uses no A files."""
from pathlib import Path
from itertools import combinations
import sys
base=Path('proof/B')
def read():
 g=[]
 for k in (7,8):
  data=Path('data/pivot-12-%d.bin'%k).read_bytes()
  assert len(data)%k==0
  g.extend(tuple(data[i:i+k]) for i in range(0,len(data),k))
 return g
def hit(i,j):
 a,b=divmod(i,12);c,d=divmod(j,12)
 return a==c or b==d or abs(a-c)==abs(b-d)
def check(t):
 assert len(set(t))==len(t) and all(0<=v<144 for v in t)
 assert all(not hit(i,j) for i,j in combinations(t,2))
 assert all(any(hit(i,j) for j in t) for i in range(144))
def cases(tag):
 if tag=='whole19':
  yield []
  return
 g=read()
 if tag in ['20','slice19','decoy19']:
  for j,s in enumerate((base/'groups.txt').read_text().splitlines()):
   p=list(map(int,s.split()))
   assert len(p)==18
   yield [g[i] for i in (p if tag=='20' else p[:-1])]
 if tag=='slice19':
  yield known()[:17]
 if tag=='one19':
  yield known()[:17]
def known():
 board=list(map(int,Path('candidates/half19.txt').read_text().split()))
 return [tuple(i for i,c in enumerate(board) if c==m) for m in range(19)]
def encode(tag):
 k=20 if tag=='20' else 19
 file=base/(tag+'.cnf')
 count=0;idx=0;nb=[[y for y in range(144) if hit(x,y)] for x in range(144)]
 checked=set();rows=[];hints=set()
 if tag=='whole19':
  for j,q in enumerate(known()):
   for x in q:hints.add(2+x*k+j)
 with file.open('w+') as f:
  f.write(' '*64+'\n')
  def clause(a):
   nonlocal count
   f.write(' '.join(str(-x if abs(x) in hints else x) for x in a)+' 0\n');count+=1
  for groups in cases(tag):
   active=idx+1;rows.append(active);idx=active
   taken=set()
   for team in groups:
    if team not in checked:check(team);checked.add(team)
    assert taken.isdisjoint(team);taken.update(team)
   left=[x for x in range(144) if x not in taken]
   r=k-len(groups)
   assert r>=1
   # Local variables for this branch. Clauses with no negative activation
   # literal are only at-most-ones and are satisfied by the all-false pattern.
   table={}
   for x in left:
    t=list(range(idx+1,idx+1+r));idx+=r;table[x]=t
    clause([-active]+t)
    for a,b in combinations(t,2):clause([-a,-b])
   for x in left:
    for y in nb[x]:
     if y in table and y>x:
      for a,b in zip(table[x],table[y]):clause([-a,-b])
   for x in range(144):
    z=[table[y] for y in nb[x] if y in table]
    for c in range(r):clause([-active]+[t[c] for t in z])
  assert rows
  clause(rows)
  f.seek(0);f.write('p cnf %d %d'%(idx,count))
 print('B',tag,'rows',len(rows),'variables',idx,'clauses',count,'sign changes',len(hints),flush=True)
if __name__=='__main__':
 for tag in sys.argv[1:]:
  assert tag in ['20','whole19','slice19','one19','decoy19']
  encode(tag)
