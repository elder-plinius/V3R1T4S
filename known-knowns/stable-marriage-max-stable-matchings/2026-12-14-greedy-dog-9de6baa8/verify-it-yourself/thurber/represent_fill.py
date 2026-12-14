"""Task E, second part: is there a pseudo-Latin instance with EXACTLY the same stable matchings as a given
instance? Construction: keep every order constraint among stable pairs (always acyclic, see REPORT.md), then
add the instance's own order constraints that involve non-stable cells one at a time, skipping a constraint
only if it would close a cycle; number the cells by a topological order; read the matrix as a pseudo-Latin
instance; compare its set of stable matchings with the original one.

  python -I represent_fill.py FILE [FILE ...]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402


def reach(succ, a, b):
    stack, seen = [a], {a}
    while stack:
        x = stack.pop()
        if x == b:
            return True
        for y in succ[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return False


def topo(cells, succ):
    indeg = {c: 0 for c in cells}
    for c in cells:
        for d in succ[c]:
            indeg[d] += 1
    order, stack = [], sorted(c for c in cells if indeg[c] == 0)
    while stack:
        c = stack.pop()
        order.append(c)
        for d in succ[c]:
            indeg[d] -= 1
            if indeg[d] == 0:
                stack.append(d)
    assert len(order) == len(cells)
    return order


for path in sys.argv[1:]:
    inst = T.read_prefs(path)
    n, men, women = inst
    found = []
    c0 = T.count_enum(inst, collect=found)
    orig = set(tuple(m) for m in found)
    pairs = {(m, w) for mt in found for m, w in enumerate(mt)}
    cells = [(i, j) for i in range(n) for j in range(n)]
    succ = {c: set() for c in cells}
    cons = []                                       # all pairwise constraints of the full lists
    for i in range(n):
        for a in range(n):
            for b in range(a + 1, n):
                cons.append(((i, men[i][a]), (i, men[i][b])))
    for j in range(n):
        for a in range(n):
            for b in range(a + 1, n):
                cons.append(((women[j][b], j), (women[j][a], j)))   # less preferred man -> smaller entry
    stable_cons = [(x, y) for x, y in cons if x in pairs and y in pairs]
    other = [(x, y) for x, y in cons if not (x in pairs and y in pairs)]
    for x, y in stable_cons:
        succ[x].add(y)
    dropped = 0
    for x, y in other:
        if reach(succ, y, x):
            dropped += 1
            continue
        succ[x].add(y)
    order = topo(cells, succ)
    val = {c: t + 1 for t, c in enumerate(order)}
    P = [[val[(i, j)] for j in range(n)] for i in range(n)]
    new = T.pl_instance(P)
    found2 = []
    c1 = T.count_enum(new, collect=found2)
    same = set(tuple(m) for m in found2) == orig
    name = "/".join(path.replace("\\", "/").split("/")[-2:])
    print("%s: %d stable matchings; pseudo-Latin completion keeps %d of %d list constraints (%d dropped); "
          "the completion has %d stable matchings; same set of stable matchings: %s"
          % (name, c0, len(cons) - dropped, len(cons), dropped, c1, same))
    if same:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "built",
                           "pl_completion_of_" + os.path.basename(path).replace(".prefs", ".txt"))
        T.write_matrix(out, P, "pseudo-Latin matrix with the same stable matchings as %s (%d)" % (name, c1))
    sys.stdout.flush()
