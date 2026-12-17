#!/usr/bin/env python3
# freepoints.py CODE M N D [OUT] -- all points of {0,1}^M x {0,1,2}^N at distance >= D from every word of CODE,
# and an exact maximum set of them with mutual distance >= D (networkx max clique on the compatibility graph) if small.
import sys, itertools, numpy as np
code=[l.strip() for l in open(sys.argv[1]) if l.strip()]; M,N,D=map(int,sys.argv[2:5])
C=np.array([[int(c) for c in w] for w in code],dtype=np.int8)
pts=np.array(list(itertools.product(*([range(2)]*M+[range(3)]*N))),dtype=np.int8)
ok=np.ones(len(pts),bool)
for i in range(0,len(pts),200000):
    P=pts[i:i+200000]
    dmin=np.full(len(P),99)
    for w in C: dmin=np.minimum(dmin,(P!=w).sum(1))
    ok[i:i+200000]=dmin>=D
F=pts[ok]; print("free points:",len(F))
if 0<len(F)<=3000:
    import networkx as nx
    G=nx.Graph(); G.add_nodes_from(range(len(F)))
    for i in range(len(F)):
        d=(F[i+1:]!=F[i]).sum(1)
        for j in np.nonzero(d>=D)[0]: G.add_edge(i,i+1+j)
    cl,_=nx.max_weight_clique(G,weight=None); print("max addable set:",len(cl))
    if len(sys.argv)>5:
        out=code+[''.join(map(str,F[i])) for i in cl]
        open(sys.argv[5],'w').write(''.join(w+'\n' for w in sorted(out))); print("wrote",len(out))
