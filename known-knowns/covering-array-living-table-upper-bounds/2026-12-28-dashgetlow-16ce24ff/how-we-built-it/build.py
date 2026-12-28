from itertools import product,combinations
import sys,math
def plane(q):
 # prime fields, choose first monic cubic without a root
 A,B,C=next((a,b,c) for a,b,c in product(range(q),repeat=3) if all((x**3+a*x*x+b*x+c)%q for x in range(q)))
 print('polynomial',q,A,B,C,flush=True)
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
def base(q):
 X,P,Q=plane(q)
 for i,D in enumerate([P,Q]):
  for x,y,z in X:
   r=[(x*a+y*b+z*c)%q for a,b,c in D]
   yield r+[(u+i)%q for u in r[:q+1]]
def patch(q,mode):
 for d in range(2,q):
  for x,y in product(range(q),repeat=2):
   r=[(y+i*x)%q for i in range(q)]
   r.insert(d if mode else 0,x)
   yield r+[x]*(q*q)+[(z+d)%q for z in r]
 if mode==2:
  for x,y in product(range(q),repeat=2):
   if x!=y:yield [x]*(q+1)+[y]*(q*q)+[(x+i)%q for i in range(q+1)]
def write(path,a):
 with open(path,'x') as f:
  for r in a:print(*r,file=f)
if __name__=='__main__':
 sys.path.insert(0,'.');import check
 q=5;b=list(base(q))
 for i in range(3):
  a=b+list(patch(q,i));p='attempts/orbit/pilot'+str(i)+'.txt';write(p,a)
  print(p,len(a),len(a[0]),check.score(a,len(a),37,q),flush=True)
