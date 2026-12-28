"""Primary A. Direct square memberships. No team catalogue, no board symmetry."""
from itertools import combinations
from pathlib import Path
import sys
K=int(sys.argv[1])
assert K in [21,22,23,24]
N=13
places=range(N*N)
def x(a,c):return 1+169*((c+K-1)%K)+a
def adjacent(a,b):
 r,s=divmod(a,N);i,j=divmod(b,N)
 return r==i or s==j or abs(r-i)==abs(s-j)
clauses=[]
next_id=169*K
def fresh():
 global next_id
 next_id+=1;return next_id
def amo(v):
 for a,b in combinations(v,2):clauses.append((-a,-b))
for a in places:
 v=[x(a,c) for c in range(K)]
 clauses.append(v);amo(v)
for c in range(K):
 for a in places:
  covered=[x(b,c) for b in places if adjacent(a,b)]
  clauses.append(covered)
  for b in covered:
   if b>x(a,c):clauses.append((-x(a,c),-b))
def bound(inputs,cap):
 # out[j] iff at least j+1 true so far. z = a OR (i AND b)
 last=[]
 for i in inputs:
  out=[]
  for j in range(min(len(last)+1,cap+1)):
   z=fresh();out.append(z)
   a=last[j] if j<len(last) else None
   b=last[j-1] if j else None
   if a:clauses.append((-a,z))
   clauses.append(tuple([-i,z]+([-b] if b else [])))
   clauses.append(tuple([-z,i]+([a] if a else [])))
   if b:clauses.append(tuple([-z,b]+([a] if a else [])))
  last=out
 if len(last)>cap:clauses.append((-last[cap],))
marks=[x(a,0) for a in [0,12,84,156,168]]
for axis in [0,1]:
 occupied=[]
 for r in range(N):
  members=[x(a,0) for a in places if divmod(a,N)[axis]==r]
  h=fresh();occupied.append(h)
  for q in members:clauses.append((-q,h))
  clauses.append([-h]+members)
 bound(marks+occupied,(169+len(marks))//K)
path=Path('proof/A')/f'{K}.cnf'
with path.open('x') as f:
 print('p cnf',next_id,len(clauses),file=f)
 for clause in clauses:print(*clause,0,file=f)
print(path,next_id,len(clauses),'cap',174//K)
