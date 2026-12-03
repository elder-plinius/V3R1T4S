# Independent checker (no shared code): MAJ_13(x)=[x1+..+x13>=7]; B2 two-input gates; count gates.
import sys
lines=[l.split() for l in open(sys.argv[1]) if l.strip()]
n,G,m=map(int,lines[0]); names=lines[1]; body=lines[2:2+G]; outs=[w for l in lines[2+G:] for w in l]
assert len(names)==n==13 and m==1 and len(outs)==1 and len(body)==G
defined=set(names); prog=[]
for l in body:
    assert len(l)==4 and len(l[3])==4 and set(l[3])<=set('01'), l
    out,a,b,tt=l
    assert a in defined and b in defined, ('use before def',l)
    assert out not in defined, ('redefined',out)
    defined.add(out); prog.append((out,a,b,[int(c) for c in tt]))
bad=0
for x in range(1<<13):
    v={nm:(x>>k)&1 for k,nm in enumerate(names)}
    for out,a,b,tt in prog: v[out]=tt[2*v[a]+v[b]]
    want=1 if bin(x).count('1')>=7 else 0
    if v[outs[0]]!=want: bad+=1
print('gates',G,'mismatches',bad,'inputs_checked',1<<13)
print('PASS' if bad==0 else 'FAIL')
