"""Check every clause and independently expand a SAT assignment into a grid."""
import sys
from pathlib import Path
import itertools,struct,json
from collections import Counter
M,tag,log=sys.argv[1:];base=Path('proof')/M
s=Path(log).read_text().splitlines()
assert 's SATISFIABLE' in s
vs=[int(x) for line in s if line.startswith('v ') for x in line.split()[1:] if x!='0']
lits=set(vs)
f=(base/(tag+'.cnf')).open()
if tag.startswith('tree-'):tag=tag[5:]
p,cnf,n,m=f.readline().split()
assert p=='p' and cnf=='cnf'
assert len(lits)==len(vs)==int(n) and {abs(x) for x in lits}==set(range(1,int(n)+1))
for i,line in enumerate(f):
 c=list(map(int,line.split()));assert c[-1]==0 and any(x in lits for x in c[:-1]),i
assert i+1==int(m)
def readboard():
 b=list(map(int,Path('candidates/half19.txt').read_text().split()))
 return [[x for x,a in enumerate(b) if a==c] for c in range(19)]
if M=='B':
 sys.path.insert(0,'proof/B')
 from color import cases
 offset=0;answers=[]
 for j,row in enumerate(cases(tag)):
  h=sorted(set(range(144))-set(itertools.chain(*row)))
  r=19-len(row)
  if offset+1 in lits:
   groups=[[] for t in range(r)]
   for a,x in enumerate(h):
    for c in range(r):
     y=offset+2+a*r+c
     if tag=='whole19' and x in readboard()[c]:y=-y
     if y in lits:groups[c].append(x)
   answers.append(row+groups);print('active',j)
  offset+=1+len(h)*r
 assert offset==int(n) and answers
else:
 r=19 if tag=='whole19' else 4
 groups=[]
 for c in range(r):
  g=[]
  for i in range(144):
   y=144*c+i+1
   if tag=='whole19' and i in readboard()[c]:y=-y
   if y in lits:g.append(i)
  groups.append(g)
 if tag=='whole19':answers=[groups]
 else:
  free=set(itertools.chain(*groups))
  answers=[]
  for j,line in enumerate((base/'slice.txt').read_text().splitlines()):
   p,mask_table=json.loads(line)
   if set(range(144))-set(itertools.chain(*p))==free:
    print('matched prefix',j);answers.append(p+groups)
assert answers
for q,row in enumerate(answers):
 assert sorted(itertools.chain(*row))==list(range(144)) and len(row)==19
 b=[-1]*144
 for c,g in enumerate(row):
  for x in g:b[x]=c
 out=base/(sys.argv[2]+'-'+str(q)+'.txt')
 out.write_text(''.join(' '.join(map(str,b[i:i+12]))+'\n' for i in range(0,144,12)))
 sys.path.insert(0,'.')
 from literal import check
 from lines import evaluate
 assert check(out.read_text(),12,19)[0]==evaluate(out.read_text(),12,19)==(0,0)
 print('checked',M,tag,n,'values',m,'clauses',out,sorted(Counter(b).values()))
