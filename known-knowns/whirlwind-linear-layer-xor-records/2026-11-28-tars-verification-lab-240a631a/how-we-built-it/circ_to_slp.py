#!/usr/bin/env python3
"""Convert setopt value-named circuit to checker format, mapping outputs to matrix rows."""
import sys
circ,mat,dst=sys.argv[1:4]
L=open(mat).read().split(); b=list(map(int,L[3:])); rows=[sum(b[r*32+c]<<c for c in range(32)) for r in range(32)]
name={1<<i:f'x{i}' for i in range(32)}; out=[]; k=0
for ln in open(circ):
    if ln.startswith('targets'): continue
    v,_,a,_,c=ln.split(); v,a,c=int(v,16),int(a,16),int(c,16); k+=1; name[v]=f'w{k}'; out.append(f'w{k} = {name[a]} ^ {name[c]}')
out.append('outputs: '+' '.join(name[r] for r in rows))
open(dst,'w').write('\n'.join(out)+'\n')
