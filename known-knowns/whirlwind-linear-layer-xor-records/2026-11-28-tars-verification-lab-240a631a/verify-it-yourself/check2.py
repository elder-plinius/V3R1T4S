#!/usr/bin/env python3
"""Second checker (self-break, step 5): simulate the circuit on bit vectors; build the 32x32 output matrix column by
column by feeding each unit input e_c and reading outputs; compare entrywise with the reference file."""
import sys
circ,mat=sys.argv[1],sys.argv[2]
tok=open(mat).read().split(); n,m=int(tok[1]),int(tok[2]); M=[[int(tok[3+r*m+c]) for c in range(m)] for r in range(n)]
gates=[];outs=None
for line in open(circ):
    line=line.strip()
    if not line: continue
    if line.startswith('outputs:'): outs=line[8:].split(); continue
    lhs,rhs=line.split('='); a,b=rhs.split('^'); gates.append((lhs.strip(),a.strip(),b.strip()))
names=[g[0] for g in gates]; assert len(set(names))==len(names)
bad=0
for c in range(m):
    env={f'x{i}':(1 if i==c else 0) for i in range(m)}
    for d,a,b in gates:
        assert d not in env; env[d]=env[a]^env[b]
    for r in range(n):
        if env[outs[r]]!=M[r][c]: bad+=1
print(f'xor_gates={len(gates)} mismatches={bad} -> {"OK" if bad==0 else "FAIL"}')
