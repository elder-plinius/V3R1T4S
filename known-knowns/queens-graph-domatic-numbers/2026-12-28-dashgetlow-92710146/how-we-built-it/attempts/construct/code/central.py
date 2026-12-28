import sys,itertools
sys.path.insert(0,'attempts/census/code')
from pack import read,rotate
def bit(t):return sum(1<<min(x,168-x) for x in t if x<84)
def pairs(t):return sum(1<<min(x,168-x) for x in t)
def make(t):return tuple(sorted(tuple(t)+tuple(168-x for x in t)))
def covers(x,y):
 i,j=divmod(x,13);a,b=divmod(y,13)
 return i==a or j==b or abs(i-a)==abs(j-b)
rays=[sum(1<<y for y in range(85) if covers(x,y) or covers(168-x,y)) for x in range(84)]
def generate():
 for a in range(84):
  for b in range(a):
   for c in range(b):
    u=((1<<85)-1) ^ (rays[a]|rays[b]|rays[c])
    for d in range(c):
     if not u&~rays[d]:yield make((d,c,b,a))
def save(T):
 assert len(T)==22
 out=[-1]*169
 for j,s in enumerate(T):
  for x in s:
   assert out[x]==-1
   out[x]=j
 assert out.count(-1)==1 and out[84]==-1
 out[84]=21
 with open('board.txt','x') as f:
  for i in range(0,169,13):print(*out[i:i+13],file=f)
 print('22 found',nodes,flush=True)
def search(rem,T):
 global nodes
 nodes+=1
 if not rem:save(T);return True
 best=None;q=rem
 while q:
  i=(q&-q).bit_length()-1;q&=q-1
  cand=[(m,s) for m,s in idx[i] if m&rem==m]
  if not cand:return False
  if best is None or len(cand)<len(best):best=cand
 return any(search(rem^m,T+[s]) for m,s in best)
if __name__=='__main__':
 A=[(bit(s),s) for s in generate()]
 print('central eights',len(A),flush=True)
 all7=read();O=[]
 for s in all7:
  t=[s]
  for i in range(3):t.append(rotate(t[-1]))
  if s==min(t) and len(set(sum(t,())))==28:O.append((bit(sum(t,())),t))
 nodes=0
 for (u,a),(v,b) in itertools.combinations(O,2):
  if u&v:continue
  idx=[[] for _ in range(84)]
  for m,s in A:
   if not m&(u|v):
    for i in s[:4]:idx[i].append((m,s))
  if search(((1<<84)-1)^u^v,a+b):break
 else:print('restricted fail',nodes)
