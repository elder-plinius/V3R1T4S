"""Minimise the coherence of n lines in C^d, optionally invariant under a cyclic unitary group of order m.

A cyclic group of order m acts as diag(w^a_1..w^a_d), w=exp(2 pi i/m). The packing is a union of free orbits
(k representatives) and fixed lines, each supported on one eigenspace. Only representatives are optimised.
Smooth objective: (1/p) log sum exp(p |<x,gy>|^2), p rising, minimised with L-BFGS.
"""
import numpy as np, numba as nb
jit=nb.njit(nogil=True,fastmath=True,cache=True,error_model='numpy')

@jit
def fg(x,k,f,d,m,W,mask,p,g,s,U,nr):
    # x: (k+f, 2d) real; first k rows free orbits, then f fixed lines. returns F, max v, weighted mean v
    R=k+f
    for i in range(R):
        t=0.0
        for a in range(2*d):
            if mask[i,a%d]==0.0: x[i,a]=0.0
            t+=x[i,a]*x[i,a]
        t=np.sqrt(t); nr[i]=t
        for a in range(2*d): U[i,a]=x[i,a]/t; g[i,a]=0.0
    c=0; mx=0.0
    for i in range(R):
        for j in range(i,R):
            if i==j: g0=1; g1=(m//2)+1 if i<k else 1
            elif i<k and j<k: g0=0; g1=m
            else: g0=0; g1=1
            for h in range(g0,g1):
                sr=0.0; si=0.0
                for a in range(d):
                    wr=W[h,a,0]; wi=W[h,a,1]
                    cr=wr*U[j,a]-wi*U[j,a+d]; ci=wr*U[j,a+d]+wi*U[j,a]
                    sr+=U[i,a]*cr+U[i,a+d]*ci; si+=U[i,a]*ci-U[i,a+d]*cr
                s[c,0]=sr; s[c,1]=si; v=sr*sr+si*si; s[c,2]=v
                if v>mx: mx=v
                c+=1
    Z=0.0; mean=0.0
    for q in range(c):
        t=p*(s[q,2]-mx)
        e=np.exp(t) if t>-35.0 else 0.0
        s[q,3]=e; Z+=e; mean+=e*s[q,2]
    c=0
    for i in range(R):
        for j in range(i,R):
            if i==j: g0=1; g1=(m//2)+1 if i<k else 1
            elif i<k and j<k: g0=0; g1=m
            else: g0=0; g1=1
            for h in range(g0,g1):
                e=s[c,3]/Z
                if e>1e-14:
                    sr=2*e*s[c,0]; si=2*e*s[c,1]
                    for a in range(d):
                        wr=W[h,a,0]; wi=W[h,a,1]
                        cr=wr*U[j,a]-wi*U[j,a+d]; ci=wr*U[j,a+d]+wi*U[j,a]
                        g[i,a]+=sr*cr+si*ci; g[i,a+d]+=sr*ci-si*cr
                        tr=sr*U[i,a]-si*U[i,a+d]; ti=sr*U[i,a+d]+si*U[i,a]
                        g[j,a]+=wr*tr+wi*ti; g[j,a+d]+=wr*ti-wi*tr
                c+=1
    for i in range(R):
        t=0.0
        for a in range(2*d):
            if mask[i,a%d]==0.0: g[i,a]=0.0
            t+=g[i,a]*U[i,a]
        for a in range(2*d): g[i,a]=(g[i,a]-t*U[i,a])/nr[i]
    return mx+np.log(Z)/p, mx, mean/Z

@jit
def descend(x,k,f,d,m,W,mask,ps,its,bar2,kill_p):
    R=k+f; N=R*2*d; H=10
    npair=R*(R+1)//2*max(m,1)+5
    s=np.empty((npair,4)); U=np.empty((R,2*d)); nr=np.empty(R)
    g=np.empty((R,2*d)); gn=np.empty((R,2*d)); y=np.empty((R,2*d)); D=np.empty((R,2*d))
    S=np.empty((H,R,2*d)); Y=np.empty((H,R,2*d)); rho=np.empty(H); al=np.empty(H)
    mx=1.0
    for st in range(len(ps)):
        p=ps[st]; F,mx,mean=fg(x,k,f,d,m,W,mask,p,g,s,U,nr); cnt=0
        for i in range(R):
            for a in range(2*d): x[i,a]=U[i,a]
        F,mx,mean=fg(x,k,f,d,m,W,mask,p,g,s,U,nr)
        for it in range(its[st]):
            D[:]=-g
            nh=min(cnt,H)
            for q in range(cnt-1,cnt-nh-1,-1):
                h=q%H; al[h]=rho[h]*np.sum(S[h]*D); D-=al[h]*Y[h]
            if nh>0:
                h=(cnt-1)%H; D*=1.0/(rho[h]*np.sum(Y[h]*Y[h]))
            else: D*=min(0.1/np.sqrt(np.sum(g*g)+1e-300),1.0)
            for q in range(cnt-nh,cnt):
                h=q%H; b=rho[h]*np.sum(Y[h]*D); D+=(al[h]-b)*S[h]
            gd=np.sum(g*D)
            if gd>=0: cnt=0; D[:]=-g*0.01; gd=np.sum(g*D)
            if not (-gd>=1e-17): break
            t=1.0; ok=False
            for ls in range(25):
                y[:]=x+t*D
                Fn,mxn,mean_n=fg(y,k,f,d,m,W,mask,p,gn,s,U,nr)
                if Fn<=F+1e-4*t*gd: ok=True; break
                t*=0.4
            if not ok:
                if cnt==0: break
                cnt=0; continue
            h=cnt%H; S[h]=y-x; Y[h]=gn-g; sy=np.sum(S[h]*Y[h])
            dF=F-Fn
            x[:]=y; g[:]=gn; F=Fn; mx=mxn; mean=mean_n
            if sy>1e-22: rho[h]=1.0/sy; cnt+=1
            if dF<1e-15: break
        if p>=kill_p and mean>bar2: return mx,mean,st
    return mx,mean,len(ps)

@jit
def expand(x,k,f,d,m,W):
    X=np.empty((k*m+f,2*d)); c=0
    for i in range(k+f):
        for h in range(m if i<k else 1):
            for a in range(d):
                wr=W[h,a,0]; wi=W[h,a,1]
                X[c,a]=wr*x[i,a]-wi*x[i,a+d]; X[c,a+d]=wr*x[i,a+d]+wi*x[i,a]
            c+=1
    return X

@jit
def coh2(X,d):
    n=X.shape[0]; mx=0.0
    for i in range(n):
        for j in range(i):
            sr=0.0; si=0.0; ni=0.0; nj=0.0
            for a in range(d):
                sr+=X[i,a]*X[j,a]+X[i,a+d]*X[j,a+d]; si+=X[i,a]*X[j,a+d]-X[i,a+d]*X[j,a]
                ni+=X[i,a]**2+X[i,a+d]**2; nj+=X[j,a]**2+X[j,a+d]**2
            v=(sr*sr+si*si)/(ni*nj)
            if v>mx: mx=v
    return mx

@jit
def rand_setup(d,n,m):
    W=np.zeros((m,d,2)); w=np.zeros(d,np.int64)
    for a in range(1,d): w[a]=np.random.randint(0,m)
    if m>=d and np.random.random()<0.6:      # distinct weights
        q=np.random.permutation(m); 
        for a in range(d): w[a]=q[a]
    for h in range(m):
        for a in range(d):
            t=2*np.pi*((h*w[a])%m)/m; W[h,a,0]=np.cos(t); W[h,a,1]=np.sin(t)
    f0=n%m; nf=1
    if m>1: nf=1+max(0,(d-f0)//m)
    f=f0+m*np.random.randint(0,nf) if m>1 else 0
    if f>n: f=f0
    k=(n-f)//m
    mask=np.ones((k+f,d))
    for i in range(k,k+f):
        c=w[(i-k)%d] if f<=d and m>=d else w[np.random.randint(0,d)]
        for a in range(d): mask[i,a]=1.0 if w[a]==c else 0.0
    return W,w,k,f,mask

@jit
def batch(d,n,m,bar,count,seed,ps,its,slack,kill_p):
    """count random starts; returns best max-overlap found and its expanded packing"""
    np.random.seed(seed)
    best=9.0; Xb=np.zeros((n,2*d)); wb=np.zeros(d,np.int64); kb=0; vals=np.full(count,9.0)
    for c in range(count):
        W,w,k,f,mask=rand_setup(d,n,m)
        x=np.empty((k+f,2*d))
        for i in range(k+f):
            for a in range(2*d): x[i,a]=np.random.normal()
        mx,mean,st=descend(x,k,f,d,m,W,mask,ps,its,(bar*(1+slack))**2,kill_p)
        vals[c]=np.sqrt(mx)
        if mx<best and st==len(ps):
            best=mx; Xb=expand(x,k,f,d,m,W); wb=w; kb=k
    return np.sqrt(best),Xb,wb,kb,vals
