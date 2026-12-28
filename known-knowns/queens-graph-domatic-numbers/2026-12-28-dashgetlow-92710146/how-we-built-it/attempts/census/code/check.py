from pathlib import Path
from math import comb
from collections import Counter
A=Path('data/suffix.bin').read_bytes()
assert A==Path('data/pivot-13-7.bin').read_bytes()
marks={84,25,1,143,167,0,168,156,12,16,40,118,22}
teams=[frozenset(A[i:i+7]) for i in range(0,len(A),7)]
assert len(set(teams))==288
def good(t):
 def lines(v):
  i,j=divmod(v,13);return {(0,i),(1,j),(2,i+j),(3,i-j)}
 used=set().union(*(lines(v) for v in t))
 return all(lines(v)&used for v in range(169))
for t in teams:
 assert len(t)==7 and max(t)<169 and good(t) and not any(good(t-{x}) for x in t)
 assert marks&t
print('prefixes expected',comb(167,5),'teams',len(teams),'marks',len(marks),sorted(marks),'hits',Counter(len(t&marks) for t in teams))
g=list(map(int,Path('board.txt').read_text().split()))
assert len(g)==169 and set(g)==set(range(22))
classes=[{i for i,x in enumerate(g) if x==a} for a in range(22)]
assert all(good(t) and (len(t)>=8 or t in teams) for t in classes)
print('board',Counter(map(len,classes)),'seven indices',[teams.index(t) for t in classes if len(t)==7])
print('required',8*23-169,'marks at most',len(marks),'upper',(169+len(marks))//8)
assert 8*23>169+len(marks)
print('PASS')
