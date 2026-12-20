"""Parents from Frank-Kasper phase carves only (A15, sigma, Z=Zr4Al3, C15, C14): bulk lattice scale from a 1-D energy
minimisation, centres = random point / Wyckoff sites, ellipsoid or plane-faceted shapes, N atoms, L-BFGS. Keeps the best
K distinct per N and phase. usage: carve.py N tries K outdir seed"""
import sys, os, itertools, numpy as np
RUN=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..')); sys.path.insert(0,RUN+'/lib'); import dz
from scipy.optimize import minimize_scalar
def sg(L): return np.array(L,float)%1
def sigma():
    x=[(0,0,0),(.5,.5,.5)]
    def f(u,v=None):
        return [(u,u,0),(-u,-u,0),(.5-u,.5+u,.5),(.5+u,.5-u,.5)]
    x+=f(.3986)
    for a,b in ((.4635,.1313),(.7393,.0661)):
        x+=[(a,b,0),(-a,-b,0),(b,a,0),(-b,-a,0),(.5-b,.5+a,.5),(.5+b,.5-a,.5),(.5-a,.5+b,.5),(.5+a,.5-b,.5)]
    u,z=.1826,.2520
    x+=[(u,u,z),(-u,-u,z),(u,u,-z),(-u,-u,-z),(.5-u,.5+u,.5+z),(.5+u,.5-u,.5+z),(.5-u,.5+u,.5-z),(.5+u,.5-u,.5-z)]
    return np.diag([8.7966,8.7966,4.5582]),sg(x)
def hexa(a,c): return np.array([[a,0,0],[-a/2,a*3**.5/2,0],[0,0,c]])
def c14():
    z,x=.062,.830
    p=[(1/3,2/3,z),(2/3,1/3,z+.5),(2/3,1/3,-z),(1/3,2/3,.5-z),(0,0,0),(0,0,.5)]
    p+=[(x,2*x,.25),(-2*x,-x,.25),(x,-x,.25),(-x,-2*x,.75),(2*x,x,.75),(-x,x,.75)]
    return hexa(1,1.633),sg(p)
def c15():
    f=[(0,0,0),(0,.5,.5),(.5,0,.5),(.5,.5,0)]; p=[(.125,.125,.125),(.875,.875,.875)]+[(.5,.5,.5),(.5,.25,.25),(.25,.5,.25),(.25,.25,.5)]
    return np.eye(3),sg([np.add(a,b) for a in p for b in f])
P={'A15':(np.eye(3),sg([(0,0,0),(.5,.5,.5),(.25,0,.5),(.75,0,.5),(.5,.25,0),(.5,.75,0),(0,.5,.25),(0,.5,.75)])),
 'sigma':sigma(),'Z':(hexa(5.433,5.39),sg([(1/3,2/3,.5),(2/3,1/3,.5),(0,0,.25),(0,0,.75),(.5,0,0),(0,.5,0),(.5,.5,0)])),'C15':c15(),'C14':c14()}
def ebulk(cell,fr,s):
    A=cell*s; R=A[0:3]; n=[int(np.ceil(1.94/np.linalg.norm(v)*1.3))+1 for v in A]
    T=np.array(list(itertools.product(*[range(-k,k+1) for k in n]))) @ A; X=fr @ A; e=0
    for i in range(len(X)):
        r=np.linalg.norm((X[None]+T[:,None]-X[i]).reshape(-1,3),axis=1); r=r[(r>1e-6)&(r<1.94)]
        if len(r)==0 : continue
        if r.min()<.7: return 1e3
        e+=.5*sum(dz.pair(q) for q in r)
    return e/len(X)
S={}
for k,(c,f) in P.items():
    v=abs(np.linalg.det(c))/len(f); s0=(0.83/v)**(1/3); g=[(ebulk(c,f,s0*t),t) for t in np.linspace(.85,1.2,36)]; e,t=min(g)
    r=minimize_scalar(lambda q:ebulk(c,f,s0*q),bounds=(t-.01,t+.01),method='bounded'); S[k]=s0*r.x
    if __name__=='__main__' and sys.argv[1]=='bulk': print(k,len(f),'E/atom %.5f vol/atom %.5f'%(r.fun,v*S[k]**3))
if __name__=='__main__' and sys.argv[1]!='bulk':
    N,tries,K,od,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); rng=np.random.default_rng(seed+N); os.makedirs(od,exist_ok=True)
    for k,(c,f) in P.items():
        A=c*S[k]; m=[int(np.ceil(5.5/np.linalg.norm(v)*1.3))+1 for v in A]; T=np.array(list(itertools.product(*[range(-q,q+1) for q in m]))); B=((f[None]+T[:,None]).reshape(-1,3)) @ A; out=[]
        for t in range(tries if k in('A15','sigma','Z') else tries//3):
            c0=(f[rng.integers(len(f))] if rng.random()<.6 else rng.random(3)) @ A; Y=B-c0
            if rng.random()<.6:
                M=np.diag(np.exp(rng.normal(scale=.12,size=3))); q=np.linalg.norm(Y @ M,axis=1)
            else:
                n=rng.normal(size=(rng.integers(6,16),3)); n/=np.linalg.norm(n,axis=1)[:,None]; n=np.vstack([n,-n]); q=np.maximum((Y @ n.T).max(1),.9*np.linalg.norm(Y,axis=1))
            X=Y[np.argsort(q)[:N]]; e,X=dz.relax(X,gtol=1e-4,maxiter=800); out.append((e,X))
        out.sort(key=lambda z:z[0]); kept=[]
        for e,X in out:
            if all(abs(e-g)>1e-3 for g in kept): dz.write_points(f'{od}/{N}_{k}_{len(kept)}',X,e,'carve '+k); kept.append(e)
            if len(kept)==K: break
        print(N,k,' '.join('%.4f'%e for e in kept),flush=True)
