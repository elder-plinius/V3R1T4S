#!/usr/bin/env python3
# lingen.py N K D SEED HCITERS OUTGEN [J SUBSEED OUTSUB]
# Hill-climb a systematic ternary [N,K] generator [I|A] from a seeded random start to minimum distance >= D.
# Cost: the sum over nonzero codewords of max(0, D - weight); a random entry change is kept if the cost does not rise
# (or, with probability 0.02, even if it does). Writes the K generator rows to OUTGEN, and the full code to OUTGEN.code.
# With J SUBSEED OUTSUB: also writes generator rows of a random J-dimensional subcode (seeded) to OUTSUB.
import sys, itertools, random
import numpy as np
N,K,D,SEED,HC=map(int,sys.argv[1:6]); OUT=sys.argv[6]
rng=random.Random(SEED)
msgs=np.array(list(itertools.product(range(3),repeat=K)),dtype=np.int64)[1:]
mw=(msgs!=0).sum(1)
def cost(A):
    w=mw+((msgs@A)%3!=0).sum(1); return int(np.clip(D-w,0,None).sum())
A=np.array([[rng.randrange(3) for _ in range(N-K)] for _ in range(K)],dtype=np.int64)
c=cost(A); it=0
while c>0 and it<HC:
    a=rng.randrange(K); b=rng.randrange(N-K); old=A[a,b]; A[a,b]=(old+rng.randrange(1,3))%3
    c2=cost(A)
    if c2<=c or rng.random()<0.02: c=c2
    else: A[a,b]=old
    it+=1
if c>0: print("nocode"); sys.exit(1)
G=np.hstack([np.eye(K,dtype=np.int64),A])
open(OUT,'w').write(''.join(''.join(map(str,r))+'\n' for r in G))
code=(np.vstack([np.zeros(K,dtype=np.int64)[None],msgs])@G)%3
open(OUT+'.code','w').write(''.join(''.join(map(str,r))+'\n' for r in code))
wts=np.bincount((code!=0).sum(1),minlength=N+1)
print("code ok, iters",it,"weights",{i:int(x) for i,x in enumerate(wts) if x})
if len(sys.argv)>7:
    J=int(sys.argv[7]); r2=random.Random(int(sys.argv[8]))
    while True:
        M=np.array([[r2.randrange(3) for _ in range(K)] for _ in range(J)],dtype=np.int64)
        # rank over GF(3)
        R=M.copy()%3; rk=0
        for col in range(K):
            p=next((i for i in range(rk,J) if R[i,col]),None)
            if p is None: continue
            R[[rk,p]]=R[[p,rk]]; R[rk]=(R[rk]*(1 if R[rk,col]==1 else 2))%3
            for i in range(J):
                if i!=rk and R[i,col]: R[i]=(R[i]-R[i,col]*R[rk])%3
            rk+=1
        if rk==J: break
    S=(M@G)%3
    open(sys.argv[9],'w').write(''.join(''.join(map(str,r))+'\n' for r in S))
    print("subcode dim",J,"written")
