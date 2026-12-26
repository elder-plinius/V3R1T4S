import itertools
S={tuple(sorted(map(int,l.split()))) for l in open('attempts/structure/seven')}
A=set()
for l in open('attempts/structure/anchored8'):
 t=list(map(int,l.split()))
 if any(u in S for u in itertools.combinations(sorted(t),7)): continue
 for _ in range(4):
    A.add(tuple(sorted(t)))
    A.add(tuple(sorted(12*(x%12)+x//12 for x in t)))
    t=[12*(x%12)+11-x//12 for x in t]
print('minimal 8',len(A))
with open('attempts/structure/eight','w') as f:
 for t in sorted(A):print(*t,file=f)
C={1,10,131,120,121,130,13,22,65,66,77,78}
print('cut',sorted(C),'hits',sum(not C.isdisjoint(t) for t in S))
print('8 cut avoidance',sum(C.isdisjoint(t) for t in A))
