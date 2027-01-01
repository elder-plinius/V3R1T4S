"""python3 check_bound.py p09.txt cert.json      (standard library only, whole-number arithmetic, no solver)
Lower bound for every relaxed plan of the transport task (p09.txt: places, roads, trucks, packages; then one line per road 'a b length'; truck starts; 'origin destination' per package).
Why it is a bound. Roads have the same length both ways. Take any relaxed plan. Join the roads that its trucks use, without direction: every connected part that a truck moves in
contains the start of that truck, and every package is carried inside one part, because it only changes trucks at a place both trucks reached. Give each part to one truck that starts
in it, let this truck go over the roads of the part from its start, each road once, and let it carry all packages of the part: the road cost does not grow. So the road cost is at
least the cheapest choice of (a) one truck k(i) for each package i, and (b) for each truck a set of directed roads that leads from its start to both places of each of its packages.
For such a choice and any cut (truck k, package i, places S with the origin or the destination of i but without the start of k): if k(i)=k, truck k uses a road that enters S.
The certificate gives each cut a weight w>=0. CHECK 1: for each truck and each directed road, the weights of the cuts it enters add up to at most its length. Then the road cost of the choice
is at least the sum over packages of the weights of the cuts (k(i), i), so at least B = sum over packages of the minimum over trucks k of the weight of (k, i).
Each package whose destination is not its origin needs at least one pick-up and one drop of cost 1."""
import collections,json,sys
from fractions import Fraction
L=open(sys.argv[1]).read().split('\n'); n,m,T,P=map(int,L[0].split()); E=[tuple(map(int,z.split())) for z in L[1:m+1]]; rt=list(map(int,L[m+1].split())); OD=[tuple(map(int,z.split())) for z in L[m+2:m+2+P]]
assert len(rt)==T and len(OD)==P and len({tuple(sorted(e[:2])) for e in E})==m and all(o!=d for o,d in OD)
c=json.load(open(sys.argv[2])); D=c['denominator']; load=collections.Counter(); y=collections.Counter(); arcs=[(a,b) for a,b,_ in E]+[(b,a) for a,b,_ in E]; length={**{(a,b):x for a,b,x in E},**{(b,a):x for a,b,x in E}}
for q in c['cuts']:
    k,i,w,S=q['truck'],q['package'],q['weight'],set(q['places']); assert w>=0 and isinstance(w,int) and rt[k] not in S and (OD[i][0] in S or OD[i][1] in S)
    y[i,k]+=w
    for a,b in arcs:
        if b in S and a not in S: load[k,a,b]+=w
assert all(v<=length[a,b]*D for (k,a,b),v in load.items()); print('CHECK 1 passed:',len(c['cuts']),'cuts, all road loads within the lengths')
B=Fraction(sum(min(y[i,k] for k in range(T)) for i in range(P)),D); r=-(-B.numerator//B.denominator)
print('road cost at least %.6f, so at least %d; pick-ups and drops at least %d'%(float(B),r,2*P)); print('NO RELAXED PLAN COSTS LESS THAN',r+2*P)
