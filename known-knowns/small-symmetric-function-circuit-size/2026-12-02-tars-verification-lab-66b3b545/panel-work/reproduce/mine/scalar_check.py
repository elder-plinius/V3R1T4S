import sys
L=[l.split() for l in open(sys.argv[1]) if l.strip()]
n,G,m=map(int,L[0]); names=L[1]; gates=L[2:2+G]; out=L[2+G][0]
bad=0
for k in range(1<<n):
    v={nm:(k>>i)&1 for i,nm in enumerate(names)}
    for o,a,b,tt in gates: v[o]=int(tt[2*v[a]+v[b]])
    if v[out]!=(sum((k>>i)&1 for i in range(n))>=7): bad+=1
print("scalar: inputs",1<<n,"mismatches",bad,"gates",len(gates))
