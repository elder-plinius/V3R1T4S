from itertools import product,combinations
import sys,math
def plane(q):
 # prime fields, choose first monic cubic without a root
 A,B,C=next((a,b,c) for a,b,c in product(range(q),repeat=3) if all((x**3+a*x*x+b*x+c)%q for x in range(q)))

 def mul(x,y):
  z=[0]*5
  for i,u in enumerate(x):
   for j,v in enumerate(y):z[i+j]+=u*v
  for i in [4,3]:
   for j,u in enumerate([A,B,C]):z[i-j-1]-=z[i]*u
  return tuple(x%q for x in z[:3])
 def inv(x):
  y=(1,0,0);k=q**3-2
  while k:
   if k&1:y=mul(x,y)
   x=mul(x,x);k//=2
  return y
 X=list(product(range(q),repeat=3))
 P=[x for x in X if next((y for y in x if y),0)==1]
 return X,P,list(map(inv,P))
_,P,Q=plane(5)
J=[6, 11, 16, 26, 1, 21, 0, 2, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 19, 20, 22, 23, 24, 25, 27, 28, 29, 30]
P=[P[i] for i in J];Q=[Q[i] for i in J]
s=open("schedule.txt").read().split()
n=int(s[0]);pre=[list(map(int,v)) for v in s[4:11]];res=[list(map(int,v)) for v in s[11:]]
pairs=[list(map(int,l.split())) for l in open('coeff.in')]
f=[{} for _ in range(31)]
for t in range(n):
 for i,j,k,u,v in pairs:
  if k<7:continue
  for b,d in product(range(2),repeat=2):
   if any(r[14]==t and r[2*i+b]==0 and r[2*j+d]==(t if j==6 else 0) for r in res):continue
   x=(u*pre[i][-b]+v*pre[j][(t if j==6 else 0)-d])%5
   assert f[k].setdefault(x,t)==t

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
for row in a: print(*row)
