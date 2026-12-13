"""Access the HK ingredients, including full ternary stream and removal rule."""
from hk import *
from functools import lru_cache
@lru_cache(None)
def hk(q):
    return HK(q),json.loads(path(q).read_text())
def code7(q,with_E=True):
    H,d=hk(q);R=q**4;B=q**3
    gone={H.div(H.mul(H.F.neg[1],H.pow(u)),u) for u in H.pts if u not in H.emb}
    assert len(gone)==B
    for b in range(R):
        for a in range(R):
            if b and H.div(a,b) in gone:continue
            yield tuple(q**i+B*H.add(H.mul(a,x),H.mul(b,H.pow(x))) for i,x in enumerate(H.W))
    for r,j in zip(H.pts,d['select']):
        for a,b,x,y,u in d['core']+[d['options'][j]]:
            for s in range(1,q):
                yield (a+B*H.mul(r,H.mul(s,x)),b+B*H.mul(r,H.mul(s,y)),B*r)
    if with_E:
        for x,a,b in d['E']:yield x,B*a,B*b
def write(file,q,n,rows):
    with file.open('w') as out:
        for v in rows:
            print(*(''.join(map(str,digits(a,q,n))) for a in v),file=out)
if __name__=='__main__':
    write(here.parent/'codes/q3_n7_d4_k3.txt',3,7,code7(3))
