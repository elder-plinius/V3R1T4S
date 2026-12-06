"""Certify a Gupta structure: mpmath (30 digits) gradient, Newton polish with the double Hessian until |g|_inf < 1e-10,
then the double-precision 3N x 3N Hessian (finite differences of the analytic gradient) must have exactly 6 modes with
|lambda| < 1e-6 and none below -1e-6. Usage: certify.py METAL file.xyz"""
import sys, numpy as np, mpmath as mp
sys.path.insert(0,__import__('os').path.dirname(__file__))
from cg import eg, PARAMS, relax
mp.mp.dps=30
def mp_eg(X,prm):
    A,xi,p,q=[mp.mpf(str(v)) for v in prm]; n=len(X)
    P=[[mp.mpf(repr(float(c))) if not isinstance(c,mp.mpf) else c for c in row] for row in X]
    rho=[mp.mpf(0)]*n; E=mp.mpf(0); R={}
    for i in range(n):
        for j in range(i+1,n):
            d=[P[i][k]-P[j][k] for k in range(3)]; r=mp.sqrt(d[0]**2+d[1]**2+d[2]**2)
            a=xi**2*mp.exp(-2*q*(r-1)); rep=A*mp.exp(-p*(r-1)); R[(i,j)]=(d,r,a,rep)
            rho[i]+=a; rho[j]+=a; E+=2*rep
    s=[mp.sqrt(x) for x in rho]; E-=sum(s)
    g=[[mp.mpf(0)]*3 for _ in range(n)]
    for (i,j),(d,r,a,rep) in R.items():
        f=(-2*p*rep+q*a*(1/s[i]+1/s[j]))/r
        for k in range(3): g[i][k]+=f*d[k]; g[j][k]-=f*d[k]
    return E,g,P
def hessian(x,prm,h=1e-5):
    x=x.ravel(); n=len(x); H=np.empty((n,n))
    for i in range(n):
        a=x.copy(); b=x.copy(); a[i]+=h; b[i]-=h
        H[i]=(eg(a,prm)[1]-eg(b,prm)[1])/(2*h)
    return (H+H.T)/2
def certify(m,X):
    prm=PARAMS[m]; E,X=relax(X,prm,gtol=1e-11)
    P=None
    for it in range(6):
        Em,g,P=mp_eg(X if P is None else P,prm)
        gn=max(abs(c) for row in g for c in row)
        if gn<mp.mpf('1e-10'): break
        H=hessian(np.array([[float(c) for c in row] for row in P]),prm)
        w,V=np.linalg.eigh(H); gv=np.array([[float(c) for c in row] for row in g]).ravel()
        keep=np.abs(w)>1e-6; step=V[:,keep]@((V[:,keep].T@gv)/w[keep])
        P=[[P[i][k]-mp.mpf(repr(float(step[3*i+k]))) for k in range(3)] for i in range(len(P))]
    Xd=np.array([[float(c) for c in row] for row in P]); w=np.linalg.eigvalsh(hessian(Xd,prm))
    nz=int((np.abs(w)<1e-6).sum()); neg=int((w<-1e-6).sum())
    if len(sys.argv)>3: open(sys.argv[3],'w').write(''.join('%s %s %s\n'%tuple(mp.nstr(c,25,strip_zeros=False) for c in row) for row in P))
    return {'E_mp':mp.nstr(Em,20),'grad_inf':mp.nstr(gn,5),'zero_modes':nz,'negative':neg,'lowest_nonzero':float(np.sort(np.abs(w))[6]),
            'certified':bool(gn<mp.mpf('1e-10') and nz==6 and neg==0)}
if __name__=='__main__':
    import json; print(json.dumps(certify(sys.argv[1],np.loadtxt(sys.argv[2]))))
