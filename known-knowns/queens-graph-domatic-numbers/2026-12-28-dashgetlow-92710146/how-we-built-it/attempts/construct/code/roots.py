from central import *
O=[]
for s in read():
 t=[s]
 for i in range(3):t.append(rotate(t[-1]))
 if s==min(t) and len(set(sum(t,())))==28:O.append((bit(sum(t,())),t))
A=[(bit(s),s) for s in generate()]
L=[]
for (u,a),(v,b) in itertools.combinations(O,2):
 if u&v:continue
 idx=[s for m,s in A if not m&(u|v)]
 pairs=[(s,t) for s,t in itertools.combinations(idx,2) if not bit(s)&bit(t)]
 sym=[(s,t) for s,t in pairs if rotate(s)==t or (rotate(s)==s and rotate(t)==t)]
 L.append(((len(sym),len(pairs),len(idx)),a+b))
L.sort(reverse=True)
print(len(L),[x for x,y in L[:12]])
with open('data/roots.txt','w') as f:
 for x,y in L:print(*sum(y,()),file=f)
