import sys,itertools as it,hashlib
def score(a,n,k,q):
 assert len(a)==n and all(len(r)==k and all(0<=x<q for x in r) for r in a)
 c=list(zip(*a));return sum(q**3-len(set(zip(*t))) for t in it.combinations(c,3))
if __name__=='__main__':
 p=list(it.product(range(2),repeat=3));assert score(p,8,3,2)==0 and score(p[:-1],7,3,2)==1
 print('cube pass, incomplete cube rejected')
 if len(sys.argv)>1:
  f=sys.argv[1];print(f,hashlib.sha256(open(f,'rb').read()).hexdigest(),score([list(map(int,r.split())) for r in open(f)],*map(int,sys.argv[2:])))
