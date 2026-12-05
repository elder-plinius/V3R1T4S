# Independent checker written from CLAIM.md definition only.
# Format: header 'n G m', input names, G lines 'out in1 in2 tt', tt = f(0,0) f(0,1) f(1,0) f(1,1), then output wire(s).
# MAJ_13(x) = [x1+...+x13 > 13/2], i.e. popcount >= 7.
import sys, itertools, hashlib, collections
path = sys.argv[1]
raw = open(path,'rb').read()
print("sha256", hashlib.sha256(raw).hexdigest())
toks = [l.split() for l in raw.decode().splitlines() if l.strip()]
n, G, m = map(int, toks[0])
names = toks[1]; assert len(names)==n and len(set(names))==n
gates = toks[2:2+G]; outs = toks[2+G:]
assert len(outs)==1 and len(outs[0])==m, ("output section", outs)
outs = outs[0]
N = 1<<n; MASK = (1<<N)-1
# bit-parallel: bit k of wire value = value on input assignment k, x_i = bit (i-1) of k
val = {}
for i,nm in enumerate(names):
    v = 0
    for k in range(N):
        if (k>>i)&1: v |= 1<<k
    val[nm] = v
tts = collections.Counter(); problems=[]
used=set()
for g in gates:
    assert len(g)==4, g
    o,a,b,tt = g
    assert o not in val, ("redefined", o)
    assert a in val and b in val, ("undefined operand (not topological)", g)
    assert len(tt)==4 and set(tt)<= {'0','1'}, g
    if a==b: problems.append(("same operand twice", g))
    f = [int(c) for c in tt]
    # degeneracy: depends on both inputs?
    dep_a = any(f[2*0+y]!=f[2*1+y] for y in (0,1)); dep_b = any(f[2*x+0]!=f[2*x+1] for x in (0,1))
    if not (dep_a and dep_b): problems.append(("degenerate gate", g))
    A,B = val[a],val[b]; nA,nB = A^MASK,B^MASK
    r = 0
    if f[0]: r |= nA&nB
    if f[1]: r |= nA&B
    if f[2]: r |= A&nB
    if f[3]: r |= A&B
    val[o]=r; tts[tt]+=1; used.update([a,b])
out = outs[0]; assert out in val
target = 0
for k in range(N):
    if bin(k).count('1')*2 > n: target |= 1<<k
mism = bin(val[out]^target).count('1')
dead = [g[0] for g in gates if g[0] not in used and g[0]!=out]
print("n",n,"declared G",G,"gate lines",len(gates),"tt counts",dict(tts))
print("problems",problems,"dead gates",dead)
print("inputs_checked",N,"mismatches",mism)
print("PASS" if mism==0 and len(gates)==G and not problems else "FAIL")
