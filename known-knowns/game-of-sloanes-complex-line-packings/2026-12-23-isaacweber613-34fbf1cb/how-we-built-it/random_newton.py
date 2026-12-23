"""Packings of n lines in C^d from independent random starts; each one is relaxed, then finished by Newton to an exact local minimum.
No packing is read from disk. Every start has its own random stream, so one start can be rebuilt alone.
search:  python random_newton.py search d n SEED SECONDS OUT.txt BAR
rebuild: python random_newton.py rebuild d n SEED INDEX OUT.txt"""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS'): os.environ[v]='1'   # one thread: the last digits depend on it
import sys,time,numpy as np
from engine_ab import descend; from newton import refine
P0=np.array([20.,80,300,1200,5000]); I0=np.array([60,60,80,120,150]); P1=np.array([2e4,2e5]); I1=np.array([200,300])
def one(d,n,seed,i,cut):
    W=np.zeros((1,d,2)); W[:,:,0]=1; M=np.ones((n,d)); y=np.random.default_rng([seed,d,n,i]).normal(size=(n,2*d))
    mx,mean,st=descend(y,n,0,d,1,W,M,P0,I0,cut**2,4e3)
    if st<len(P0): return 9.,y,False,0,0.
    descend(y,n,0,d,1,W,M,P1,I1,9.,1e18); c,z,ok,lm,na,h=refine(y); return c,z,ok and h>0,na,h
def save(f,z): open(f,'w',newline='\n').write(''.join('%.17e\n'%v for v in np.r_[z[:,:z.shape[1]//2].ravel(),z[:,z.shape[1]//2:].ravel()]))
if __name__=='__main__':
    mode,d,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    if mode=='rebuild':
        c,z,ok,na,h=one(d,n,seed,int(sys.argv[5]),9.); save(sys.argv[6],z); print(f'start {sys.argv[5]}: coherence {c:.13f}, exact local minimum: {ok}, {na} pairs at the maximum, smallest curvature {h:.1e}')
    else:
        T,out,bar=float(sys.argv[5]),sys.argv[6],float(sys.argv[7]); t0=time.time(); i=0; L=[]
        try:
            import psutil; psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
        except Exception: pass
        while time.time()-t0<T:
            c,z,ok,na,h=one(d,n,seed,i,bar*1.00012 if n<20 else bar*1.006)
            if ok:
                if not L or c<min(L)[0]-1e-11: save(out,z); print(f'{time.time()-t0:.0f}s {d}x{n} seed {seed} start {i} {c:.12f} diff={c-bar:+.2e} active {na}','<<<<' if c<bar-1e-8 else '',flush=True)
                L.append((round(float(c),11),i))
            i+=1
        u=sorted(L)[:10]; print(f'-- {d}x{n} seed {seed} starts {i} finished {len(L)} lowest',u,flush=True)
