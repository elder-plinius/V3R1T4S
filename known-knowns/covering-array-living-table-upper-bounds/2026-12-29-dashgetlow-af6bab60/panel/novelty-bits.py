"""Test the finite pattern and the closest predecessor independently, without running prior code."""
from itertools import combinations,product
from pathlib import Path
def valid(rows,pairs,cols):
 for i,j in combinations(range(len(rows)),2):
  xor={int(a)^int(b) for a,b in zip(rows[i],rows[j]) if '-' not in (a,b)}
  if xor!={0,1}:return False
 for i,j in pairs:
  if {(a,b)for a,b in zip(rows[i],rows[j]) if '-' not in (a,b)}!=set(product('01',repeat=2)):return False
 return all(len(r)==cols for r in rows)
lines=Path('claim/THEOREM.md').read_text().split('row  origin')[1].split('~~~')[0].strip().splitlines()[1:]
S=[''.join(row.split()[2:])for row in lines]
assert len(S)==11 and valid(S,[(i,i+1) for i in range(0,10,2)],7)
for m in range(6,42):
 S=[''.join('-' if h%m==i else str(int(h in ((i+1)%m,(i+b)%m))) for h in range(2*m-3))for i in range(m) for b in [2,3]]+['0'*(2*m-3)]
 assert valid(S,[(2*i,2*i+1) for i in range(m)],2*m-3)
print('m=5..41 passed')
W=[12,20,8,28,10,34,18,36,48,46,0]
I=[(0,1),(3,7),(4,6),(5,8),(2,9)]
C=I+I[:2]
T=[''.join('-' if j in pair else str((w>>h)&1)for h,pair in enumerate(C))for j,w in enumerate(W)]
print('Prior nine-symbol masks work also on the 5th pair?',valid(T,I,7))
# Can the earlier finite search idea easily find q=11 words? It suffices
# to require all 6 matched pairs, irrespective of which ones are chords.
H=[0,1,2,3,4,5,0,1,2]
avail=[sum(1<<h for h,j in enumerate(H) if j!=i//2)for i in range(13)]
hits=0
def backtrack(prefix):
 global hits
 i=len(prefix)
 if i==12:return prefix
 for word in range(512):
  if word&~avail[i] or word&(avail[i]&-avail[i]):continue
  hits+=1
  prev=prefix+[0]
  feasible=True
  for j,val in zip([*range(i),12],prev):
   shared=avail[i]&avail[j]
   if (word^val)&shared in [0,shared]:
    feasible=False;break
   if i//2==j//2 and not all(shared&x&y for x in [word,~word] for y in [val,~val]):
    feasible=False;break
  if feasible:
   r=backtrack(prefix+[word])
   if r:return r
result=backtrack([])
assert result
print('q=11 old-style finite enumeration, attempts',hits,'solution',result)
