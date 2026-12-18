"""Pure-code test. Puncture a single coordinate and then test the uncovered centers."""
from holeproof import *

def shortened(m):
    _,n,q,d=m.spec
    h=(d-2)//2
    k=n
    B=defaultdict(int)
    for r,_,X,i,j,t in m.items:
        a=(n-sum(X),)+X
        for pos,mult in enumerate(a):
            if mult:
                f=list(a)
                f[pos]-=1
                for (s,u,v),num in near(q,h,*f).items():
                    B[u*k+v,r]-=mult*num
    for X in patterns(n-1,q):
        i,j,z=side(X)
        for dist,mult in [(z,n-z),(z+1,z+1)]:
            if (0,dist) in m.ids:
                B[i*k+j,m.ids[0,dist]]+=mult*count(n-1,q,X)
    return B

class Both(Certify):
    def blocks(self):
        super().blocks()
        m=self.m
        b,n,q,d=m.spec
        if d%2:return
        data=shortened(m)
        a,b=zip(*data.keys())
        B=sp.csr_matrix((list(data.values()),(a,b)),shape=(n*n,self.size))
        self.psd.append(((0,-100,0),list(range(n)),B))

if __name__=='__main__':
    t,m,its,file=sys.argv[1:]
    r=conic(Both(t,int(m)),1)
    if r:
        print(t,r['exclude']-1,len(r['terms']),flush=True)
        Path(file).write_text(json.dumps({t:r})+'\n')
