"""Numerical separation on integer shell counts at a codeword with one marked coordinate."""
from ambient import *
from ray import Direct,conic
from collections import defaultdict
import scipy.sparse as sp

def marked(m,base):
    b,n,q,d=m.spec
    N,Q=(b,2) if base==2 else (n,q)
    f=Q if Q<=3 else 3
    size=len(m.D)*f
    rr,cc,dd=[],[],[]
    for r,X,Y,i,j,k in m.items:
        p,u,v,h=X if base==2 else Y
        e=N-p-u-v-h
        def add(a,c,w):
            if w:
                rr.append((i*f+a)*size+j*f+c)
                cc.append(r)
                dd.append(w)
        add(0,0,e*(Q-1))
        add(1,0,u)
        add(0,1,v)
        add(1,1,p)
        if Q>2:
            add(2,0,u*(Q-2))
            add(0,2,v*(Q-2))
            add(2,2,p*(Q-2)+h*(Q-3))
            add(1,2,h)
            add(2,1,h)
    return sp.csr_matrix((dd,(rr,cc)),shape=(size**2,len(m.T)))

class Mark(Direct):
    def blocks(self):
        super().blocks()
        b,n,q,d=self.m.spec
        self.types=[(0,self.psd[0][2])]
        if n:self.types.append((q,marked(self.m,q)))
        if b:self.types.append((2,marked(self.m,2)))
    def separate_moments(self,x):
        for base,A in self.types:
            k=round(A.shape[0]**.5)
            H=(A @ x).reshape(k,k)
            H=H/H[0,0]
            mu=H[0]
            cov=H-np.outer(mu,mu)
            Y=short_vectors(cov)
            a=Y @ mu
            f=a-np.floor(a)
            violation=f*(1-f)-np.sum((Y @ cov)*Y,axis=1)
            num=0
            for it in np.argsort(-violation):
                if violation[it]<1.e-6 or num>=32:break
                v=Y[it].copy()
                if max(abs(v))>10000:continue
                v[0]-=int(np.floor(a[it]))
                if abs(v[0])>10**7:continue
                # h(h-1) = v^T H (v-e_0)
                W=np.outer(v,v)
                W[0]-=v
                line=A.T @ W.ravel()
                tag=['I',v.tolist()] if not base else ['M',base,v.tolist()]
                if str(tag) in self.used:continue
                row={int(i):int(line[i]) for i in np.flatnonzero(line)}
                self.m.extra.append((tag,row))
                self.add(tag,row)
                num+=1
            if num:print('added',base,num,violation.max(),flush=True)
    def integer(self,H,B):
        raise RuntimeError("use marked conic loop")
