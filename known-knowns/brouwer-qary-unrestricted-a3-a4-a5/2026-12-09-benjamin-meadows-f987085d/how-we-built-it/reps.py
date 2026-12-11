#!/usr/bin/env python3
"""reps.py DGEN CODE OUT -- for a code that is a union of cosets of the ternary linear code D (rows of DGEN), write the
smallest word of each coset, sorted. Coset key: the word reduced by the reduced row echelon form of the generator
(zero at every pivot column); two words share a coset iff their keys agree. Checks that every coset is complete."""
import sys, itertools
G=[[int(c) for c in l.strip()] for l in open(sys.argv[1]) if l.strip()]
k=len(G); n=len(G[0])
# reduced row echelon form over F3
R=[r[:] for r in G]; piv=[]; row=0
for c in range(n):
    p=next((i for i in range(row,k) if R[i][c]),None)
    if p is None: continue
    R[row],R[p]=R[p],R[row]; inv=1 if R[row][c]==1 else 2; R[row]=[(x*inv)%3 for x in R[row]]
    for i in range(k):
        if i!=row and R[i][c]: f=R[i][c]; R[i]=[(R[i][j]-f*R[row][j])%3 for j in range(n)]
    piv.append(c); row+=1
assert row==k, "dependent rows"
def key(w):
    v=list(w)
    for i,c in enumerate(piv):
        if v[c]: f=v[c]; v=[(v[j]-f*R[i][j])%3 for j in range(n)]
    return tuple(v)
W=[[int(c) for c in l.strip()] for l in open(sys.argv[2]) if l.strip()]
grp={}
for w in W: grp.setdefault(key(w),[]).append(''.join(map(str,w)))
bad=[g for g in grp.values() if len(set(g))!=3**k]
assert not bad, f"{len(bad)} incomplete cosets"
reps=sorted(min(g) for g in grp.values())
open(sys.argv[3],'w').write(''.join(r+'\n' for r in reps)); print(len(reps),'cosets of',3**k,'words ->',sys.argv[3])
