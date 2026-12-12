#!/usr/bin/env python3
"""Second, independent checker (standard library only). Every wire is an n x n GF(2) coefficient matrix of a bilinear
form sum c_ij f_i g_j, or a linear form in f or in g (AND-depth 1 circuits only). XOR adds same-kind values; AND
multiplies an f-form by a g-form (outer product). Each h_k must be the matrix with ones exactly where i + j = k.
Usage: check_matrix.py <file.slp> <n>"""
import sys,re
path,n=sys.argv[1],int(sys.argv[2]); W={}
for i in range(n): W[f"f{i}"]=('f',1<<i); W[f"g{i}"]=('g',1<<i)
na=nx=0
for ln,line in enumerate(open(path),1):
    s=line.split('#')[0].strip()
    if not s or s.startswith(('Inputs:','Outputs:')): continue
    m=re.fullmatch(r'(AND|XOR) (\S+) (\S+) (\S+)',s)
    if m:
        op,o,a,b=m.groups()
        if a not in W or b not in W or o in W: print(f"bad line {ln}"); print("RESULT FAIL"); sys.exit(1)
        (ka,va),(kb,vb)=W[a],W[b]
        if op=='XOR':
            if ka!=kb: print(f"mixed XOR line {ln}"); print("RESULT FAIL"); sys.exit(1)
            W[o]=(ka,va^vb); nx+=1
        else:
            if {ka,kb}!={'f','g'}: print(f"AND not f x g at line {ln}"); print("RESULT FAIL"); sys.exit(1)
            fv,gv=(va,vb) if ka=='f' else (vb,va)
            M=0
            for i in range(n):
                if fv>>i&1: M^=gv<<(i*n)
            W[o]=('p',M); na+=1
        continue
    m=re.fullmatch(r'(\S+) = (\S+)',s)
    if m and m.group(2) in W and m.group(1) not in W: W[m.group(1)]=W[m.group(2)]; continue
    print(f"unparsed line {ln}"); print("RESULT FAIL"); sys.exit(1)
bad=0
for k in range(2*n-1):
    want=0
    for i in range(n):
        j=k-i
        if 0<=j<n: want|=1<<(i*n+j)
    if W.get(f"h{k}")!=('p',want): bad+=1
print(f"and={na} xor={nx} gates={na+nx} bad_outputs={bad}")
print("RESULT", "OK" if bad==0 else "FAIL"); sys.exit(0 if bad==0 else 1)
