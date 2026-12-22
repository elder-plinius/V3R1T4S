"""Is a cluster S (N atoms) a deletion edit of a larger object B? Align S into B (best triple-seeded superposition as in align_objects.py),
keep the N atoms of B nearest (one-to-one, Hungarian) to the aligned S, relax them, compare energies. usage: subset_edit.py S B"""
import sys,os,numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linear_sum_assignment
H=os.path.dirname(os.path.abspath(__file__)); RUN=os.path.abspath(os.path.join(H,'../../..')); sys.path.insert(0,RUN+'/lib'); sys.path.insert(0,H)
import dz, align_objects as ao
S=ao.read(sys.argv[1]); B=ao.read(sys.argv[2]); S=S-S.mean(0); B=B-B.mean(0); T=cKDTree(B); DB=np.linalg.norm(B[:,None]-B[None],axis=2)
best=(0,None)
order=np.argsort((S**2).sum(1))
for i0 in order[:3]:
    d=np.linalg.norm(S-S[i0],axis=1); o=[int(k) for k in np.argsort(abs(d-2.6)) if k!=i0]; i1=o[0]
    i2=[k for k in o[1:] if abs(np.dot(S[k]-S[i0],S[i1]-S[i0]))/(d[k]*d[i1])<.5][0]; d12=np.linalg.norm(S[i1]-S[i2])
    for b0 in range(len(B)):
        J=np.nonzero(abs(DB[b0]-d[i1])<.12)[0]; K=np.nonzero(abs(DB[b0]-d[i2])<.12)[0]
        for j in J:
            for k in K[abs(DB[j][K]-d12)<.12]:
                for refl in (1,-1):
                    R,p,q=ao.kabsch(S[[i0,i1,i2]],B[[b0,j,k]],refl); Y=(S-p) @ R.T+q; e,m=T.query(Y); w=e<.4
                    if w.sum()<40: continue
                    for it in range(8):
                        R,p,q=ao.kabsch(Y[w],B[m[w]],1); Y=(Y-p) @ R.T+q; e,m=T.query(Y); w=e<.3
                        if w.sum()<20: break
                    c=len(set(m[w].tolist()))
                    if c>best[0]: best=(c,Y.copy())
Y=best[1]; C=np.linalg.norm(Y[:,None]-B[None],axis=2); r,c=linear_sum_assignment(C); keep=B[sorted(c)]
E,X=dz.relax(keep)
print(sys.argv[1].split('/')[-1],'in',sys.argv[2].split('/')[-1],'matched',best[0],'of',len(S),'| kept',len(keep),'max move %.3f'%C[r,c].max(),
      '| E(kept, relaxed) %.8f'%E,'| E(S) %.8f'%dz.energy(S),'| diff %.8f'%(E-dz.energy(S)))
if len(sys.argv)>3: dz.write_points(sys.argv[3],X,E,'deletion subset of '+sys.argv[2].split('/')[-1]+' relaxed')
