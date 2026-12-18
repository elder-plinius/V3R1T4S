"""Write an explicit basis of an MRD space, then the individual added matrices."""
import sys, lzma
from pathlib import Path
here=Path(__file__).resolve().parent
def field(q):
    if q==4:
        return int.__xor__,lambda x,y:1+(x+y-2)%3 if x and y else 0
    if q==8:
        def mul(a,b):
            c=0
            while b:
                if b&1:c^=a
                a=2*a^(11 if a&4 else 0);b>>=1
            return c
        add=lambda a,b:a^b
    elif q==9:
        mul=lambda a,b:(a%3*b%3+2*(a//3)*(b//3))%3+3*((a%3*(b//3)+b%3*(a//3))%3)
        add=lambda a,b:(a%3+b%3)%3+3*((a//3+b//3)%3)
    else:
        add=lambda a,b:(a+b)%q
        mul=lambda a,b:a*b%q
    return add,mul
def vec(x,m,q):return [(x//q**i)%q for i in range(m)]
def graph(q,n,d,k):
    m=n-k;t=k+1-d//2;order=q**m-1
    add,mul=field(q)
    for f in range(1,order+1):
        a=vec(f,m,q)
        if not a[0]:continue
        v=vec(1,m,q);seen=set();seq=[]
        while tuple(v) not in seen:
            seen.add(tuple(v));seq.append(v)
            v=[add(i,mul(j,v[-1])) for i,j in zip([0]+v[:-1],a)]
        if len(seq)==order:break
    else:raise ValueError('no primitive polynomial')
    print(f)
    for j in range(t):
        for h in range(m):
            emit([seq[(h+i*q**j)%order] for i in range(k)])
def emit(mat):
    print(*(''.join(map(str,x)) for x in mat))
def expand_forms(q):
    add,mul=field(q);neg=[next(v for v in range(q) if not add(v,t)) for t in range(q)]
    S=q**5
    V=[vec(i,5,q) for i in range(S)]
    def lift(i,j,a,b):
        v=[0]*5;v[i]=a;v[j]=b;return v
    with lzma.open(here.parent/'codes'/f'forms{q}.xz','rt') as src:
        for row in src:
            a,b,c,d,f=map(int,row.split())
            assert 0<a<S and 0<b<S and 0<c<S and 0<d<S and 0<=f<q**4
            C,D=V[c],V[d];i=C.index(1);j=D.index(1)
            assert i<j and not C[j] and not D[i]
            x,y,z,w=vec(f,4,q)
            M=[V[a]+lift(i,j,x,y),V[b]+lift(i,j,z,w)]
            for h in range(5):
                if h==i or h==j:continue
                v=lift(i,j,neg[C[h]],neg[D[h]]);v[h]=1
                M.append([0]*5+v)
            emit(M)
if __name__=='__main__':
    q,n,d,k=map(int,sys.argv[1:5])
    graph(q,n,d,k)
    if len(sys.argv)>5:
        for l in Path(sys.argv[5]).read_text().splitlines():
            emit([vec(int(x),n,q) for x in l.split()])
    elif k==5 and q>2:expand_forms(q)
