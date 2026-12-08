#!/usr/bin/env python3
# mixderive.py CODE M OUT J AB -- from a mixed code (M binary coordinates first, then ternary), keep the words whose
# ternary coordinate J (0-based position in the whole word, J >= M) is one of the two symbols in AB (e.g. 02), map
# AB[0] -> 0 and AB[1] -> 1, and move that coordinate to the end of the binary block. Distances cannot drop.
import sys
code=[l.strip() for l in open(sys.argv[1]) if l.strip()]; M=int(sys.argv[2]); out=sys.argv[3]; J=int(sys.argv[4]); AB=sys.argv[5]
assert J>=M and len(AB)==2
res=sorted({w[:M]+str(AB.index(w[J]))+w[M:J]+w[J+1:] for w in code if w[J] in AB})
open(out,'w').write(''.join(r+'\n' for r in res)); print(len(res),'words written to',out)
