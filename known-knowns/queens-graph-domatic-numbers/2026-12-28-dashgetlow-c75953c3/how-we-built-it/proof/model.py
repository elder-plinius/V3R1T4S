import sys,json
from pathlib import Path
sys.path.insert(0,'.')
import lines,literal
alg,kind,log=sys.argv[1:]
p=Path('proof')/alg
model=Path(log).read_text()
assert 's SATISFIABLE' in model.splitlines()
v=[int(t) for l in model.splitlines() if l.startswith('v ') for t in l.split()[1:]]
assert v.pop()==0
def validate(path,a):
 with path.open() as f:
  _,_,n,m=next(f).split()
  assert sorted(map(abs,a))==list(range(1,int(n)+1))
  t=set(a)
  for j,l in enumerate(f,1):
   c=list(map(int,l.split()));assert c.pop()==0 and any(x in t for x in c)
  assert j==int(m)
 print(path,'checked',n,m)
validate(p/(kind+'.cnf'),v)
if kind.startswith('sat'):
 flip=set(json.loads((p/'flip.json').read_text()))
 v=[-x if abs(x) in flip else x for x in v]
 validate(p/(kind[3:]+'.cnf'),v)
truth=set(v)
board=[]
for a in range(169):
 if alg=='A':z=[c for c in range(21) if 1+169*((c-1)%21)+a in truth]
 elif alg=='B':z=[c for c in range(21) if a*21+1+c in truth]
 else:raise NotImplementedError
 assert len(z)==1;board.extend(z)
grid=''.join(' '.join(map(str,board[i:i+13]))+'\n' for i in range(0,169,13))
u,h=literal.check(grid,13,21);w=lines.evaluate(grid,13,21)
assert u==w==(0,0)
print('literal and lines',u,w,h)
(p/(kind+'-decoded.txt')).write_text(grid)
