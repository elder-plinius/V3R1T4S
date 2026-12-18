from build import plane,write,product
import sys
tag=sys.argv[1];folder='attempts/orbit/'
seed=sys.argv[2];s=min((l.split() for l in open(folder+tag+'.out') if l.split()[0]==seed),key=lambda l:int(l[2]))
tag+=seed
wh,C=map(int,s[3:5]);param=[list(map(int,x)) for x in s[5:]]
X,P,Q=plane(5)
I=sorted(range(len(P)),key=lambda i:bool(P[i][2]))
P=[tuple(u*pow(P[i][2],-1,5)%5 for u in P[i]) if P[i][2] else P[i] for i in I];Q=[Q[i] for i in I]
def dot(x,y):return sum(v*w for v,w in zip(x,y))%5
vec=next(x for x in X[1:] if dot(x,Q[0])==dot(x,Q[2])==0)
T=[j for j in range(6,31) if dot(vec,Q[j])==0]
assert len(T)==4
def fill(f):
 for y,w in zip(sorted(set(range(5))-set(f)),sorted(set(range(5))-set(f.values()))):f[y]=w
 assert sorted(f.values())==list(range(5))
 return [f[i] for i in range(5)]
def join(r,v):return r+v
a=[]
for x in X[4:]:
 r=[dot(x,p) for p in P]
 for i,p in enumerate(param):r[i]=p[2+r[i]]
 a.append(r+r[:6])
F=[fill({0:p[0],dot(vec,Q[i]):p[1]}) for i,p in enumerate(param)]

res=[]
for r in range(95):
 t=r//5%5 if r<75 else (r-75)//4
 sw=t>=3 and (r//25==wh if r<75 else (r-75)%4<C)
 singles=[7-t if sw and j in T else t for j in range(6,31)]
 u=[];v=[]
 for i,p in enumerate(param):
  if r>=75 and i>=3:u.append(p[28+r-75]);v.append(p[48+r-75]);continue
  if r<75:
   h=r//25;l=t if i==h else (r%5+(i-(i>h))*t)%5
  else:
   h=i;l=p[28+r-75]
   if t<3:l+=l>=t
   elif i==wh:l=7-t if not l else p[25+l-1]
   else:l=7-t if l==3 else p[25+l]
  u.append(p[10+5*h+l]);v.append((u[-1]+p[7+h])%5)
 res.append(u+singles+v)

from itertools import combinations
for j in range(6,31):
 f={0:4,dot(vec,Q[j]):4 if j in T else 3}
 for i,k in combinations(range(6),2):
  for b,d in product(range(2),repeat=2):
   z={r[j] for r in res if r[i+31*b]==r[k+31*d]==0}
   if len(z)>=4 and 4 not in z:continue
   miss=set(range(4))-z
   if not miss:continue
   images={dot(x,Q[j]) for x in X if (F[i][dot(x,Q[i])]+b)%5==0 and (F[k][dot(x,Q[k])]+d)%5==0}
   if len(images)!=1:continue
   val=images.pop()
   for t in sorted(miss):
    if val in f or t in f.values():
     if f.get(val)!=t:print('inconsistent',i,k,b,d,t,j)
    else:f[val]=t;print('assign',i,k,b,d,t,j,val)
 F.append(fill(f))
for x in X:
 if x in [X[0],vec]:continue
 r=[f[dot(x,p)] for f,p in zip(F,Q)]
 a.append(r+[(v+1)%5 for v in r[:6]])
a.extend(res)
print('excluded',vec,T,'rows',len(a));write(folder+tag+'.txt',a)
U=set(product(range(5),repeat=3))
C=list(zip(*a))
missing=[]
for i,j,k in combinations(range(37),3):
 for m in U-set(zip(C[i],C[j],C[k])):missing.append(((i,j,k),m))
print('true',len(missing),missing[:20])
