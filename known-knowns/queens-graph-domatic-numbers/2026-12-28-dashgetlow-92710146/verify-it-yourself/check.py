"""Verify both directions from board geometry. Run with Python 3.9+ and a C++17 compiler."""
from pathlib import Path
import csv,hashlib
import subprocess as sp, tempfile, sys, itertools, collections, os
here=Path(__file__).resolve().parent
def require(x,msg):
 if not x: raise ValueError(msg)
def lines(x):
 r,c=divmod(x,13)
 return ((0,r),(1,c),(2,r+c),(3,r-c))
hits=[set(lines(i)) for i in range(169)]
def dominates(t):
 used=set.union(*(hits[i] for i in t))
 return all(u & used for u in hits)
def board(p):
 grid=[list(map(int,row.split())) for row in p.read_text(encoding='ascii').splitlines()]
 require(len(grid)==13 and all(len(row)==13 for row in grid),'shape')
 v=sum(grid,[])
 require(set(v)==set(range(22)),'label set')
 teams=[tuple(i for i,c in enumerate(v) if c==a) for a in range(22)]
 require(all(dominates(t) for t in teams),'missed square')
 print('Covered',len(v)*len(teams),'square-label pairs. Team sizes and counts',sorted(collections.Counter(map(len,teams)).items()))
 return teams
def check(p):
 teams=board(p)
 # Several choices of the centre give valid partitions. Also verify the exact submitted object.
 with (here.parent/'INDEX.csv').open(newline='') as f:
  record,=list(csv.DictReader(f))
 require(record['file']=='object/board.txt' and hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],'valid partition but different from indexed witness')
 with tempfile.TemporaryDirectory() as tmp:
  exe=str(Path(tmp)/'census')
  sp.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(here/'majority.cpp'),'-o',exe],check=True)
  raw=sp.check_output([exe,'13','7'],text=True)
 small=[tuple(map(int,s.split())) for s in raw.splitlines()]
 require(len(small)==len(set(small))==288,'unexpected enumeration')
 M={0,1,12,16,22,25,40,84,118,143,156,167,168}
 for t in small:
  require(len(set(t))==len(t)==7 and 0<=min(t)<=max(t)<169,'smaller solution or malformed output')
  require(dominates(t) and all(not dominates(s) for s in itertools.combinations(t,6)),'invalid minimum team')
  require(M.intersection(t),'unmarked seven')
 require(all(len(t)>=8 or t in small for t in teams),'census disagrees with grid')
 upper=(169+len(M))//8
 require(upper==len(teams),'gap')
 print('Dominating sevens',len(small),'marks',len(M),'upper',upper,'attained',len(teams))
if __name__=='__main__':
 try:check(Path(sys.argv[1]))
 except Exception as e:
  print(e,file=sys.stderr)
  sys.exit(1)
