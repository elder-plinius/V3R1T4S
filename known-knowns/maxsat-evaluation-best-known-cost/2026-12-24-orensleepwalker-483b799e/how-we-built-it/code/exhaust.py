# Tabu local search in the binarized-input space of the BNN, restricted to pixels whose flip level <= L.
import sys, time, math, numpy as np
sys.path.insert(0,'.')
from bnnmodel import Net
W='../data/'
h=sys.argv[1]; true=int(sys.argv[2]); maxn=int(sys.argv[3])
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

# Exhaustive check (Andy, 2026-12-24): for every level L whose allowed pixel set has at most maxn pixels, try every subset of those pixels
# (in the reviewer's model, flips only change the first layer through W1); report whether any subset makes the net leave the true class.
for L in sorted(set(int(x) for x in plev if x < 10**6)):
    allowed=np.where(plev<=L)[0]; n=len(allowed)
    if n>maxn: print('L=%d allowed=%d: too many for exhaustive'%(L,n), flush=True); break
    A0=bits @ W1.T; d=np.where(bits[allowed]==1,-1,1)[:,None]*W1[:,allowed].T  # n x H
    hit=None; B=1<<16
    for start in range(0,1<<n,B):
        idx=np.arange(start,min(start+B,1<<n),dtype=np.int64)
        M=((idx[:,None]>>np.arange(n))&1).astype(np.int64)
        sc=score_from_a1(A0[None,:]+M @ d)
        k=np.where(sc>=0)[0]
        if len(k): hit=idx[k[0]]; break
    print('L=%d allowed=%d subsets=%d -> %s'%(L,n,1<<n,'FLIP FOUND (subset %d)'%hit if hit is not None else 'no subset flips: cost <= %d impossible in this model'%L), flush=True)
    if hit is not None: break
