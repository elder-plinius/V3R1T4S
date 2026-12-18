#!/usr/bin/env python3
"""Expand an in-place (s-XOR) sequence '(i,j)' meaning x_j <- x_j ^ x_i into a g-XOR circuit file."""
import sys,re
seq_txt,outs_txt,dst=sys.argv[1],sys.argv[2],sys.argv[3]
ops=[tuple(map(int,m)) for m in re.findall(r'\((\d+),(\d+)\)',open(seq_txt).read())]
outs=list(map(int,open(outs_txt).read().replace(',',' ').split()))
cur=[f'x{i}' for i in range(32)]; L=[]
for k,(i,j) in enumerate(ops,1):
    L.append(f'w{k} = {cur[j]} ^ {cur[i]}'); cur[j]=f'w{k}'
L.append('outputs: '+' '.join(cur[o] for o in outs))
open(dst,'w').write('\n'.join(L)+'\n'); print(len(ops),'ops')
