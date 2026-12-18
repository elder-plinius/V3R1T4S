#!/usr/bin/env python3
# Exact maximum independent set in the union of two valid d=4 constant-weight codes.
# The common core is isolated; the exclusive parts form a bipartite conflict graph.
# alpha(union) = core + |A|+|B| - maximum_matching. Deterministic ordering.
import sys,itertools
from collections import deque,defaultdict

def load(path):
    out=[]
    for line in open(path):
        line=line.strip()
        if not line or line.startswith('#'):continue
        out.append(tuple(i for i,c in enumerate(line) if c=='1'))
    return out

def hopcroft(adj):
    # adjacency left index -> sorted right indices; deterministic queues
    pairU={u:-1 for u in adj}; pairV={}
    for u in adj:
      for v in adj[u]: pairV.setdefault(v,-1)
    dist={}
    def bfs():
      q=deque();found=False
      for u in sorted(adj):
        if pairU[u]<0:dist[u]=0;q.append(u)
        else:dist[u]=-1
      while q:
        u=q.popleft()
        for v in adj[u]:
          pu=pairV[v]
          if pu<0:found=True
          elif dist[pu]<0:
            dist[pu]=dist[u]+1;q.append(pu)
      return found
    def dfs(u):
      for v in adj[u]:
        pu=pairV[v]
        if pu<0 or (dist[pu]==dist[u]+1 and dfs(pu)):
          pairU[u]=v;pairV[v]=u;return True
      dist[u]=-1;return False
    m=0
    while bfs():
      for u in sorted(adj):
        if pairU[u]<0 and dfs(u):m+=1
    return m,pairU,pairV

def main():
  if len(sys.argv)<5:
    print('usage merge2.py n w codeA codeB [outselected]');return 2
  n,w=map(int,sys.argv[1:3]);A0=load(sys.argv[3]);B0=load(sys.argv[4])
  A=set(A0);B=set(B0);core=A&B
  ea=sorted(A-core);eb=sorted(B-core)
  ia={x:i for i,x in enumerate(ea)};ib={x:i for i,x in enumerate(eb)}
  # map slots of A-exclusive words
  sm={}
  for i,x in enumerate(ea):
    for ss in itertools.combinations(x,w-1):sm.setdefault(ss,[]).append(i)
  adj={i:set() for i in range(len(ea))}
  edges=0
  for j,y in enumerate(eb):
    hit=set()
    for ss in itertools.combinations(y,w-1):
      hit.update(sm.get(ss,()))
    for i in hit:adj[i].add(j);edges+=1
  adj={i:sorted(v) for i,v in adj.items()}
  m,pu,pv=hopcroft(adj)
  alpha=len(core)+len(ea)+len(eb)-m
  print(f'core {len(core)} Aex {len(ea)} Bex {len(eb)} edges {edges} matching {m} alpha {alpha} gainA {alpha-len(A)} gainB {alpha-len(B)}')
  # reconstruct minimum vertex cover by Koenig: unmatched-left-alternating reachable vertices
  # standard: Z from free L via alternating paths (nonmatching L->R, matching R->L)
  adjR=defaultdict(list)
  for i,vs in adj.items():
    for j in vs:adjR[j].append(i)
  ZL=set();ZR=set();q=deque()
  for i in range(len(ea)):
    if pu.get(i,-1)<0:ZL.add(i);q.append(('L',i))
  while q:
    side,x=q.popleft()
    if side=='L':
      for j in adj.get(x,[]):
        if pu.get(x,-1)!=j and j not in ZR:ZR.add(j);q.append(('R',j))
    else:
      for i in adjR.get(x,[]):
        if pu.get(i,-1)==x and i not in ZL:ZL.add(i);q.append(('L',i))
  coverL=set(range(len(ea)))-ZL;coverR=ZR
  indepL=set(range(len(ea)))-coverL;indepR=set(range(len(eb)))-coverR
  print('cover',len(coverL)+len(coverR),'chosenEx',len(indepL)+len(indepR),'chosenL',len(indepL),'chosenR',len(indepR))
  if len(sys.argv)>5:
    sel=list(core)+[ea[i] for i in sorted(indepL)]+[eb[j] for j in sorted(indepR)]
    with open(sys.argv[5],'w') as f:
      f.write(f'# rebuild: python3 src/merge2.py {" ".join(sys.argv[1:6])} | exact bipartite merge alpha={len(sel)}\n')
      for x in sorted(sel):
        z=['0']*n
        for p in x:z[p]='1'
        f.write(''.join(z)+'\n')
  return 0
if __name__=='__main__':sys.exit(main())
