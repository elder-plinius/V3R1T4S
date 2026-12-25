"""Sequential LP on max |<x_i,x_j>|^2 with a trust region. import: polish(X) for complex n x d; cli: polish.py in.npy|in.txt d n out.txt"""
import numpy as np,sys,re
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def coh(X):
    X=X/np.linalg.norm(X,axis=1,keepdims=True); G=abs(X.conj()@X.T); np.fill_diagonal(G,0); return G.max()
def polish(X,iters=60,tr=1e-3,tol=1e-15,verbose=False,cut=None):
    X=X/np.linalg.norm(X,axis=1,keepdims=True); n,d=X.shape; I,J=np.triu_indices(n,1); cur=coh(X)**2; hist=0
    for it in range(iters):
        S=np.einsum('ij,ij->i',X[I].conj(),X[J]); v=abs(S)**2
        act=np.where(v>cur-max(8*tr,1e-9))[0]; i,j,s=I[act],J[act],S[act]; m=len(act)
        gi=2*s.conj()[:,None]*X[j]; gj=2*s[:,None]*X[i]      # dv = Re(conj(g) dx)
        gi=gi-np.real(np.sum(gi*X[i].conj(),1))[:,None]*X[i]; gj=gj-np.real(np.sum(gj*X[j].conj(),1))[:,None]*X[j]
        r=np.repeat(np.arange(m),2*d); c=np.arange(d)
        rows=np.concatenate([r,r,np.arange(m)]); 
        cols=np.concatenate([(i[:,None]*2*d+np.arange(2*d)).ravel(),(j[:,None]*2*d+np.arange(2*d)).ravel(),np.full(m,2*d*n)])
        dat=np.concatenate([np.hstack([gi.real,gi.imag]).ravel()*tr,np.hstack([gj.real,gj.imag]).ravel()*tr,-np.ones(m)*tr])
        A=csr_matrix((dat/tr,(rows,cols)),shape=(m,2*d*n+1))
        res=linprog(np.r_[np.zeros(2*d*n),1.],A_ub=A,b_ub=(cur-v[act])/tr,bounds=[(-1,1)]*(2*d*n)+[(None,0)],method='highs-ipm' if m>1500 else 'highs')
        if res.x is None: tr*=.3; continue
        D=res.x[:-1].reshape(n,2*d)*tr; Y=X+D[:,:d]+1j*D[:,d:]; Y/=np.linalg.norm(Y,axis=1,keepdims=True); new=coh(Y)**2; pred=-res.x[-1]*tr
        if verbose: print(it,'%.14f'%np.sqrt(cur),'pred %.1e'%pred,'got %.1e'%(cur-new),'tr %.0e'%tr,'act',m,flush=True)
        if new<cur-0.1*pred and new<cur: X=Y; tr*=1.5 if cur-new>0.6*pred else 1; cur=new
        else: tr*=0.3
        if pred<tol or tr<1e-14: break
    return X
def load(p,d,n):
    if p.endswith('.npy'): a=np.load(p); return a[:,:d]+1j*a[:,d:]
    a=np.array(open(p).read().split(),float); return a[:d*n].reshape(n,d)+1j*a[d*n:].reshape(n,d)
def save(p,X):
    X=X/np.linalg.norm(X,axis=1,keepdims=True); open(p,'w',newline='\n').write('\n'.join('%.17g'%t for t in np.r_[X.real.ravel(),X.imag.ravel()])+'\n')
if __name__=='__main__':
    d,n=int(sys.argv[2]),int(sys.argv[3]); X=load(sys.argv[1],d,n); a=coh(X); Y=polish(X,verbose='-v' in sys.argv); save(sys.argv[4],Y); print(d,n,'%.12f -> %.12f'%(a,coh(Y)))
