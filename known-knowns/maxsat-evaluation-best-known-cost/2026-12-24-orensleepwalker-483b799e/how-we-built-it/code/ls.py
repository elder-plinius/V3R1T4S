# Tabu local search in the binarized-input space of the BNN, restricted to pixels whose flip level <= L.
import sys, time, math, numpy as np
sys.path.insert(0,'.')
from bnnmodel import Net
W='../data/'
h=sys.argv[1]; true=int(sys.argv[2]); levels=[int(x) for x in sys.argv[3].split(',')]; secs=float(sys.argv[4]); seed=int(sys.argv[5])
net=Net(np.load(W+'msakai/mnist_back_image.npz'))
bits=np.load(W+'chk/%s_bits.npy'%h)
# file-derived levels
softs=sorted((abs(int(s.split()[1])),int(s.split()[0])) for s in open(W+'chk/%s.softs'%h))
lev={};c=0
for v,w in softs: c+=w; lev[v]=c
plev=np.full(784,10**6)
for l in open(W+'chk/%s.bin_small'%h):
    a,b=map(int,l.split())
    for r,x in ((a,b),(b,a)):
        if r in lev and abs(x)<=784: plev[abs(x)-1]=lev[r]
W1,C1,P1=net.blocks[0]; rest=net.blocks[1:]
K=-net.Wo.sum(1)+net.bo
rhs=np.array([[math.ceil(K[j]-K[c]) for j in range(10)] for c in range(10)])
def score_from_a1(A1):
    hh=np.where(P1, A1>=C1, A1<=C1).astype(np.int64)
    for Wb,Cb,Pb in rest:
        a=hh @ Wb.T; hh=np.where(Pb,a>=Cb,a<=Cb).astype(np.int64)
    A=2*(hh @ net.Wo.T)
    best=np.full(A.shape[0],-10**9)
    for c in range(10):
        if c==true: continue
        sl=A[:,[c]]-A-rhs[c][None,:]; sl[:,c]=10**9
        best=np.maximum(best,sl.min(1))
    return best
rng=np.random.default_rng(seed)
res={}
for L in levels:
    allowed=np.where(plev<=L)[0]; t0=time.time(); found=None; steps=0; restarts=0; bestever=-10**9
    sgn=np.where(bits==1,-1,1)  # effect of flipping from original
    while time.time()-t0<secs/len(levels) and found is None:
        restarts+=1
        z=bits.copy()
        # random initial perturbation among allowed pixels
        k=rng.integers(0,max(1,len(allowed)//3)+1)
        if k: 
            sel=rng.choice(allowed,size=k,replace=False); z[sel]=1-z[sel]
        A1=z @ W1.T; cur=score_from_a1(A1[None,:])[0]; tabu=np.zeros(784,int); it=0; stall=0; bestrun=cur
        while time.time()-t0<secs/len(levels) and stall<300:
            it+=1; steps+=1
            d=np.where(z[allowed]==1,-1,1)        # flipping changes z by d
            cand=A1[None,:]+d[:,None]*W1[:,allowed].T
            sc=score_from_a1(cand)
            sc=sc+rng.random(len(sc))*0.5
            sc[tabu[allowed]>it]=-10**9
            i=int(np.argmax(sc)); j=allowed[i]
            z[j]=1-z[j]; A1=cand[i]; tabu[j]=it+int(rng.integers(5,20))
            cur=int(score_from_a1(A1[None,:])[0])
            if cur>bestrun: bestrun=cur; stall=0
            else: stall+=1
            bestever=max(bestever,cur)
            if cur>=0:
                found=z.copy(); break
    if found is not None:
        flips=np.where(found!=bits)[0]; cost=int(plev[flips].max())
        np.save(W+'../ls/%s_L%d_seed%d.npy'%(h[:10],L,seed),found)
    else: cost=None
    res[L]=(cost,steps,restarts,bestever,round(time.time()-t0,1),len(allowed))
    print('L=%d allowed=%d -> %s (steps %d, restarts %d, best slack %d, %.1fs)'%(L,len(allowed),'FOUND cost %d'%cost if cost is not None else 'not found',steps,restarts,bestever,time.time()-t0),flush=True)
