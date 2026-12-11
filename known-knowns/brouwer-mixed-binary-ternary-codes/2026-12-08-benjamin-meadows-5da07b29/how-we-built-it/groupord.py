#!/usr/bin/env python3
# groupord.py SPEC... : print "order spec" for each orbit_ils spec (closure on (coordinate, symbol) pairs; cap 100000)
import sys
def load(fn):
    t = open(fn).read().split()
    i = t.index("alph"); al = t[i+1]
    qs = []
    for part in al.split(","):
        q, n = part.split("^"); qs += [int(q)] * int(n)
    L = len(qs); h = t.index("H"); g = int(t[h+1]); pos = h + 2; gens = []
    for _ in range(g):
        p = list(map(int, t[pos:pos+L])); mp = t[pos+L:pos+2*L]; pos += 2*L
        gens.append((p, mp))
    return qs, gens
def order(qs, gens):
    pairs = [(j, a) for j, q in enumerate(qs) for a in range(q)]
    idx = {pr: k for k, pr in enumerate(pairs)}
    G = []
    for p, mp in gens:   # image rule y[p_j] = map_j[x_j]: pair (j,a) -> (p_j, map_j[a])
        G.append(tuple(idx[(p[j], int(mp[j][a]))] for (j, a) in pairs))
    e = tuple(range(len(pairs))); seen = {e}; fr = [e]
    while fr and len(seen) < 100000:
        nf = []
        for x in fr:
            for g in G:
                y = tuple(g[x[k]] for k in range(len(x)))
                if y not in seen: seen.add(y); nf.append(y)
        fr = nf
    return len(seen)
for fn in sys.argv[1:]:
    qs, gens = load(fn)
    print(order(qs, gens), fn)
