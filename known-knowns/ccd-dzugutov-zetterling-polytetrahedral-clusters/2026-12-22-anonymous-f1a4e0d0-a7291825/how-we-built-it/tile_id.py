"""Read the square-triangle tiling out of a cluster. Axis = direction in which the Z14/Z15 column atoms repeat at ~1.0;
tile vertices = chains of atoms spaced ~half the period along the axis; edges ~2.035. Prints vertex count, edge angles and the
numbers of triangles and squares. usage: tile_id.py file"""
import sys,itertools,numpy as np
L=open(sys.argv[1]).read().split('\n'); n=int(L[0].split()[0]); X=np.array([[float(t) for t in l.split()[1:4]] for l in L[2:2+n]]); X-=X.mean(0)
d=X[:,None]-X[None]; r=np.linalg.norm(d,axis=2); i,j=np.nonzero(np.triu((r<1.08)&(r>0),1)); u=d[i,j]/r[i,j][:,None]
# the axis that the most short (<1.08) bonds share
best=max(u,key=lambda v:(abs(u @ v)>.985).sum()); s=abs(u @ best)>.985; w=u[s]*np.sign(u[s] @ best)[:,None]; ax=w.mean(0); ax/=np.linalg.norm(ax)
e1=np.cross(ax,[1,0,0] if abs(ax[0])<.8 else [0,1,0]); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1); XY=X @ np.array([e1,e2]).T
pairs=list(zip(i[s],j[s])); par=list(range(n))
def f(a):
    while par[a]!=a: a=par[a]
    return a
for a,b in pairs: par[f(a)]=f(b)
G={}
for a in range(n): G.setdefault(f(a),[]).append(a)
V=np.array([XY[g].mean(0) for g in G.values() if len(g)>=3]); print('axis bonds',s.sum(),'columns of >=3 atoms',len(V))
D=np.linalg.norm(V[:,None]-V[None],axis=2); E=(D>1.75)&(D<2.35); print('edges',E.sum()//2,'mean length %.3f'%(D[E].mean() if E.any() else 0))
m=len(V); tri=sum(E[a,b]&E[b,c]&E[a,c] for a,b,c in itertools.combinations(range(m),3)); sq=0
for a,c in itertools.combinations(range(m),2):
    if 2.5<D[a,c]<3.25:
        for b,e in itertools.combinations(np.nonzero(E[a]&E[c])[0],2):
            if 2.5<D[b,e]<3.25: sq+=1
print('triangles',tri,'squares',sq//2)
ang=np.degrees(np.arctan2(*(V[:,None]-V[None])[np.triu(E,1)].T[::-1]))%30; print('edge angles mod 30: spread',np.round(np.sort(ang)[[0,len(ang)//4,len(ang)//2,-1]],1) if len(ang) else '')
for a in range(m):
    nb=np.nonzero(E[a])[0]; t=np.sort(np.degrees(np.arctan2(V[nb,1]-V[a,1],V[nb,0]-V[a,0]))%360); print('vertex',np.round(V[a],2),'angles',np.round(np.diff(np.append(t,t[0]+360))).astype(int) if len(t)>1 else '')
