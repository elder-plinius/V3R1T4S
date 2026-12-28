from pathlib import Path
import json,sys
# Complete the SAT phase using the geometric line sets themselves.
rows=[list(map(int,l.split())) for l in Path(sys.argv[1]).read_text().splitlines()]
which=int(sys.argv[2])
values=set()
for r,v in enumerate(rows):
 for c,label in enumerate(v):
  i=(label-which-1)%21
  values.add((13*r+c)*21+1+i)
  # dictionary order: a0..24, c0..12, d(-12)..12, r0..12
  for offset in (r+c,25+c,38+12+r-c,63+r):
   values.add(3550+76*i+offset)
root=Path('proof/B')
(root/'flip.json').write_text(json.dumps(sorted(values))+'\n')
with (root/'21.cnf').open() as f,(root/'sat21.cnf').open('x') as g:
 g.write(f.readline())
 for line in f:
  lits=[-x if abs(x) in values else x for x in map(int,line.split())]
  assert min(lits)<0
  g.write(' '.join(map(str,lits))+'\n')
