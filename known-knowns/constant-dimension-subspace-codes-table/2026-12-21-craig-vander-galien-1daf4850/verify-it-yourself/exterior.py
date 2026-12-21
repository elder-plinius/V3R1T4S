"""Verify binary planes via their Plücker coordinates, independent of the search.

In dimension three every nonzero exterior two-vector is decomposable.
The seven nonzero sums of the three pairwise wedges give precisely the
seven lines. A nonzero trivector proves independence and determines
the plane, since GF(2) has only one nonzero scalar.
"""
from itertools import combinations
from pathlib import Path
import json, re, sys

pairs = list(combinations(range(8), 2))
triples = list(combinations(range(8), 3))
index = {pair:i for i,pair in enumerate(pairs)}

def wedge(a,b):
    return sum((a[i]*b[j] ^ a[j]*b[i]) << p for p,(i,j) in enumerate(pairs))

def trivector(ab,c):
    def bit(i,j):
        return (ab >> index[i,j]) & 1
    return sum((bit(i,j)*c[k] ^ bit(i,k)*c[j] ^ bit(j,k)*c[i]) << t
               for t,(i,j,k) in enumerate(triples))

def check(rows,expected):
    planes, lines = set(),set()
    for which,row in enumerate(rows,1):
        if not re.fullmatch(r'[01]{8} [01]{8} [01]{8}',row):
            raise ValueError(('shape',which))
        a,b,c = [list(map(int,word)) for word in row.split()]
        u,v,w = wedge(a,b),wedge(b,c),wedge(c,a)
        p = trivector(u,c)
        if not p: raise ValueError(('rank',which))
        if p in planes: raise ValueError(('duplicate',which))
        planes.add(p)
        for l in (u,v,w,u^v,v^w,w^u,u^v^w):
            if not l or l in lines: raise ValueError(('line',which,l))
            lines.add(l)
    if expected<1 or len(planes)!=expected or len(lines)!=7*expected:
        raise ValueError('wrong count')
    return dict(check='exterior',size=len(planes),lines=len(lines),min_distance_at_least=4)

def selftest():
    x='00000001 00000010 00000100'
    check([x,'00000001 00001000 00010000'],2)
    for kind,bad in (('rank','00000001 00000010 00000011'),
                     ('duplicate','00000011 00000110 00000001'),
                     ('line','00000011 00000010 00001000'),
                     ('shape','00000001 00000010 00000002')):
        try: check([x,bad],2)
        except ValueError as e:
            if e.args[0][0]!=kind: raise
        else: raise RuntimeError('test accepted '+kind)
if __name__=='__main__':
    selftest()
    print(json.dumps(check(Path(sys.argv[1]).read_text('ascii').splitlines(),int(sys.argv[2]))))
