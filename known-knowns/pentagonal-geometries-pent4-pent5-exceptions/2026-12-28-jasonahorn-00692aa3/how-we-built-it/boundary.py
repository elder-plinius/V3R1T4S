# Look at one whole fixed resolution class, not just a single edge. Compare exact decisions on one small quotient.
from itertools import combinations as C, product as X, combinations_with_replacement as M
from collections import Counter
import random,json
from pathlib import Path as P
print('1. C3 fixed class vertical capacity')
for f in (8,5,2):
 shapes=list(M(range(2,12,3),f));print('fixed',f,'total',len(shapes),'fit simple cover',[(t,11-sum(t)) for t in shapes if sum(t)<=11])
print('2. C11 fixed classes require square coverage within all three orbits: 10 neighbours in each.')
for a,b in X(range(3),repeat=2):
 # a steps +/- within, b to second orbit, 4-2a-b to third. columns with 4 neighbours in one orbit already violate pair uniqueness.
 c=4-2*a-b
 if not 0<=b<=c:continue
 # external ordered differences, internal two-step walks not returning to centre. a=2 forbidden by commutative square
 print('within steps, across:',a,b,c,'raw upper',2*a+(2*a)*(2*a-1)+b*(b-1)+c*(c-1),'forbidden',a>=2 or c*(c-1)>10)
print('3. Boundary vs forward scan, free C3 on 33')
# Build a voltage lift of a simple degree-4 quotient by greedily adding edge orbits.
r=random.Random(41233)
def lift():
 for trial in range(10000):
  g=[set() for _ in range(33)];a=list(C(range(11),2));r.shuffle(a)
  for u,v in a:
   if len(g[3*u])==4 or len(g[3*v])==4:continue
   ds=[0,1,2];r.shuffle(ds)
   for d in ds:
    x,y=3*u,3*v+d
    if g[x]&g[y] or any(g[w]&g[y] for w in g[x]):continue
    for j in range(3):
     i,h=x+j,3*v+(j+d)%3;g[i].add(h);g[h].add(i)
    break
  if all(len(t)==4 for t in g):return trial,g
 raise RuntimeError('no lift')
trial,g=lift();assert all(len(g[x]&g[y])<=1 and (x not in g[y] or not g[x]&g[y]) for x,y in C(range(33),2))
P('attempts/backwards/core.json').write_text(json.dumps([sorted(t) for t in g]))
E={(x,y) for x,y in C(range(33),2) if y not in g[x] and not g[x]&g[y]};T=[z for z in C(range(33),3) if all(q in E for q in C(z,2))];print('seed',41233,'retries',trial,'edges',len(E),'triangles',len(T))
def orb(t):return min(tuple(sorted(3*(x//3)+(x+d)%3 for x in t)) for d in range(3))
# For a fixed colour every admissible triangle orbit is either a vertical singleton or moves three distinct fibres. Choose precisely two verticals, then partition the other nine.
Q=sorted({orb(t) for t in T if len({x//3 for x in t})==3}); V={tuple(x//3 for x in z) for z in Q}
print('representatives',len(Q),'support shapes',len(V))
U=set(range(11)); W=Counter(tuple(x//3 for x in z) for z in Q)
def count(u):
 if not u:return 1
 return sum(W[t]*count(u-set(t)) for t in V if min(u) in t and set(t)<=u)
forward=len(list(C(Q,3)));distinct=sum(count(U-set(p)) for p in C(U,2));print('all 3-orbit combinations forward',forward,'boundary disjoint choices using fibre partitions',distinct,'reduction?',distinct<forward)
assert distinct==sum(len({x//3 for q in z for x in q})==9 for z in C(Q,3));print('brute match yes')
