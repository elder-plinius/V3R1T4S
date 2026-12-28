import sys,re,itertools
from pathlib import Path
def parse(s,n,k):
 rows=s.splitlines()
 if len(rows)!=n or any(len(r.split())!=n for r in rows):raise ValueError('shape')
 if any(not re.fullmatch(r'0|[1-9][0-9]*',t) for t in s.split()):raise ValueError('decimal')
 b=list(map(int,s.split()))
 if set(b)!=set(range(k)):raise ValueError('labels')
 return b
def attack(a,b,n):
 x,y=divmod(a,n); i,j=divmod(b,n)
 return a!=b and (x==i or y==j or abs(x-i)==abs(y-j))
def team(a,n):
 return (sum(attack(i,j,n) for i,j in itertools.combinations(a,2)),sum(i not in a and not any(attack(i,j,n) for j in a) for i in range(n*n)))
def check(s,n,k):
 b=parse(s,n,k)
 groups=[[i for i,x in enumerate(b) if x==c] for c in range(k)]
 return tuple(map(sum,zip(*(team(a,n) for a in groups)))),sorted(map(len,groups))
if __name__=='__main__':
 n,k=map(int,sys.argv[1:3]);v,h=check(Path(sys.argv[3]).read_text(),n,k)
 print('attacking pairs, missed exterior demands',v,'sizes',h)
 sys.exit(int(v!=(0,0)))
