#!/usr/bin/env python3
"""padgen.py GENFILE SHORT PAD OUT -- read k generator rows (ternary digits) of a linear code, bring to systematic form
[I|A] (columns permuted if needed), shorten SHORT times (drop the first row and column each time), prefix PAD zero
coordinates to every row, and write the rows to OUT. Prints [n,k,d] of the result (d by enumeration). Deterministic."""
import sys, itertools, numpy as np
def rref(G):
    G=G.copy()%3; k,n=G.shape; r=0; piv=[]
    for c in range(n):
        p=[i for i in range(r,k) if G[i,c]]
        if not p: continue
        G[[r,p[0]]]=G[[p[0],r]]; G[r]=(G[r]*G[r,c])%3
        for i in range(k):
            if i!=r and G[i,c]: G[i]=(G[i]-G[i,c]*G[r])%3
        piv.append(c); r+=1
        if r==k: break
    return G[:r], piv
def mindist(G):
    k=G.shape[0]; M=np.array(list(itertools.product(range(3),repeat=k))[1:],dtype=np.int64)
    return int(((M@G)%3!=0).sum(1).min())
if __name__=="__main__":
    gf,sh,pad,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    G=np.array([[int(c) for c in l.strip()] for l in open(gf) if l.strip()],dtype=np.int64)
    G,piv=rref(G); k,n=G.shape
    order=piv+[c for c in range(n) if c not in piv]; G=G[:,order]
    for _ in range(sh): G=G[1:,1:]
    G=np.hstack([np.zeros((G.shape[0],pad),dtype=np.int64),G])
    open(out,'w').write(''.join(''.join(map(str,r))+'\n' for r in G))
    print(f"{out}: [{G.shape[1]},{G.shape[0]},{mindist(G)}]")
