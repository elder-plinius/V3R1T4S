from collections import Counter
import re
from pathlib import Path
def turn(v):return v%13*13+12-v//13
def rotate(S):return tuple(sorted(map(turn,S)))
def orbit(S):
 for i in range(4):
  yield S
  yield tuple(sorted(168-x+2*(x%13)-12 for x in S))
  S=rotate(S)
def read():
 b=Path('data/pivot-13-7.bin').read_bytes()
 return [tuple(b[i:i+7]) for i in range(0,len(b),7)]
def check(t):
 seeds=[]
 for x in re.split(r'<a name="Solution\d+"></a>',Path('data/early-seed.html').read_text())[1:]:
  cells=[a for r in x.strip().splitlines()[:13] for a in r.split('<td')[2:]]
  assert len(cells)==169
  s=tuple(i for i,c in enumerate(cells) if '&#9813;' in c)
  assert len(s)==7
  seeds.append(s)
 print('Bozoki et al.',len(seeds),Counter(len(set(orbit(s))) for s in seeds))
 assert set(t)=={z for s in seeds for z in orbit(s)}
 for s in t:
  for a in range(169):
   assert any(x//13==a//13 or x%13==a%13 or abs(x//13-a//13)==abs(x%13-a%13) for x in s)
 print('verified labelled',len(t),'unique',len(set(t)))
 for s in [set([0,12,156,168,84]),set(range(0,169,2))]:print(s if len(s)<6 else 'even',Counter(len(s.intersection(a)) for a in t))
 print('frequencies',Counter(sum(t,())).most_common(20))
def pack(t):
 adj=[sum(1<<j for j,b in enumerate(t) if set(a).isdisjoint(b)) for a in t]
 best=[];nodes=0
 def rec(mask,seq):
  nonlocal best,nodes
  nodes+=1
  if len(seq)>len(best):
   best=seq;print('packing',len(seq),seq,flush=True)
  order=[];c=0;rem=mask
  while rem:
   c+=1;q=rem
   while q:
    b=q&-q;i=b.bit_length()-1
    q&=~(adj[i]|b);rem^=b;order.append((i,c))
  for i,bound in reversed(order):
   if len(seq)+bound<=len(best):return
   rec(mask&adj[i],seq+[i]);mask^=1<<i
 rec((1<<len(t))-1,[])
 print('maximum',len(best),best,nodes)
 print('witness',[t[i] for i in best])
if __name__=='__main__':
 t=read();check(t);pack(t)
