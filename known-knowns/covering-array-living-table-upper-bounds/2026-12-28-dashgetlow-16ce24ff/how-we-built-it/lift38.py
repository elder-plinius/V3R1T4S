import sys
from build import write,product
sys.path.insert(0,'.')
from check import score
header=open('attempts/orbit/code/sec38.py').read().split('with open')[0]
exec(header)
name=sys.argv[1]
s=[l.split() for l in open('attempts/orbit/'+name+'.out') if l[0]!='c' and l.split()[3]=='0'][-1]
n=int(s[0]);pre=[list(map(int,v)) for v in s[4:11]];res=[list(map(int,v)) for v in s[11:]]
pairs=[list(map(int,l.split())) for l in open('attempts/orbit/coeff.in')]
f=[{} for _ in range(31)]
for t in range(n):
 for i,j,k,u,v in pairs:
  if k<7:continue
  for b,d in product(range(2),repeat=2):
   if any(r[14]==t and r[2*i+b]==0 and r[2*j+d]==(t if j==6 else 0) for r in res):continue
   x=(u*pre[i][-b]+v*pre[j][(t if j==6 else 0)-d])%5
   assert f[k].setdefault(x,t)==t
print('forced',f)
for k in range(31):
 if k<7:f[k]={x:i for i,x in enumerate(pre[k])}
 else:
  for x,y in zip(sorted(set(range(5))-set(f[k])),sorted(set(range(5))-set(f[k].values()))):f[k][x]=y
 assert sorted(f[k].values())==list(range(5))
a=[]
for e,D in enumerate([P,Q]):
 for x,y,z in product(range(5),repeat=3):
  if e==0 and x==y==0 and z<n:continue
  r=[(x*i+y*j+z*k)%5 for i,j,k in D]
  if e:r=[f[k][u] for k,u in enumerate(r)]
  else:r=[u*pow(k,-1,5)%5 if k else u for u,(_,_,k) in zip(r,P)]
  a.append(r+[(v+e)%5 for v in r[:7]])
a+=[r[:14:2]+[r[-1]]*24+r[1:14:2] for r in res]
print(name,s[:4],len(a),score(a,len(a),38,5));write('attempts/orbit/'+name+'.txt',a)
