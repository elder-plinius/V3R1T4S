#!/usr/bin/env python3
"""Independent checker: broadcast time of a graph from every originator (classical telephone model).
Exhaustive search over call assignments round by round, with the counting bound |informed after round t| * 2^(T-t) >= n.
Usage: check_bcast.py sol.json [T]"""
import sys, json, math
from functools import lru_cache

def can_broadcast(adj, n, s, T):
    full = (1 << n) - 1
    @lru_cache(None)
    def go(inf, t):
        if inf == full: return True
        if t == T: return False
        if bin(inf).count('1') << (T - t) < n: return False
        informed = [v for v in range(n) if inf >> v & 1]
        # choose for each informed vertex at most one uninformed neighbour (distinct targets); maximal matchings suffice
        best = []
        def rec(i, used, new):
            if i == len(informed):
                best.append(new); return
            v = informed[i]
            cand = [w for w in adj[v] if not (inf >> w & 1) and not (used >> w & 1)]
            if not cand:
                rec(i + 1, used, new); return
            for w in cand:
                rec(i + 1, used | 1 << w, new | 1 << w)
        rec(0, 0, 0)
        # every maximal assignment is tried (a vertex with an available target always calls: no loss of generality)
        for new in sorted(set(best), key=lambda x: -bin(x).count('1')):
            if go(inf | new, t + 1): return True
        return False
    return go(1 << s, 0)

if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); n = d['n']; E = d['edges']
    T = int(sys.argv[2]) if len(sys.argv) > 2 else math.ceil(math.log2(n))
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    degs = sorted(len(a) for a in adj)
    bad = [s for s in range(n) if not can_broadcast(adj, n, s, T)]
    print(f'n={n} edges={len(E)} T={T} degree sequence={degs}; originators failing: {bad}')
    print('BROADCAST GRAPH' if not bad else 'NOT a broadcast graph')
