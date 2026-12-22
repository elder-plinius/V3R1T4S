"""Rigid overlap of two clusters: every congruent atom triple of B seeds a superposition of a central triple of A, then
nearest-neighbour Kabsch steps; one-to-one matches within 0.30. Best count found (a lower bound). numpy, scipy.
usage: align_objects.py A B [n_triples]"""
import sys, numpy as np
from scipy.spatial import cKDTree
def read(f):
    L=open(f).read().split('\n'); n=int(L[0].split()[0]); return np.array([[float(t) for t in l.split()[1:4]] for l in L[2:2+n]])
def kabsch(P,Q,refl):
    pc,qc=P.mean(0),Q.mean(0); U,_,V=np.linalg.svd((P-pc).T @ (Q-qc)); s=np.sign(np.linalg.det(V.T @ U.T))*refl
    return V.T @ np.diag([1,1,s]) @ U.T, pc, qc
def overlap(A,B,nt=3,tol=.3):
    if len(A)>len(B): A,B=B,A
    A=A-A.mean(0); B=B-B.mean(0); T=cKDTree(B); DB=np.linalg.norm(B[:,None]-B[None],axis=2); best=(0,0.); order=np.argsort((A**2).sum(1))
    for i0 in order[:nt]:
        d=np.linalg.norm(A-A[i0],axis=1); o=[int(k) for k in np.argsort(abs(d-2.6)) if k!=i0]; i1=o[0]
        i2=[k for k in o[1:] if abs(np.dot(A[k]-A[i0],A[i1]-A[i0]))/(d[k]*d[i1])<.5][0]; d12=np.linalg.norm(A[i1]-A[i2])
        for b0 in range(len(B)):
            J=np.nonzero(abs(DB[b0]-d[i1])<.12)[0]; K=np.nonzero(abs(DB[b0]-d[i2])<.12)[0]
            for j in J:
                for k in K[abs(DB[j][K]-d12)<.12]:
                    for refl in (1,-1):
                        R,p,q=kabsch(A[[i0,i1,i2]],B[[b0,j,k]],refl); Y=(A-p) @ R.T+q; e,m=T.query(Y); w=e<.4
                        if w.sum()<40: continue
                        for it in range(8):
                            R,p,q=kabsch(Y[w],B[m[w]],1); Y=(Y-p) @ R.T+q; e,m=T.query(Y); w=e<tol
                            if w.sum()<20: break
                        c=len(set(m[w].tolist()))
                        if c>best[0]: best=(c,float(e[w].max()))
    return best
if __name__=='__main__':
    A,B=read(sys.argv[1]),read(sys.argv[2]); r=overlap(A,B,int(sys.argv[3]) if len(sys.argv)>3 else 3)
    print(f'{sys.argv[1].split("/")[-1]} vs {sys.argv[2].split("/")[-1]}: {r[0]} of {min(len(A),len(B))} atoms within 0.30, max {r[1]:.3f}')
