from field import Field, digits, base
import sys, lzma
class Space:
    def __init__(self,q,n):self.add,self.mul=base(q)
    def plus(self,x,y):return x^y
    def times(self,c,x):return sum(self.mul(c,x//4**i%4)*4**i for i in range(5))
from bisect import bisect_right
import lzma
def load(k):
    n=k+5;V=Space(4,5);q=4;H=4**5
    name='cover4' if k==4 else 'plane4'
    with lzma.open(sys.argv[1],'rt') as f:
        fpoly=int(next(f));rows=[next(f).split() for i in range((k-1)*5)]
        M=Field(q,5,fpoly)
        skip=[]
        if k==3:
            removed,count=map(int,next(f).split())
            for _ in range(removed):
                a,b=map(int,next(f).split());skip.append(a+H*b)
            skip.sort()
            more=f.read().splitlines();assert len(more)==count
        else:
            L=[list(map(int,next(f).split())) for j in range(21*17)]
            F=Field(q,3,int(next(f)))
            charts=[list(map(int,next(f).split())) for j in range(21)]
            assignments=[list(map(int,s.split())) for s in f]
            assert len(assignments)==5797
            count=len(assignments)*17*64+1
    kept=H**(k-1)-len(skip)
    def line(M):return ' '.join(''.join(map(str,digits(x,q,n))) for x in M)
    def get(i):
        assert 0<=i<kept+count
        if i<kept:
            lo,hi=i,i+len(skip)
            while lo<hi:
                t=(lo+hi)//2
                if t-bisect_right(skip,t)<i:lo=t+1
                else:hi=t
            return line(M.graph(k,k-1,lo))
        i-=kept
        if k==3:return more[i]
        if i==count-1:return line([q**j for j in range(4,8)])
        t,x=divmod(i,64);m,j=divmod(t,17)
        c,z,w,s=assignments[m]
        A,B=L[17*c+j];a,b,*W=charts[c]
        def lift(u):
            v=0
            for e,d in zip(W,digits(u,q,3)):v=V.plus(v,V.times(d,e))
            return v
        return line([A+256*lift(x),B+256*lift(F.add(s,F.mul(q,x))),
                     256*V.plus(a,lift(z)),256*V.plus(b,lift(w))])
    return get,kept,count
if __name__=='__main__':
    get,a,b=load(4)
    for s in sys.argv[2:]:print(get(int(s)))
