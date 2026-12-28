from build import plane,product,write,combinations
import sys
sys.path.insert(0,'.')
from check import score
X,P,Q=plane(5);I=[i for i,x in enumerate(P) if not x[2]]
v=next(i for i in range(31) if i not in I)
def on(i,j,k):
 a,b,c=Q[i];u,v,w=Q[j];r,s,t=Q[k]
 return (a*(v*t-w*s)+b*(w*r-u*t)+c*(u*s-v*r))%5==0
pairs=[(i,j) for i,j in combinations(I,2) if on(i,j,v)]
J=[i for t in pairs for i in t];J+=[i for i in I if i not in J];J+=[v];J+=[i for i in range(31) if i not in J]
print(I,v,pairs,J)
a=[]
for block,D in enumerate([P,Q]):
 for x,y,z in X[1-block:]:
  r=[(x*D[i][0]+y*D[i][1]+z*D[i][2])%5 for i in J]
  a.append(r+[(u+block)%5 for u in r[:7]])
def inactive(d,c,x):return -d*x*pow(c,-1,5)%5
for h in range(3):
 d=h+2
 for x,y in product(range(5),repeat=2):
  r=[];s=0
  for i in range(7):
   if i//2==h:r.append(inactive(d,i%2+1,x))
   else:
    t=(y+s*x)%5;s+=1
    r.append((-d*(1-t if i%2 else t))%5)
  a.append(r+[x]*24+[(u+d)%5 for u in r])
for x in range(5):
 for t in range(1,5):
  r=[inactive(2+i//2,1+i%2,x+(1+i%2)*t) for i in range(6)]
  a.append(r+[0]+[x]*24+[(z+2+i//2)%5 for i,z in enumerate(r)]+[0])
print(len(a),score(a,len(a),38,5));write('attempts/orbit/seven.txt',a)
