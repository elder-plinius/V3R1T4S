"""Break symmetry on selected coordinates, average the resulting quadratic cuts."""
from ambient import *
from dual import kraw
from itertools import chain
from math import gcd
from fractions import Fraction
from functools import reduce

@cache
def unary(n,q):
    return np.array([[kraw(n,q,i,k) for k in range(n+1)] for i in range(n+1)],np.int64)

@cache
def geom(b,n,q,x,y):
    factors=[(x,2),(b-x,2),(y,q),(n-y,q)]
    P=2**b*q**n
    W=reduce(np.kron,(unary(h,u) for h,u in factors))
    # rows = distance shells, cols = frequencies
    J=np.array([(i+j)*(n+1)+k+l for i,j,k,l in product(*(range(h+1) for h,u in factors))])
    G=np.kron(unary(b,2),unary(n,q))
    return P,W,J,G

def cuts(spec,g,M,x,y,seen,limit):
    b,n,q,d=spec
    P,W,J,G=geom(b,n,q,x,y)
    D=[i*(n+1)+j for i,j in distances(*spec)]
    L=G[:,D]
    beta=(L @ g)/G[:,0]
    beta[0]=0
    mu=W[:,0]*(M/P)
    A=W.astype(float)
    cov=(M/P**2)*((A*(W[:,0]*beta[J])) @ A.T)
    Y=short_vectors(cov)
    a=Y @ mu
    frac=a-np.floor(a)
    v=frac*(1-frac)-np.sum((Y @ cov)*Y,axis=1)
    nh=0
    for idx in np.argsort(-v):
        if v[idx]<1.e-7 or nh>=limit:break
        z=Y[idx]
        if max(abs(z))>10000:continue
        r=int(np.floor(a[idx]))
        tag=['S',x,y,r,z.tolist()]
        if str(tag) in seen:continue
        seen.add(str(tag))
        F=z @ W
        coeff=[0]*len(G)
        for j,p,w in zip(J,F,W[:,0]):
            coeff[j]+=int(w)*int(p)**2
        # P times the sum over centers, averaged over splits.
        # Multiply again by the number B of splits for integral coefficients.
        B=comb(b,x)*comb(n,y)
        assert all(B*h%int(den)==0 for den,h in zip(G[:,0],coeff))
        scalars=[B*h//int(den) for den,h in zip(G[:,0],coeff)]
        row=[M*sum(u*int(c) for u,c in zip(scalars,col)) for col in L.T]
        row[0]+=P*B*(P*r*(r+1)-(2*r+1)*M*int(F[0]))
        div=gcd(*row)
        if div:
            yield tag,[w//div for w in row]
            nh+=1

def search(t,M,mode=1):
    spec=decode(t)
    b,n,q,d=spec
    D=distances(*spec)
    L=[(list(tag),[M*x-h*(i==0) for i,x in enumerate(v)]) for tag,v,h in rows(*spec,M)]
    seen=set()
    splits=[(0,0)]
    if b>=2:splits.append((1,0))
    if n>=2:splits.append((0,1))
    if mode>=2:
        splits+=[(x,y) for x in range(b//2+1) for y in range(n//2+1)
                 if x+y>1 and (x+1)*(b-x+1)*(y+1)*(n-y+1)<=110]
    if mode==0:splits=splits[:1]
    for it in range(28):
        A=np.array([v for _,v in L],float)
        c=A[:,0,None]+(M-1)*A[:,1:]
        f=np.maximum(1,np.max(abs(c),axis=1))
        x=linprog([0.]*(len(D)-1)+[-1.],np.column_stack((-c/f[:,None],np.ones(len(c)))),
             np.zeros(len(c)),A_eq=[[1.]*(len(D)-1)+[0.]],b_eq=[1.],
             bounds=[(0,None)]*(len(D)-1)+[(None,None)],options=dict(dual_feasibility_tolerance=1.e-10,primal_feasibility_tolerance=1.e-10))
        if not x.success: return
        if x.fun>1.e-12:
            total=[0]*len(D)
            terms=[]
            for a,(tag,v) in zip(-x.ineqlin.marginals/f,L):
                w=round(float(a)*10**56)
                if w>0:
                    terms.append([w,tag])
                    for j,u in enumerate(v): total[j]+=w*u
            gap=-total[0]-(M-1)*max(total[1:])
            if gap>0:
                return dict(exclude=M,margin=gap,terms=terms)
        g=np.r_[1,(M-1)*x.x[:-1]]
        nh=len(L)
        for i,j in splits:
            L.extend(cuts(spec,g,M,i,j,seen,12))
            if len(L)>nh+8:break
        if len(L)==nh:break
