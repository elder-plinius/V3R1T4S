"""Full partition CNF, first class chosen by averaging over a C4-invariant cut.
Run in proof/A. Outputs A19.cnf,A19.model or A20.cnf,A20.map.
"""
import sys,itertools
from pathlib import Path
k=int(sys.argv[1])
assert k in (19,20)
name='A'+str(k)
C={1,13,22,23,65,66,77,78,120,121,130,142}
V=range(144)
def rot(x):return (x%12)*12+11-x//12
def orbit(x):return min(x,143-x,rot(x),143-rot(x))
def adj(x,y):
 a,b=divmod(x,12);c,d=divmod(y,12)
 return x!=y and (a==c or b==d or abs(a-c)==abs(b-d))
N=[{u for u in V if adj(x,u)} for x in V]
order=sorted(V,key=lambda x:(len(N[x]),x))
cap=(144+len(C))//k
L=cap-2
board=None
if k==19:
 board=list(map(int,Path('../../attempts/rotation/half.txt').read_text().split()))
 t=min(range(k),key=lambda t:sum(1+(i in C) for i in V if board[i]==t))
 board=[0 if a==t else t if a==0 else a for a in board]
 team={i for i in V if not board[i]}
 x=min(team,key=orbit)
 while orbit(x)!=x:
    x=rot(x)
    board=[board[143-rot(i)] for i in V]
 team={i for i in V if not board[i]}
 assert x in team and min(map(orbit,team))==x
 big=len(team)>=cap
 assert len(team)<=cap and (not big or not team&C)
 seq=[x]
 while len(seq)<L-(not big):
    u=next((u for u in order if N[u].isdisjoint(seq)),None)
    seq.append(min(team&N[u]) if u!=None else x)
 if not big:seq.append(x)
 rem=team-set(seq)
 assert len(rem)<=2
 pair=tuple(sorted(list(rem)+[x]*(2-len(rem))))
 print('model',sorted(team),big,seq,pair)
model=[]
def var(val=False):
 i=len(model)+1;model.append(i if val else -i);return i
f=open(name+'.cnf','w')
f.write(' '*40+'\n')
nc=0
def cl(*a):
 global nc
 if board and not any(model[abs(x)-1]==x for x in a):raise AssertionError(a)
 f.write(' '.join(map(str,a))+' 0\n')
 nc+=1
X=[[var(board and board[v]==t) for v in V] for t in range(k)]
for i in V:
 cl(*(r[i] for r in X))
 for a,b in itertools.combinations(X,2):cl(-a[i],-b[i])
 for row in X:cl(*(row[z] for z in sorted(N[i])))
flag=var(board and big)
for x in sorted(C):cl(-flag,-X[0][x])
Z=[[var(board and seq[d]==v) for v in V] for d in range(L)]
for slot in Z:
 cl(*slot)
 for a,b in itertools.combinations(slot,2):cl(-a,-b)
 for i in V:cl(-slot[i],X[0][i])
anchors=[x for x in V if x==orbit(x)]
cl(*(Z[0][i] for i in anchors))
for x in anchors:
 for i in V:
    if orbit(i)<x:cl(-Z[0][x],-X[0][i])
for x in V:cl(flag,-Z[0][x],Z[-1][x])
D=[None]*144
for d in range(1,L+1):
 complete=True
 prev=None
 for u in order:
    hit=var(board and not N[u].isdisjoint(seq[:d]))
    literals=[Z[d-1][x] for x in sorted(N[u])]
    if d>1:literals.append(D[u])
    cl(-hit,*literals)
    for a in literals:cl(hit,-a)
    D[u]=hit
    if d==L:continue
    guard=[] if prev is None else [-prev]
    if d==L-1:guard.append(-flag)
    # If u is first unhit, choose lowest numbered team member seeing u.
    candidates=sorted(N[u])
    cl(*guard,hit,*(Z[d][x] for x in candidates))
    # conditional exclusion via prefix of earlier team members in this neighbourhood
    earlier=None;seen=False
    for x in candidates:
       if earlier is not None:cl(*guard,hit,-Z[d][x],-earlier)
       seen=seen or (board and board[x]==0)
       cur=var(seen)
       cl(-X[0][x],cur)
       if earlier is not None:cl(-earlier,cur)
       earlier=cur
    complete=complete and (board and model[hit-1]>0)
    ready=var(complete)
    cl(*(guard[:1] if prev is not None else []),-hit,ready)
    cl(-ready,hit)
    if prev is not None:cl(-ready,prev)
    prev=ready
W=[]
for i,j in itertools.combinations_with_replacement(V,2):
 v=var(board and (i,j)==pair)
 W.append(v)
 cl(-v,X[0][i])
 if i!=j:cl(-v,X[0][j])
 for u in V:
    if u not in N[i] and u not in N[j]:cl(-v,D[u])
cl(*W)
f.seek(0);f.write('p cnf %d %d'%(len(model),nc));f.close()
if board:Path(name+'.model').write_text(' '.join(map(str,model))+' 0\n')
with open(name+'.map','w') as f:
 print(flag,L,file=f)
 print(*order,file=f)
 for z in Z:print(*z,file=f)
print(name,len(model),nc)
