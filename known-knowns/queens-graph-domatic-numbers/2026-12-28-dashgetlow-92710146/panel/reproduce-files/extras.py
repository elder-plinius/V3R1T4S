from own import *
T=census()
roots=[tuple(map(int,r.split())) for r in (claim/'data/roots.txt').read_text().splitlines()]
assert len(roots)==len(set(roots))==74
for root in roots:
    assert 84 not in root and len(set(root))==len(root)==56
    assert all(root[i:i+7] in T for i in range(0,56,7))
b=(claim/'data/root-4-8.bin').read_bytes()
S=[tuple(b[i:i+8]) for i in range(0,len(b),8)]
assert len(S)==5164 and sorted(set(S))==S
for t in S:
    assert len(t)==8 and set(t).isdisjoint(roots[4]+(84,))
    validate(t)
print(len(roots),'valid roots,',len(S),'valid eight-sets')
