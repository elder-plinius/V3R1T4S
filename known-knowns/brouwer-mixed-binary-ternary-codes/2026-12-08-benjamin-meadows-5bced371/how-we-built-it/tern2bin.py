#!/usr/bin/env python3
# tern2bin.py CODE OUT J MAP: replace ternary coordinate J of a ternary code by two binary coordinates, symbol s -> MAP[s]
# (MAP like 00,01,11: three distinct binary pairs, so no distance drops). Output: the two binary coordinates first, then
# the other ternary coordinates in order. Gives N(m+2,n-1,d) >= N(m,n,d) (here m=0).
import sys
code=[l.strip() for l in open(sys.argv[1]) if l.strip()]; J=int(sys.argv[3]); M=sys.argv[4].split(',')
res=sorted(M[int(w[J])]+w[:J]+w[J+1:] for w in code); open(sys.argv[2],'w').write(''.join(r+'\n' for r in res)); print(len(res),'->',sys.argv[2])
