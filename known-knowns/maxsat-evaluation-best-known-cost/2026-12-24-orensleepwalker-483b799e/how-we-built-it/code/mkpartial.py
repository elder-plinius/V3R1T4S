import sys, numpy as np, math
sys.path.insert(0,'.')
from bnnmodel import Net
W='../data/'
h,true,zf,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]
net=Net(np.load(W+'msakai/mnist_back_image.npz')); z=np.load(zf); bits=np.load(W+'chk/%s_bits.npy'%h)
softs=sorted((abs(int(s.split()[1])),int(s.split()[0])) for s in open(W+'chk/%s.softs'%h))
lev={};c=0
for v,w in softs: c+=w; lev[v]=c
plev=np.full(784,10**6)
for l in open(W+'chk/%s.bin_small'%h):
    a,b=map(int,l.split())
    for r,x in ((a,b),(b,a)):
        if r in lev and abs(x)<=784: plev[abs(x)-1]=lev[r]
flips=np.where(z!=bits)[0]; cost=int(plev[flips].max()) if len(flips) else 0
hh=net.hidden(z[None,:]); A=(2*(hh @ net.Wo.T)[0]-net.Wo.sum(1)+net.bo)
cands=[c for c in range(10) if c!=true and A[c]>=A.max()-1e-9] or [int(np.argsort(-A)[0])]
cls=cands[0]
lines=[ (j+1) if z[j] else -(j+1) for j in range(784)]
lines+=[ (785+k) if k==cls else -(785+k) for k in range(10)]
lines+=[ v if lev[v]<=cost else -v for v in lev]
open(out,'w').write('\n'.join(map(str,lines))+'\n')
print('flips',len(flips),'cost',cost,'class',cls,'logits',np.round(A,2))
