from table import *
import json,random
def attacked(i,j):
 a,b=divmod(i,12);c,d=divmod(j,12)
 return a==c or b==d or abs(a-c)==abs(b-d)
allcells=(1<<144)-1
adj=[sum(1<<j for j in range(144) if attacked(i,j)) for i in range(144)]
def options(row):
 used=set(itertools.chain(*row));left=[i for i in range(144) if i not in used]
 col={i:1<<j for j,i in enumerate(left)}
 available=sum(1<<i for i in left)
 res=[]
 def rec(A,D,T,n):
  if not D:
   res.append(T);return
  if n>=min(12,len(left)-21):return
  best=200;s=D
  while s:
   b=s&-s;s-=b
   q=adj[b.bit_length()-1]&A
   if not q:return
   c=num(q)
   if c<best:best=c;choices=q
  while choices:
   b=choices&-choices;choices-=b;A-=b;i=b.bit_length()-1
   rec(A&~adj[i],D&~adj[i],T|col[i],n+1)
 rec(available,allcells,0,0)
 return sorted(res)
if __name__=='__main__':
 rng=random.Random(92612)
 data=[];good=known()
 for i,g in enumerate(readprefix()):
  if i%163==0:data.append(g[:15])
 for j in range(4):
  row=list(good);rng.shuffle(row);data.append(row[:15])
 rng.shuffle(data)
 with (root/'slice.txt').open('w') as f:
  for p in data:
   m=options(p)
   f.write(json.dumps([p,m])+'\n')
 print('generated',len(data),'control rows')
