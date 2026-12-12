# Definition (task): "Telephone model: in each round, every informed vertex may call at most one
# uninformed neighbour along an edge, and each vertex is called at most once."
import json,sys
d=json.load(open(sys.argv[1])); E=int(sys.argv[2]); R=int(sys.argv[3]) if len(sys.argv)>3 else 5
ok=True
def fail(m):
    global ok; ok=False; print("FAIL",m)
n=d['n']
if n!=25: fail(f"n={n}")
edges=d['edges']; S=set()
for e in edges:
    if not(isinstance(e,list) and len(e)==2 and all(type(x) is int for x in e)): fail(f"bad edge {e}");continue
    u,v=e
    if u==v: fail(f"loop {e}")
    if not(0<=u<n and 0<=v<n): fail(f"range {e}")
    k=frozenset(e)
    if k in S: fail(f"multi {e}")
    S.add(k)
if len(edges)!=E or len(S)!=E: fail(f"edges {len(edges)} uniq {len(S)} != {E}")
sch=d['schedules']
if set(sch.keys())!={str(i) for i in range(n)}: fail(f"source keys {sorted(sch.keys())}")
for s in range(n):
    rounds=sch.get(str(s))
    if rounds is None: fail(f"missing {s}");continue
    if len(rounds)>R: fail(f"src {s} {len(rounds)} rounds")
    inf={s}
    for r,calls in enumerate(rounds):
        start=set(inf); callers=set(); callees=set()
        for c in calls:
            if not(isinstance(c,list) and len(c)==2): fail(f"bad call {s} {c}");continue
            u,v=c
            if u not in start: fail(f"src{s} r{r+1} caller {u} uninformed")
            if v in inf or v in callees: fail(f"src{s} r{r+1} callee {v} already informed/called")
            if frozenset((u,v)) not in S: fail(f"src{s} r{r+1} non-edge {c}")
            if u in callers: fail(f"src{s} r{r+1} {u} calls twice")
            if u in callees or v in callers: fail(f"src{s} r{r+1} vertex in two calls")
            callers.add(u); callees.add(v)
        inf|=callees
    if inf!=set(range(n)): fail(f"src {s} informs {len(inf)}")
from collections import Counter
deg=Counter(x for e in edges for x in e)
print("degseq",sorted(Counter(deg[i] for i in range(n)).items()))
print("PASS" if ok else "RESULT FAIL")
