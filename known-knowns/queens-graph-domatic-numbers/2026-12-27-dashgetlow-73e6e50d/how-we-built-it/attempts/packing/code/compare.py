from pathlib import Path
from itertools import combinations
import struct,hashlib,sys
from collections import Counter
p=Path('attempts/packing')
data=Path('data/n12-k7.bin').read_bytes()
assert data==Path('data/pivot-12-7.bin').read_bytes()
teams=[tuple(data[i:i+7]) for i in range(0,len(data),7)]
assert len(set(teams))==len(teams)==840
g=[sum(1<<x for x in a) for a in teams]
index={t:i for i,t in enumerate(teams)}
def move(q,h):
 a,b=divmod(q,12)
 if h&1:a=11-a
 if h&2:b=11-b
 if h&4:a,b=b,a
 return 12*a+b
maps=[[index[tuple(sorted(move(x,h) for x in a))] for a in teams] for h in range(8)]
def orbit(r):return {tuple(sorted(t[i] for i in r)) for t in maps}
def digest(x):return hashlib.sha256(b''.join(struct.pack('<16H',*r) for r in sorted(x))).hexdigest()
small={tuple(sorted(map(int,r.split()))) for r in (p/'tiny.txt').open()}
expected={(i,j,k) for i,j,k in combinations(range(190),3) if not (g[i]&g[j] or (g[i]|g[j])&g[k])}
assert small==expected
print('tiny triples independently checked',len(expected),flush=True)
A=set();sizes=Counter();n=0
for r in struct.iter_unpack('<16i',(p/'A16.bin').read_bytes()):
 n+=1
 m=0
 for i in r:assert not m&g[i];m|=g[i]
 if tuple(sorted(r)) in A:continue
 x=orbit(r);sizes[len(x)]+=1;A.update(x)
print('A rows',n,'orbits',sum(sizes.values()),'orbit sizes',sizes,'expanded',len(A),'sha256',digest(A),flush=True)
B=set();maskset=set()
for line in (p/'B16.txt').open():
 r=tuple(sorted(map(int,line.split())))
 assert len(r)==16 and r not in B
 B.add(r);m=0
 for i in r:assert not m&g[i];m|=g[i]
 maskset.add(m)
print('B rows',len(B),'distinct unions',len(maskset),'sha256',digest(B))
print('A only',len(A-B),'B only',len(B-A))
assert A==B
print('exact equality')
