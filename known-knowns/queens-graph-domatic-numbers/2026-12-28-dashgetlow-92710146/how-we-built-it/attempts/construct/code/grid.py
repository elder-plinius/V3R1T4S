import sys,collections
def direct(g,k):
 n=len(g)
 if not n or any(len(row)!=n for row in g) or set(sum(g,[]))!=set(range(k)):return False
 for i in range(n):
  for j in range(n):
   if len({a for r,row in enumerate(g) for c,a in enumerate(row) if r==i or c==j or abs(r-i)==abs(c-j)})!=k:return False
 return True
def rays(b,k):
 n=len(b)
 seen=[set() for a in range(k)]
 for y,row in enumerate(b):
  if len(row)!=n:return False
  for x,t in enumerate(row):
   if not 0<=t<k:return False
   for u,v in [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]:
    a,b1=x,y
    while 0<=a<n and 0<=b1<n:
     seen[t].add((a,b1));a+=u;b1+=v
 return n>0 and all(len(s)==n*n for s in seen)
if __name__=='__main__':
 for f in direct,rays:
  assert f([[0]],1) and f([[0,1],[2,3]],4) and f([[j]*4 for j in range(4)],4)
  assert not f([[0,1,1],[1,1,1],[1,1,1]],2) and not f([[0],[0,1]],2) and not f([[0]],2)
  print(f.__name__,'self, attacking, uncovered, shape, missing controls PASS')
  grid=[list(map(int,l.split())) for l in open(sys.argv[1])]
  k=int(sys.argv[2])
  assert len(grid)==13 and f(grid,k)
  print(f.__name__,k,'labels',169*k,'demands, deficits 0. sizes',sorted(collections.Counter(sum(grid,[])).values()))
