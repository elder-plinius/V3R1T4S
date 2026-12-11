#!/usr/bin/env python3
"""mkD.py GENFILE SHORTLIST ZEROLIST PAD OUT -- start from a ternary linear code (generator rows), shorten at SHORTLIST
(coordinates deleted), then take the subcode with zeros at ZEROLIST (coordinates of the shortened code, kept as zero
columns), then put PAD zero coordinates in front. '-' means an empty list. Writes generator rows, prints [n,k,d]."""
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from padgen import rref, mindist
def sub(G, S, delete):
    n=G.shape[1]; order=S+[c for c in range(n) if c not in S]; inv=np.argsort(order)
    H,piv=rref(G[:,order]); keep=[i for i,p in enumerate(piv) if p>=len(S)]; H=H[keep]
    return H[:,len(S):] if delete else H[:,inv]
gf,sl,zl,pad,out=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5]
L=lambda s: [] if s=='-' else [int(x) for x in s.split(',')]
G=np.array([[int(c) for c in l.strip()] for l in open(gf) if l.strip()],dtype=np.int64)
G,_=rref(G)
if L(sl): G=sub(G,L(sl),True)
if L(zl): G=sub(G,L(zl),False)
G=np.hstack([np.zeros((G.shape[0],pad),dtype=np.int64),G])
open(out,'w').write(''.join(''.join(map(str,r))+'\n' for r in G))
print(f"{out}: [{G.shape[1]},{G.shape[0]},{mindist(G)}]")
