"""Run from claim/. Uses only the witness and comparison boards."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import re


def require(ok, text):
    if not ok:
        raise ValueError(text)


def flatten(grid, k):
    require(len(grid) == 12 and all(len(r) == 12 for r in grid), "shape")
    b = tuple(v for r in grid for v in r)
    require(set(b) == set(range(k)), "labels")
    return b


def adjacent(i, j):
    r, c = divmod(i, 12)
    s, d = divmod(j, 12)
    x, y = r-s, c-d
    return i != j and x*y*(x+y)*(x-y) == 0


V = range(144)
N = [frozenset(j for j in V if adjacent(i, j)) for i in V]


def audit(b):
    """Return monochrome edge count and missing exterior (square, class) count."""
    labels = set(b)
    twice = missing = 0
    for i in V:
        neighbours = Counter(b[j] for j in N[i])
        twice += neighbours[b[i]]
        missing += len(labels.difference(neighbours, [b[i]]))
    return twice // 2, missing


raw = Path("candidates/half19.txt").read_bytes()
rows = [line.split() for line in raw.splitlines()]
require(all(re.fullmatch(rb"0|[1-9][0-9]*", v) for row in rows for v in row), "syntax")
w = flatten([list(map(int, row)) for row in rows], 19)
print("sha256", sha256(raw).hexdigest())
print("sizes by label", [w.count(t) for t in range(19)])
print("edges", sum(map(len,N)) // 2, "exterior tests", len(V)*18)
print("candidate conflicts, misses", audit(w))
require(audit(w) == (0,0), "invalid certificate")

for name, grid in json.loads(Path("sources/comparison.json").read_text()).items():
    if len(grid) != 12:
        continue
    k = len(set(v for row in grid for v in row))
    result = audit(flatten(grid, k))
    print(name, k, "labels, conflicts, misses", result)
    require(k <= 18 or result != (0,0), "prior idomatic improvement")

# A size-preserving control. After swapping unlike labels only their two
# class tests can change. Check independence and maximality separately.
parts = [frozenset(i for i in V if w[i] == t) for t in range(19)]
def flags(group):
    attacked = frozenset().union(*(N[i] for i in group))
    return group.isdisjoint(attacked), len(attacked | group) == 144

counts = Counter()
for i,j in combinations(V, 2):
    if w[i] == w[j]:
        continue
    a = flags(parts[w[i]] ^ {i,j})
    b = flags(parts[w[j]] ^ {i,j})
    counts[(a[0] and b[0], a[1] and b[1])] += 1
print("swaps", sum(counts.values()), "by (independent, dominating)", sorted(counts.items()))
