from pathlib import Path
from itertools import combinations, product
from collections import Counter
from math import isqrt
import re,json
def grid(s):return [int(v) for v in s.split()]
def group(a):
 return [frozenset(i for i,x in enumerate(a) if x==v) for v in sorted(set(a))]
def dom(c,n):
 for i in range(n*n):
  if not any(i//n==j//n or i%n==j%n or abs(i//n-j//n)==abs(i%n-j%n) for j in c):return False
 return True
def sym(i,t):
 r,c=divmod(i,13)
 if t>=4:r,c=c,r
 if t&2:r=12-r
 if t&1:c=12-c
 return 13*r+c
a=grid(Path('../../claim/board.txt').read_text())
classes=group(a)
assert len(a)==169 and len(classes)==22 and all(dom(c,13) for c in classes)
print('witness',Counter(map(len,classes)))
S={}
for section in Path('seven.html').read_text().split('<a name="Solution')[1:]:
 cells=re.findall(r'<td(?! class="n")[^>]*>([^<]*)',''.join(section.splitlines()[1:14]))
 assert len(cells)==169
 members=[i for i,c in enumerate(cells) if '&#9813;' in c]
 assert len(members)==7 and dom(members,13)
 for t in range(8):S[frozenset(sym(i,t) for i in members)]=int(section.split('"')[0])
print('oriented seven-sets',len(S),'reps',len(set(S.values())))
print('published subsets by class',[[S[s] for s in S if s<=c] for c in classes])
marks={0,1,12,16,22,25,40,84,118,143,156,167,168}
print('marked hits',Counter(len(s&marks) for s in S))
print('avoid corners and centre',sum(not s&{0,12,84,156,168} for s in S))
def compare(name,b):
 n=isqrt(len(b))
 assert n*n==len(b) and all(dom(c,n) for c in group(b))
 top=0
 # Even allowing multiple source labels to map to one target, at most
 # sum of the largest overlaps in each source row can remain unchanged.
 for rows,cols in product(combinations(range(13),n),repeat=2):
  z=[13*r+c for r in rows for c in cols]
  for t in range(8):
   pairs=Counter((u,a[sym(v,t)]) for u,v in zip(b,z))
   best=[0]*(1+max(b))
   for (u,v),nmatch in pairs.items():best[u]=max(best[u],nmatch)
   top=max(top,sum(best))
 print(name,n,'classes',len(group(b)),'matched at most',top,'changed at least',n*n-top)
for j in (1618,1615,1609):
 compare('PR'+str(j),grid(Path('grid%d.txt'%j).read_text()))
svg=list(map(int,re.findall(r'<text [^>]*>([0-9]+)</text>',Path('stack.svg').read_text())))
assert len(svg)==265
compare('Stackruns12',svg[121:])
compare('Stackruns11',svg[:121])
p=next(j['patch'] for j in json.load(open('pr1062-files.json')) if j['filename'].endswith('partition.txt'))
compare('PR1062',grid(' '.join(s[1:] for s in p.splitlines() if s.startswith('+'))))
