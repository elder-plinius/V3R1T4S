"""Specialize A with the weak color lemma. See the proof notes."""
import sys
from pathlib import Path
k=int(sys.argv[1]);assert k in [21,22]
p=Path('proof/A')
# The last column counter has cap+1 outputs. Select its >=8 wire.
with (p/f'{k}.cnf').open() as f,(p/f'shade{k}.cnf').open('x') as out:
 _,_,n,m=next(f).split()
 print('p cnf',n,int(m)+84,file=out)
 for line in f:out.write(line)
 ge8=int(n)-(174//k+1)+8
 for odd in range(1,169,2):print(ge8,-(169*(k-1)+1+odd),0,file=out)
 print('A',k,ge8,n,int(m)+84)
