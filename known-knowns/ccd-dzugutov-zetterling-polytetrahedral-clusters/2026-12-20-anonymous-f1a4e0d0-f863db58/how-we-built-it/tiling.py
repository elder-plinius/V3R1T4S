"""Square-triangle tilings decorated as Frank-Kasper phases, and clusters carved from them.
Edge length a, period c along z. Vertex: 2 atoms (z 1/4, 3/4). Edge midpoint: z = h(edge), h = 0 if the edge direction is
0/60/120 deg, 1/2 if 30/90/150. Triangle: 1 atom at its centre, z = h+1/2. Square: for each edge an atom 1/4 inward at
z = h(edge)+1/2. Square lattice = A15 (8 atoms/cell), triangular = Zr4Al3 Z (7), 3.3.4.3.4 = sigma (30).
usage: tiling.py test | tiling.py N tries K outdir seed"""
import sys, os, numpy as np, itertools
RUN=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')); sys.path.insert(0,RUN+'/lib'); import dz
D=np.array([[np.cos(k*np.pi/6),np.sin(k*np.pi/6)] for k in range(12)])
def patch(rng,R,ps):
    """random square-triangle patch covering radius R (edge 1) round the origin; restarts on dead ends"""
    while True:
        V=[rng.random(2)*.9-.45]; slot=[np.zeros(12,int)]; T=[]; ok=True; phase0=rng.integers(12)
        def find(p):
            for i,q in enumerate(V):
                d=np.hypot(*(p-q))
                if d<1e-6: return i
                if d<.95: return -2
            return -1
        for step in range(400):
            inc=[(np.hypot(*V[i]),i) for i in range(len(V)) if slot[i].min()==0]
            r,i=min(inc)
            if r>R: return np.array(V),T
            s=slot[i]; k=phase0 if s.max()==0 else next(k for k in range(12) if s[k]==0 and s[k-1]==1)
            order=['S','T'] if rng.random()<ps else ['T','S']; done=False
            for t in order:
                w=3 if t=='S' else 2
                if any(s[(k+q)%12] for q in range(w)): continue
                free=1
                while free<12 and s[(k+free)%12]==0: free+=1
                if free-w==1: continue
                p=V[i]; c=[p,p+D[k],p+D[k]+D[(k+3)%12],p+D[(k+3)%12]] if t=='S' else [p,p+D[k],p+D[(k+2)%12]]
                turn=3 if t=='S' else 4; idx=[find(q) for q in c]
                if -2 in idx: continue
                use=[]; bad=False
                for j in range(len(c)):
                    st=(k+turn*j)%12; sl=[(st+q)%12 for q in range(w)]
                    if idx[j]>=0 and any(slot[idx[j]][q] for q in sl): bad=True; break
                    use.append(sl)
                if bad: continue
                for j in range(len(c)):
                    if idx[j]<0: V.append(c[j]); slot.append(np.zeros(12,int)); idx[j]=len(V)-1
                    for q in use[j]: slot[idx[j]][q]=1
                T.append((t,k,[tuple(x) for x in c])); done=True; break
            if not done: ok=False; break
def atoms(V,T):
    P=[(v[0],v[1],z) for v in V for z in (.25,.75)]; E={}
    for t,k,c in T:
        n=len(c); turn=3 if t=='S' else 4; cen=np.mean(c,axis=0)
        for j in range(n):
            d=(k+turn*j)%12; h=0. if d%2==0 else .5; m=(np.array(c[j])+c[(j+1)%n])/2; E[tuple(np.round(m,5))]=(m[0],m[1],h)
            if t=='S': q=m+D[(d+3)%12]/4; P.append((q[0],q[1],(h+.5)%1))
        if t=='T': P.append((cen[0],cen[1],(h+.5)%1))
    return np.array(P+list(E.values()))
def slab(P,a,ca,nz=4):
    Z=[]
    for k in range(-nz,nz+1): Q=P.copy(); Q[:,2]+=k; Z.append(Q)
    X=np.vstack(Z); X[:,:2]*=a; X[:,2]*=a*ca; return X
A0=None
def scale():
    """edge from the A15 bulk minimum"""
    from scipy.optimize import minimize_scalar
    G=np.array([(i,j) for i in range(-3,4) for j in range(-3,4)],float)
    T=[('S',0,[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]) for i in range(-3,3) for j in range(-3,3)]; P=atoms(G,T)
    inc=(P[:,0]>=-1e-9)&(P[:,0]<1-1e-9)&(P[:,1]>=-1e-9)&(P[:,1]<1-1e-9)
    def e(a):
        X=slab(P,a,1.,3); C=P[inc].copy(); C*=a; s=0
        for c in C:
            r=np.linalg.norm(X-c,axis=1); r=r[(r>1e-6)&(r<1.94)]; s+=.5*sum(dz.pair(q) for q in r)
        return s/len(C)
    g=min(np.linspace(1.6,2.4,41),key=e); r=minimize_scalar(e,bounds=(g-.02,g+.02),method='bounded'); return r.x,r.fun,inc.sum()
if __name__=='__main__':
    if sys.argv[1]=='test':
        print('A15 edge, E/atom, atoms per cell:',scale()); a=scale()[0]
        rng=np.random.default_rng(1)
        for ps in (0.,.3,.5,1.):
            V,T=patch(rng,3.,ps); P=atoms(V,T); X=slab(P,a,1.); d=np.linalg.norm(X[:,None]-X[None],axis=2); np.fill_diagonal(d,9)
            c=np.hypot(X[:,0],X[:,1])<a*1.2; c&=abs(X[:,2])<a; print('ps',ps,'squares',sum(t[0]=='S' for t in T),'triangles',sum(t[0]=='T' for t in T),'min distance %.3f'%d.min(),'coordination',np.unique((d<1.5).sum(1)[c],return_counts=True))
        sys.exit()
    N,tries,K,od,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); rng=np.random.default_rng(seed*1000+N); a=scale()[0]; out=[]
    for t in range(tries):
        if t%5==0: V,T=patch(rng,3.1,rng.choice([.2,.35,.5,.65,.85])); P=atoms(V,T); B=slab(P,a,.995)
        near=B[(np.hypot(B[:,0],B[:,1])<.8*a)&(abs(B[:,2])<.51*a)]; c0=near[rng.integers(len(near))] if rng.random()<.6 else np.append(rng.random(2)-.5,rng.random()-.5)*a
        Y=B-c0
        if rng.random()<.6: q=np.linalg.norm(Y @ np.diag(np.exp(rng.normal(scale=.12,size=3))),axis=1)
        else:
            n=rng.normal(size=(rng.integers(6,16),3)); n/=np.linalg.norm(n,axis=1)[:,None]; n=np.vstack([n,-n]); q=np.maximum((Y @ n.T).max(1),.9*np.linalg.norm(Y,axis=1))
        e,X=dz.relax(Y[np.argsort(q)[:N]],gtol=1e-3,maxiter=250); out.append((e,sum(x[0]=='S' for x in T)/len(T),X))
    out.sort(key=lambda z:z[0]); kept=[]
    for e,f,X in out:
        if all(abs(e-g)>1e-2 for g in kept): dz.write_points(f'{od}/{N}_st{seed}_{len(kept)}',X,e,'square-triangle carve, square fraction %.2f'%f); kept.append(e)
        if len(kept)==K: break
    print(N,' '.join('%.3f'%e for e in kept),flush=True)
