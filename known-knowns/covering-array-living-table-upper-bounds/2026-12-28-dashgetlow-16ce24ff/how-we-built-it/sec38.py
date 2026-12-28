from build import plane,product
from itertools import combinations
import sys
_,P,Q=plane(5)
from ast import literal_eval
J=literal_eval('['+open('attempts/orbit/seven.out').readlines()[1].rsplit('[',1)[1])
P=[P[i] for i in J];Q=[Q[i] for i in J]
with open('attempts/orbit/coeff.in','x') as f:
 for i,j in combinations(range(7),2):
  line={tuple((u*x+v*y)%5 for x,y in zip(Q[i],Q[j])):(u,v) for u,v in product(range(1,5),repeat=2)}
  for k in range(31):
   if Q[k] in line and (k>=7 or j<k):print(i,j,k,*line[Q[k]],file=f)
