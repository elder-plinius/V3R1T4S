import sys
def evaluate(grid,n,k):
 rows=grid.splitlines()
 assert len(rows)==n
 seen=set(); lines=[{} for _ in range(4)]; bad=0;miss=0
 def keys(r,c):return r,c,r+c,r-c
 for r,row in enumerate(rows):
  a=row.split();assert len(a)==n
  for c,t in enumerate(a):
   z=int(t);assert str(z)==t and 0<=z<k;seen.add(z)
   for d,x in zip(lines,keys(r,c)):
    bucket=d.setdefault(x,[0]*k);bad+=bucket[z];bucket[z]+=1
 assert len(seen)==k
 for i in range(n):
  for j in range(n):
   count=[d[x] for d,x in zip(lines,keys(i,j))]
   miss+=sum(not any(s) for s in zip(*count))
 return bad,miss
if __name__=='__main__':
 n,k=map(int,sys.argv[1:3]);result=evaluate(open(sys.argv[3]).read(),n,k);print('line duplicates, absent colors',result)
 if any(result):sys.exit(1)
