# independent bit-sliced verifier, no shared code
import sys
L=[l.split() for l in open(sys.argv[1]).read().splitlines() if l.strip()]
n,G,m=map(int,L[0]); ins=L[1]; body=L[2:2+G]; tail=L[2+G:]
assert len(body)==G and len(tail)==1 and len(tail[0])==m==1, (len(body),tail)
N=1<<n; F=(1<<N)-1
val={}
for i,nm in enumerate(ins):
    t=0
    for x in range(N):
        if x>>i&1: t|=1<<x
    val[nm]=t
names=set(); types={}
for out,a,b,tt in body:
    assert a in val and b in val and out not in val and len(tt)==4
    A,B=val[a],val[b]; r=0
    for k,(p,q) in enumerate([(F^A,F^B),(F^A,B),(A,F^B),(A,B)]):
        if tt[k]=='1': r|=p&q
    val[out]=r; types[tt]=types.get(tt,0)+1
    assert a!=b, ('same-input gate',out)
tgt=0
for x in range(N):
    if 2*bin(x).count('1')>n: tgt|=1<<x
o=tail[0][0]
print('gates',len(body),'header',G,'types',types,'output',o,'equal',val[o]==tgt)
# liveness
used=set(); st=[o]; d={l[0]:l for l in body}
while st:
    w=st.pop()
    if w in used or w not in d: continue
    used.add(w); st+= [d[w][1],d[w][2]]
print('live gates',len(used))
# degenerate tts
print('degenerate (const/projection) gates',[l[0] for l in body if l[3] in ('0000','1111','0011','1100','0101','1010')])
