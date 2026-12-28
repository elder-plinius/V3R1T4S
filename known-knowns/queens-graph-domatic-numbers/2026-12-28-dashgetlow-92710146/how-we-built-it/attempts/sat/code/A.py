# One hot on squares. Increasing list of distinct marked representatives.
import itertools,sys
from pathlib import Path
k=int(sys.argv[1]);assert k in (22,23)
hint=list(map(int,Path("board.txt").read_text().split())) if k==22 else [-1]*169
C=[];V=0
def var(prefer=False):
 global V
 V+=1
 return -V if prefer else V
X=[[var(hint[p]==a) for a in range(k)] for p in range(169)]
for row in X:
 C.append(row)
 for u,v in itertools.combinations(row,2):C.append([-u,-v])
for p in range(169):
 i,j=divmod(p,13)
 N=[q for q in range(169) if i==q//13 or j==q%13 or abs(i-q//13)==abs(j-q%13)]
 for a in range(k):C.append([X[q][a] for q in N])
raw=Path('data/pivot-13-7.bin').read_bytes()
S=[raw[i:i+7] for i in range(0,len(raw),7)]
M=[0,1,12,16,22,25,40,84,118,143,156,167,168]
assert all(set(t)&set(M) for t in S)
buckets=[[] for _ in M]
for t in S:
 j=min(M.index(v) for v in t if v in M)
 y=var(len({hint[q] for q in t})==1 and k==22)
 buckets[j].append(y)
 for a in range(k):
  for q in t[1:]:C.append([-y,-X[t[0]][a],X[q][a]])
prev=None
for h in range(8*k-169):
 row=[var() for _ in M]
 C.append(row)
 for j,r in enumerate(row):
  C.append([-r]+buckets[j])
  if prev:C.append([-r]+prev[:j])
 prev=row
print('A',k,V,len(C),list(map(len,buckets)))
with open('proof/A%d.cnf'%k,'w') as f:
 print('p cnf',V,len(C),file=f)
 for c in C:print(*c,0,file=f)
