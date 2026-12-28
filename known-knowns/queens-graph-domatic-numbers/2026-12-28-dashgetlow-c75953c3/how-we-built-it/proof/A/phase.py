"""Choose signs, without changing any constraints, for a SAT control."""
import sys,json
from pathlib import Path
K=21
colors=list(map(int,Path(sys.argv[1]).read_text().split()))
c0=int(sys.argv[2])
colors=[c0 if c==0 else 0 if c==c0 else c for c in colors]
inv={1+169*((c+K-1)%K)+a for a,c in enumerate(colors)}
assert len(inv)==169
p=Path('proof/A')
known={i:i in inv for i in range(1,169*K+1)}
with (p/'21.cnf').open() as f:
 n=int(next(f).split()[2])
 for line in f:
  v=list(map(int,line.split()))[:-1]
  if any(known.get(abs(l))==(l>0) for l in v):continue
  un=[l for l in v if abs(l) not in known]
  assert len(un)==1
  known[abs(un[0])]=un[0]>0
assert len(known)==n
inv={i for i in known if known[i]}
with (p/'21.cnf').open() as f,(p/'sat21.cnf').open('x') as g:
 g.write(next(f))
 for line in f:
  v=list(map(int,line.split()))[:-1]
  print(*(-l if abs(l) in inv else l for l in v),0,file=g)
(p/'flip.json').write_text(json.dumps(sorted(inv))+'\n')
