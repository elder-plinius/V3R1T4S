"""Random starts with a cyclic symmetry, relaxed inside the symmetric family, then finished by Newton in the full space. No packing is read from disk.
Every start has its own random stream, so one start can be rebuilt alone.
search:  python sym_newton.py search d n SEED SECONDS OUT.txt BAR ORDERS      (ORDERS like 2,3,5)
rebuild: python sym_newton.py rebuild d n SEED INDEX OUT.txt ORDERS"""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS'): os.environ[v]='1'   # one thread: the last digits depend on it
import sys,time,itertools,json,numpy as np
from engine_ab import descend,expand; from newton import refine
P0=np.array([20.,80,300,1200,5000]); I0=np.array([60,60,80,120,150]); P1=np.array([2e4,2e5]); I1=np.array([200,300])
def classes(d,m):
    seen=set()
    for w in itertools.combinations_with_replacement(range(m),d):
        if w[0]!=0 or np.gcd.reduce(list(w)+[m])!=1: continue
        seen.add(min(tuple(sorted((u*(x+s))%m for x in w)) for u in range(1,m) if np.gcd(u,m)==1 for s in range(m)))
    return sorted(seen)
def arms(d,n,orders):
    A=[]
    for m in orders:
        for w in classes(d,m):
            for f in (n%m,n%m+m):
                if f>min(d,n-1): continue
                Z=np.exp(2j*np.pi*np.outer(np.arange(m),w)/m); W=np.ascontiguousarray(np.stack([Z.real,Z.imag],2)); A.append((m,w,f,W))
    return A
def one(d,n,seed,i,A,cut):
    rng=np.random.default_rng([seed,d,n,i]); m,w,f,W=A[int(rng.integers(len(A)))]; k=(n-f)//m; M=np.ones((k+f,d)); w=np.array(w)
    for q in range(f): M[k+q]=w==w[int(rng.integers(d))]     # each fixed line sits in one eigenspace
    x=rng.normal(size=(k+f,2*d)); nm=f'm{m} w{"".join(map(str,w))} f{f}'; mx,mean,st=descend(x,k,f,d,m,W,M,P0,I0,cut**2,4e3)
    if st<len(P0): return 9.,None,False,0,0.,nm
    descend(x,k,f,d,m,W,M,P1,I1,9.,1e18); c,z,ok,lm,na,h=refine(np.ascontiguousarray(expand(x,k,f,d,m,W))); return c,z,ok and h>0,na,h,nm
def save(f,z): d=z.shape[1]//2; open(f,'w',newline='\n').write(''.join('%.17e\n'%v for v in np.r_[z[:,:d].ravel(),z[:,d:].ravel()]))
if __name__=='__main__':
    mode,d,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    if mode=='rebuild':
        A=arms(d,n,[int(v) for v in sys.argv[7].split(',')]); c,z,ok,na,h,nm=one(d,n,seed,int(sys.argv[5]),A,9.); save(sys.argv[6],z); print(f'start {sys.argv[5]} ({nm}): coherence {c:.13f}, exact local minimum: {ok}, {na} pairs at the maximum, smallest curvature {h:.1e}')
    else:
        T,out,bar=float(sys.argv[5]),sys.argv[6],float(sys.argv[7]); A=arms(d,n,[int(v) for v in sys.argv[8].split(',')]); t0=time.time(); i=0; L=[]; sad=0
        try:
            import psutil; psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
        except Exception: pass
        while time.time()-t0<T:
            c,z,ok,na,h,nm=one(d,n,seed,i,A,bar*1.0004)
            if c<9 and (ok or c<bar-1e-8):
                if not L or c<min(L)[0]-1e-11: save(out,z); print(f'{time.time()-t0:.0f}s {d}x{n} seed {seed} start {i} {nm} {c:.12f} diff={c-bar:+.2e} active {na} minimum {ok} curvature {h:.1e}','<<<<' if c<bar-1e-8 else '',flush=True)
                L.append((round(float(c),11),i,nm))
            elif c<9: sad+=1
            i+=1
        L.sort(); print(f'-- {d}x{n} seed {seed} starts {i} finished {len(L)} not minima {sad} at bar {sum(abs(a-bar)<1e-9 for a,_,_ in L)} lowest',L[:8],flush=True)
