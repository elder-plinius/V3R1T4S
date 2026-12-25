"""Newton steps on the optimality conditions of: minimise t subject to |<x_i,x_j>|^2 = t on the active pairs, |x_i| = 1.
Quadratic convergence where linear programs and L-BFGS crawl."""
import numpy as np, numba as nb
jit=nb.njit(nogil=True,fastmath=True,cache=False,error_model='numpy')
@jit
def kkt(x,I,J,lam,mu,t):
    n,D=x.shape; d=D//2; N=n*D; q=len(I); K=np.zeros((N+1+q+n,N+1+q+n)); r=np.zeros(N+1+q+n); Sx=np.empty((n,D)); Tx=np.empty((n,D))
    for i in range(n):
        for a in range(d): Sx[i,a]=x[i,a+d]; Sx[i,a+d]=-x[i,a]; Tx[i,a]=-x[i,a+d]; Tx[i,a+d]=x[i,a]
    for c in range(q):
        i=I[c]; j=J[c]; sr=0.0; si=0.0; l=lam[c]
        for a in range(D): sr+=x[i,a]*x[j,a]; si+=x[i,a]*Sx[j,a]
        z=N+1+c
        for a in range(D):
            gi=2*(sr*x[j,a]+si*Sx[j,a]); gj=2*(sr*x[i,a]+si*Tx[i,a]); K[i*D+a,z]=gi; K[z,i*D+a]=gi; K[j*D+a,z]=gj; K[z,j*D+a]=gj; r[i*D+a]+=l*gi; r[j*D+a]+=l*gj
            for b in range(D):
                K[i*D+a,i*D+b]+=2*l*(x[j,a]*x[j,b]+Sx[j,a]*Sx[j,b]); K[j*D+a,j*D+b]+=2*l*(x[i,a]*x[i,b]+Tx[i,a]*Tx[i,b])
                v=2*l*(x[j,a]*x[i,b]+Sx[j,a]*Tx[i,b]); K[i*D+a,j*D+b]+=v; K[j*D+b,i*D+a]+=v
            v=2*l*sr; K[i*D+a,j*D+a]+=v; K[j*D+a,i*D+a]+=v
        for a in range(d):
            v=2*l*si; K[i*D+a,j*D+a+d]+=v; K[j*D+a+d,i*D+a]+=v; K[i*D+a+d,j*D+a]-=v; K[j*D+a,i*D+a+d]-=v
        K[N,z]=-1.0; K[z,N]=-1.0; r[z]=sr*sr+si*si-t; r[N]-=l
    r[N]+=1.0
    for i in range(n):
        z=N+1+q+i; s=0.0
        for a in range(D): K[i*D+a,z]=2*x[i,a]; K[z,i*D+a]=2*x[i,a]; K[i*D+a,i*D+a]+=2*mu[i]; r[i*D+a]+=2*mu[i]*x[i,a]; s+=x[i,a]**2
        r[z]=s-1
    return K,r
def gauge(x):
    n,D=x.shape; d=D//2; z=x[:,:d]+1j*x[:,d:]; B=[]
    for a in range(d):
        for b in range(a,d):
            for u in ((1j,) if a==b else (1,1j)):
                E=np.zeros((d,d),complex); E[a,b]=u; E[b,a]=-np.conj(u) if a!=b else u; w=z@E.T; B.append(np.hstack([w.real,w.imag]).ravel())
    for i in range(n): w=np.zeros((n,d),complex); w[i]=1j*z[i]; B.append(np.hstack([w.real,w.imag]).ravel())
    u,s,_=np.linalg.svd(np.array(B).T,full_matrices=False); return u[:,s>1e-9*s[0]]
def vals(x,I,J):
    d=x.shape[1]//2; z=x[:,:d]+1j*x[:,d:]; return abs((z[I].conj()*z[J]).sum(1))**2
def refine(x,p=2e5,it=25,tol=1e-13,lmin=1e-7):
    """returns (coherence, x, ok, smallest multiplier, active pairs, smallest reduced-Hessian eigenvalue)"""
    n,D=x.shape; x=x/np.linalg.norm(x,axis=1)[:,None]; IU,JU=np.triu_indices(n,1); v=vals(x,IU,JU); e=np.exp(p*(v-v.max())); lam=e/e.sum(); act=lam>lmin/len(lam); best=v.max(); ok=False
    for k in range(it):
        I,J=IU[act],JU[act]; l=lam[act]; v=vals(x,I,J); t=(l*v).sum()/l.sum()
        if k==0: mu=np.array([-(l[(I==i)|(J==i)]*v[(I==i)|(J==i)]).sum() for i in range(n)])
        K,r=kkt(x,I,J,l,mu,t); N=n*D; Q=gauge(x); K[:N,:N]+=Q@Q.T
        try: s=np.linalg.solve(K,-r)
        except np.linalg.LinAlgError: break
        dx=s[:N].reshape(n,D); st=np.abs(dx).max()
        a=min(1.,.05/st); x=x+a*dx; x/=np.linalg.norm(x,axis=1)[:,None]; l=l+a*s[N+1:N+1+len(l)]; mu=mu+a*s[N+1+len(l):]
        lam=np.zeros(len(lam)); lam[act]=l; w=vals(x,IU,JU); na=act.copy()
        if a==1.: na[act]=l>0; na|=(w>w[act].max()+1e-12) if act.any() else na
        ch=(na!=act).any(); act=na
        if act.sum()<5: break
        if st<tol and not ch: ok=True; break
        if not np.isfinite(x).all(): break
    c=np.sqrt(vals(x,IU,JU).max()) if np.isfinite(x).all() else 9.
    if not ok: return c,x,False,0.,int(act.sum()),0.
    # second-order check on the tangent space of the active constraints
    K,r=kkt(x,IU[act],JU[act],lam[act],mu,t); N=n*D; A=np.hstack([K[:N,N+1:]]).T; At=np.vstack([K[N+1:N+1+act.sum(),:N]-K[N+1,:N],K[N+1+act.sum():,:N],gauge(x).T]); _,sv,Vt=np.linalg.svd(At); Z=Vt[(sv>1e-9).sum():]
    h=np.linalg.eigvalsh(Z@K[:N,:N]@Z.T)[0] if len(Z) else 1.
    return c,x,True,float(lam[act].min()),int(act.sum()),float(h)
