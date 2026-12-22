"""Deterministic rigid match of a cluster to a bulk crystal (numpy, scipy). Every lattice triple congruent to a fixed atom triple
of the cluster seeds a superposition, refined by nearest-neighbour Kabsch steps; the count is one-to-one within 0.30.
Lattices (reduced units): sigma P4_2/mnm a 3.94644 c/a 0.51818 with the textbook (Cr-Fe) sites 2a, 4f x .3986, 8i (.4635,.1313),
8i (.7393,.0661), 8j x .1826 z .2520; A15 Pm-3n a = (8*1.05381)^(1/3).  usage: align_crystal.py cluster.xyz sigma|A15"""
import sys, itertools, numpy as np
from scipy.spatial import cKDTree
def read(f):
    L=open(f).read().split('\n'); n=int(L[0].split()[0]); return np.array([[float(t) for t in l.split()[1:4]] for l in L[2:2+n]])
def lattice(ph):
    if ph=='A15':
        return np.eye(3)*(8*1.05381)**(1/3), np.array([(0,0,0),(.5,.5,.5),(.25,0,.5),(.75,0,.5),(.5,.25,0),(.5,.75,0),(0,.5,.25),(0,.5,.75)])
    x=[(0,0,0),(.5,.5,.5)]; u=.3986; x+=[(u,u,0),(-u,-u,0),(.5-u,.5+u,.5),(.5+u,.5-u,.5)]
    for a,b in ((.4635,.1313),(.7393,.0661)):
        x+=[(a,b,0),(-a,-b,0),(b,a,0),(-b,-a,0),(.5-b,.5+a,.5),(.5+b,.5-a,.5),(.5-a,.5+b,.5),(.5+a,.5-b,.5)]
    u,z=.1826,.2520
    x+=[(u,u,z),(-u,-u,z),(u,u,-z),(-u,-u,-z),(.5-u,.5+u,.5+z),(.5+u,.5-u,.5+z),(.5-u,.5+u,.5-z),(.5+u,.5-u,.5-z)]
    a=(30*1.06163/0.518178)**(1/3); return np.diag([a,a,0.518178*a]), np.array(x)%1
def kabsch(P,Q,refl):
    pc,qc=P.mean(0),Q.mean(0); U,_,V=np.linalg.svd((P-pc).T @ (Q-qc)); s=np.sign(np.linalg.det(V.T @ U.T))*refl
    return lambda Z:(Z-pc) @ (V.T @ np.diag([1,1,s]) @ U.T).T+qc
X=read(sys.argv[1]); X=X-X.mean(0); A,fr=lattice(sys.argv[2])
m=[int(np.ceil(13/np.linalg.norm(v)))+1 for v in A]
B=((fr[None]+np.array(list(itertools.product(*[range(-q,q+1) for q in m])))[:,None]).reshape(-1,3)) @ A; B=B[np.linalg.norm(B,axis=1)<11]; T=cKDTree(B)
i0=int(np.argmin((X**2).sum(1))); d=np.linalg.norm(X-X[i0],axis=1); o=[int(k) for k in np.argsort(abs(d-2.6)) if k!=i0]; i1=o[0]
i2=[k for k in o[1:] if abs(np.dot(X[k]-X[i0],X[i1]-X[i0]))/(d[k]*d[i1])<.5][0]; d12=np.linalg.norm(X[i1]-X[i2]); best=(0,9.0)
for v in fr:
    b0=int(np.argmin(np.linalg.norm(B-v @ A,axis=1))); r=np.linalg.norm(B-B[b0],axis=1)
    J=np.nonzero(abs(r-d[i1])<.2)[0]; K=np.nonzero(abs(r-d[i2])<.2)[0]
    for j in J:
        for k in K[abs(np.linalg.norm(B[K]-B[j],axis=1)-d12)<.2]:
            for refl in (1,-1):
                Y=kabsch(X[[i0,i1,i2]],B[[b0,j,k]],refl)(X)
                for it in range(12):
                    e,q=T.query(Y); w=e<(.5 if it<6 else .3)
                    if w.sum()<20: break
                    Y=kabsch(Y[w],B[q[w]],1)(Y)
                e,q=T.query(Y); w=e<.3; c=len(set(q[w].tolist()))
                if c>best[0]: best=(c,float(e[w].max()))
print(f'{sys.argv[2]}: {best[0]} of {len(X)} atoms matched one-to-one within 0.30, largest deviation {best[1]:.3f}')
