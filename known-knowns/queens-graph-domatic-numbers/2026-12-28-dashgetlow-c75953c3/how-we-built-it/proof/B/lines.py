"""Line palette formulation. Each cell takes a color. The selected color is k-1."""
from pathlib import Path
import sys,itertools,collections
k=int(sys.argv[1])
assert k in (21,22)
dst=Path('proof/B')/('%d.cnf'%k)
def cell(r,c,i):return (13*r+c)*k+i+1
coords=list(itertools.product(range(13),repeat=2))
buckets=collections.defaultdict(list)
def keys(r,c):return ('r',r),('c',c),('d',r-c),('a',r+c)
for x in coords:
 for key in keys(*x):buckets[key].append(x)
assert len(buckets)==76
palette={(key,i):169*k+76*i+j+1 for i in range(k) for j,key in enumerate(sorted(buckets))}
cnf=[]
for a,b in coords:
 # Prohibit pairs of colors within this cell
 cols=[cell(a,b,i) for i in range(k)]
 cnf.append(cols)
 for i in range(k):
  for j in range(i):cnf.append([-cols[j],-cols[i]])
for i in range(k):
 for key,squares in sorted(buckets.items()):
  y=palette[key,i]
  ps=[cell(r,c,i) for r,c in squares]
  cnf.append([-y,*ps])
  for j,p in enumerate(ps):
   cnf.append([y,-p])
   for prior in ps[:j]:cnf.append([-prior,-p])
 for a,b in coords:cnf.append([palette[key,i] for key in keys(a,b)])
# A team using t rows has t pieces. A partition at k has a team of size at
# most floor(169/k), and if none smaller, more such teams than marked cells.
t=169//k
assert k*(t+1)-169>5
marks={(r,c) for r,c in coords if (r in (0,12) and c in (0,12)) or r==c==6}
for axis in 'cr':
 use=[-palette[(axis,i),k-1] for i in range(13)]
 cnf.extend(itertools.combinations(use,t+1))
 for z in itertools.combinations(use,t):
  for a,b in sorted(marks):cnf.append([*z,-cell(a,b,k-1)])
with dst.open('x') as out:
 print('p cnf',max(palette.values()),len(cnf),file=out)
 for clause in cnf:print(*clause,0,file=out)
print(dst,max(palette.values()),len(cnf),t)
