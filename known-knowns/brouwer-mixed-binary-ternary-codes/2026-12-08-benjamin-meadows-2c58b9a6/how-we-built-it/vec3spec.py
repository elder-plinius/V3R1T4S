#!/usr/bin/env python3
# vec3spec.py OUT D VEC [VEC...]: spec of the group of translations x -> x + v of F3^n by the given ternary vectors
# (pure ternary code, no binary coordinates). Translation by v is the identity permutation with symbol map
# 0->"012", 1->"120", 2->"201" in each coordinate (image rule y[j] = map_j[x_j], i.e. y = x + v mod 3).
import sys
out,D=sys.argv[1],int(sys.argv[2]); vecs=sys.argv[3:]
maps={'0':'012','1':'120','2':'201'}; n=len(vecs[0])
lines=[' '.join(map(str,range(n)))+' '+' '.join(maps[c] for c in v) for v in vecs]
open(out,'w').write('alph 3^%d\nd %d\nmaxsize 1000000\nH %d\n%s\nend\n'%(n,D,len(lines),'\n'.join(lines)))
