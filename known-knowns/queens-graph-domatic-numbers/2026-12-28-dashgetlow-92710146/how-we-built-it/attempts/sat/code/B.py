# Five-bit labels, witness on a line, and disjoint exact-sevens projection.
from collections import Counter
from itertools import combinations,product
import sys
K=int(sys.argv[1]);assert 22<=K<=23
size=0;clauses=[]
def alloc():
 global size
 size+=1
 return size
def emit(*l):clauses.append(l)
P=list(product(range(13),repeat=2))
g=[int(x) for x in open('board.txt').read().split()] if K==22 else [0]*169
bits={p:[alloc()*(-1 if h&(1<<b) else 1) for b in range(5)] for p,h in zip(P,g)}
def neq(p,c):
 return [v if (c>>b)&1==0 else -v for b,v in enumerate(bits[p])]
eq={}
for p in P:
 for c in range(32):
  d=neq(p,c)
  if c>=K:emit(*d);continue
  v=alloc();eq[p,c]=v
  for x in d:emit(-v,-x)
  emit(v,*d)
def lines(r,c):return ((0,r),(1,c),(2,r+c),(3,r-c))
L={s:[p for p in P if s in lines(*p)] for s in set(y for p in P for y in lines(*p))}
for c in range(K):
 R={s:alloc() for s in L}
 for s in L:emit(-R[s],*(eq[p,c] for p in L[s]))
 for p in P:emit(*(R[s] for s in lines(*p)))
# Selected supports are monochrome and disjoint. At least 8K-169 are necessary.
data=open('data/suffix.bin','rb').read()
teams=[tuple(data[j:j+7]) for j in range(0,len(data),7)]
z={t:alloc() for t in teams}
for t in teams:
 for a,b in zip(t,t[1:]):
  for u,v in zip(bits[P[a]],bits[P[b]]):
   emit(-z[t],u,-v);emit(-z[t],-u,v)
for a,b in combinations(teams,2):
 if not set(a).isdisjoint(b):emit(-z[a],-z[b])
need=K*8-len(P)
def combine(nodes):
 if len(nodes)==1:return nodes[0]
 m=len(nodes)//2
 a,b=combine(nodes[:m]),combine(nodes[m:])
 v=[alloc() for _ in range(min(need,len(a)+len(b)))]
 for i,j in product(range(len(a)+1),range(len(b)+1)):
  if i+j<len(v):emit(-v[i+j],*a[i:i+1],*b[j:j+1])
  if 0<i+j<=len(v):emit(v[i+j-1],*([-a[i-1]] if i else []),*([-b[j-1]] if j else []))
 return v
groups=[]
while teams:
 x=Counter(p for t in teams for p in t).most_common(1)[0][0]
 group=[t for t in teams if x in t]
 assert all(set(a)&set(b) for a,b in combinations(group,2))
 u=combine([[z[t]] for t in group])
 if len(u)>1:emit(-u[1]) # within a pairwise-conflicting group at most one can be selected
 groups.append(u)
 teams=[t for t in teams if x not in t]
emit(combine(groups)[need-1])
print('B',K,size,len(clauses),'groups',len(groups),'need',need)
with open('proof/B%d.cnf'%K,'w') as out:
 out.write('p cnf %d %d\n'%(size,len(clauses)))
 for line in clauses:out.write(' '.join(map(str,line))+' 0\n')
