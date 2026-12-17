#!/usr/bin/env python3
"""expand.py DGEN REPS OUT -- write the union of the cosets r + D (r in REPS) of the ternary linear code D spanned by the
rows of DGEN, sorted, one word per line: the code written from its coset representatives, without any search."""
import sys, itertools
G=[[int(c) for c in l.strip()] for l in open(sys.argv[1]) if l.strip()]
R=[[int(c) for c in l.strip()] for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')]
k=len(G); n=len(G[0]); words=set()
span=[]
for m in itertools.product(range(3),repeat=k):
    span.append(tuple(sum(m[i]*G[i][j] for i in range(k))%3 for j in range(n)))
for r in R:
    for s in span: words.add(''.join(str((r[j]+s[j])%3) for j in range(n)))
W=sorted(words); open(sys.argv[3],'w').write(''.join(w+'\n' for w in W)); print(len(W),'words ->',sys.argv[3])
