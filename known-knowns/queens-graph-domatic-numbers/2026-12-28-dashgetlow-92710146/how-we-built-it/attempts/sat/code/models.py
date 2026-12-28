from pathlib import Path
import sys
P=Path(sys.argv[1] if len(sys.argv)>1 else 'proof')
g=[int(x) for x in Path('board.txt').read_text().split()]
for a in ('A','B'):
 log=(Path('jobs/audit-solve'+a+'22.out') if len(sys.argv)==1 else P/(a+'22.out')).read_text().splitlines()
 assert 's SATISFIABLE' in log
 s={int(x) for l in log if l.startswith('v ') for x in l.split()[1:] if int(x)}
 with (P/(a+'22.cnf')).open() as f:
  _,_,n,m=next(f).split()
  assert len(s)==int(n) and {abs(x) for x in s}==set(range(1,int(n)+1))
  count=0
  for line in f:
   t=list(map(int,line.split()))
   assert t[-1]==0 and any(x in s for x in t[:-1])
   count+=1
  assert count==int(m)
 for i,y in enumerate(g):
  if a=='A':
   found=[j for j in range(22) if ((22*i+j+1 in s) != (j==y))]
   assert found==[y]
  else:
   v=sum(1<<j for j in range(5) if i*5+j+1 in s)
   assert (v^y)==y
 print(a,n,'variables',count,'clauses checked, model equals exact 22 board')
