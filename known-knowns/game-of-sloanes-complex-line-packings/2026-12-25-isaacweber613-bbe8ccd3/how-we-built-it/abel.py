"""Union of free orbits of a diagonal abelian group A = Z_a x Z_b x .. (characters given or balanced). Random starts, then hops.
usage: abel.py OUTDIR SECONDS SEED d n bar GROUP [GROUP ..]   GROUP like 4x4; env TH REST STEPS"""
import sys,os,time,threading,json,itertools,numpy as np,psutil
from concurrent.futures import ThreadPoolExecutor
from engine_ab import *
from engine_ab import jit
psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
@jit
def run(d,n,m,W,seed,rest,steps,P0,I0,P1,I1,bar,slack,x0,use0):
    np.random.seed(seed); k=n//m; f=0; D=2*d; mask=np.ones((k,d)); best=np.zeros((k,D)); cur=81.0; L=len(P0)
    if use0:
        best[:]=x0; mx,mean,st=descend(best,k,f,d,m,W,mask,P1,I1,9.,1e18); cur=mx
    else:
        for r in range(rest):
            x=np.empty((k,D))
            for i in range(k):
                for a in range(D): x[i,a]=np.random.normal()
            mx,mean,st=descend(x,k,f,d,m,W,mask,P0,I0,min(cur,(bar*(1+slack))**2)*1.004,1000.)
            if st<L: continue
            mx,mean,st=descend(x,k,f,d,m,W,mask,P1,I1,9.,1e18)
            if mx<cur: cur=mx; best[:]=x
    first=cur; since=0; q=0
    if cur>1.0: return 9.0,9.0,best,best,0
    while since<steps:
        q+=1; since+=1; y=best.copy()
        if np.random.random()<0.6:
            for _ in range(np.random.randint(1,max(2,min(4,k//2+1)))):
                i=np.random.randint(0,k)
                for a in range(D): y[i,a]=np.random.normal()
        else:
            s=10**(-2.2+1.6*np.random.random())/np.sqrt(d/4)
            for i in range(k):
                for a in range(D): y[i,a]+=s*np.random.normal()
        mx,mean,st=descend(y,k,f,d,m,W,mask,P0[2:],I0[2:],cur*1.003,1000.)
        if st<L-2: continue
        mx,mean,st=descend(y,k,f,d,m,W,mask,P1,I1,9.,1e18)
        if mx<cur-1e-8: cur=mx; best[:]=y; since=0
    return np.sqrt(first),np.sqrt(cur),best,expand(best,k,f,d,m,W),q
def table(fac,d,rng):
    el=list(itertools.product(*map(range,fac))); m=len(el); full=d//m; ch=el*full+[el[i] for i in rng.permutation(m)[:d-full*m]]
    W=np.array([[np.exp(2j*np.pi*sum(a*b/c for a,b,c in zip(h,x,fac))) for x in ch] for h in el]); return m,np.ascontiguousarray(np.stack([W.real,W.imag],2))
if __name__=='__main__':
    out,T,seed,d,n,bar=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]); GS=sys.argv[7:]
    P0=np.array([20.,80,300,1200,5000]) if d<=8 else np.array([60.,200,800,3000,12000]); I0=np.array([60,60,80,120,150]); P1=np.array([30000.,2e5,1.5e6,1e7]); I1=np.array([200,250,300,300])
    t0=time.time(); lock=threading.Lock(); best={}; c=[0]; stat={}; REST,STEPS=int(os.environ.get('REST','40')),int(os.environ.get('STEPS','60')); x0=np.load(os.environ['START']) if 'START' in os.environ else None
    def loop(t):
        while time.time()-t0<T:
            with lock: i=c[0]; c[0]+=1
            if 'ONLY' in os.environ:
                if i>0: return
                i=int(os.environ['ONLY'])
            g=GS[i%len(GS)]; s=seed*100003+i; rng=np.random.default_rng(s); m,W=table(list(map(int,g.split('x'))),d,rng)
            a,b,r,X,q=run(d,n,m,W,s,REST,STEPS,P0,I0,P1,I1,bar,.02,x0 if x0 is not None else np.zeros((n//m,2*d)),x0 is not None)
            with lock:
                stat.setdefault(g,[]).append(round(float(b),8))
                if b<best.get(g,9)-1e-9:
                    best[g]=b; print(f'{time.time()-t0:.0f}s {d}x{n} A={g} k={n//m} seed={s} restart {a:.8f} hop({q}) {b:.10f} diff={b-bar:+.2e}',flush=True)
                    np.save(out+f'/a_{d}x{n}_{g}_s{seed}.npy',X); np.save(out+f'/areps_{d}x{n}_{g}_s{seed}.npy',r)
    TH=int(os.environ.get('TH','2'))
    with ThreadPoolExecutor(TH) as ex: list(ex.map(loop,range(TH)))
    for g in GS: v=sorted(stat.get(g,[])); print('group',g,'chains',len(v),'lowest',v[:6],flush=True)
    json.dump(stat,open(out+f'/abel_{d}x{n}_{seed}.json','w')); print('RSS MB',psutil.Process().memory_info().rss//10**6)
