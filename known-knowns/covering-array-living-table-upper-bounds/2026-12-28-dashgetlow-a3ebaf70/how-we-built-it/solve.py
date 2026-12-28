"""First feasible complementary schedule. Run from the root of this run."""
from pathlib import Path
from itertools import combinations,product
import sys
sys.path.insert(0,'attempts/geometry/code')
from design import collide,edges,pairs,copies,write
H=range(7)
free=[sum(1<<h for h in H if i not in collide[h]) for i in copies]
order=sum(pairs,())
steps=0
def solve(W):
    global steps
    if len(W)==11:return W
    i=order[len(W)-1]
    # Global complementation of any single code column preserves the constraints.
    anchor=free[i]&-free[i]
    for w in range(128):
        if w&~free[i] or w&anchor:continue
        steps+=1
        for j,v in W.items():
            common=free[i]&free[j]
            if ((w^v)&common) in (0,common):break
            if (j,i) in edges:
                if len({(w>>h&1,v>>h&1) for h in H if common>>h&1})!=4:break
        else:
            res=solve({**W,i:w})
            if res is not None:return res
W=solve({10:0})
assert W is not None
# Verify all orientation targets directly in the punctured words.
checks=0
for U in list(combinations(copies,2))+[(a,b,10) for a,b in edges]:
    seen={tuple((W[i]>>h&1)^y for i in U) for h in H for y in [0,1] if set(U).isdisjoint(collide[h])}
    assert seen==set(product([0,1],repeat=len(U)))
    checks+=len(seen)
masks=[W[i] for i in copies]
print('trials',steps,'orientation checks',checks,'words',masks,flush=True)
dest=Path('attempts/ports/result')
dest.mkdir()
(dest/'words.txt').write_text(' '.join(map(str,masks))+'\n')
Path('STOP-SEARCH').write_text('First feasible schedule. Verification only.\n')
write(dest/'array.txt',masks,True)
