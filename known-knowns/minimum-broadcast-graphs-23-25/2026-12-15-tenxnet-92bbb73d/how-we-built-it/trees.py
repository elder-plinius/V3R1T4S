#!/usr/bin/env python3
"""Enumerate timed broadcast trees (classical model) of a degree-2 originator that inform exactly n vertices in T rounds.
A vertex informed at time t calls at a subset R of rounds {t+1..T} (each call informs a new child at that round).
Root (time 0) calls exactly at rounds 1 and 2 (degree 2; rounds {1,2} are forced for n > 1 + 2^(T-1) + 2^(T-3)).
Trees are returned as lists of (child, parent, round) with vertices labelled in order of (time, parent label, round)."""
import itertools, sys, json
from functools import lru_cache

T = 5
@lru_cache(None)
def sub(t):
    """all subtrees (as nested tuples) for a vertex informed at time t: tuple of (round, subtree)"""
    out = []
    rounds = list(range(t+1, T+1))
    for k in range(len(rounds)+1):
        for R in itertools.combinations(rounds, k):
            kids = [sub(r) for r in R]
            for combo in itertools.product(*kids):
                out.append(tuple(zip(R, combo)))
    return out
def size(tr): return 1 + sum(size(c) for _, c in tr)

def trees(n):
    res = []
    for a in sub(1):
        sa = size(a)
        for b in sub(2):
            if 1 + sa + size(b) == n:
                res.append(((1, a), (2, b)))
    return res

def label(root_children):
    # BFS by informing time; returns list of (v, parent, round)
    edges = []; queue = [(0, 0, root_children)]  # (label, time, children)
    nxt = 1; order = []
    items = [(r, 0, c) for r, c in root_children]
    # process by round
    pending = [(0, 0, root_children)]
    nodes = {0: (0, root_children)}
    frontier = [(0, 0, root_children)]
    allnodes = [(0, 0, root_children)]
    calls = []
    for rnd in range(1, T+1):
        new = []
        for lab, t, ch in sorted(allnodes, key=lambda z: z[0]):
            for r, c in ch:
                if r == rnd:
                    calls.append((nxt, lab, rnd)); new.append((nxt, rnd, c)); nxt += 1
        allnodes += new
    return calls

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 23
    ts = trees(n)
    out = [label(t) for t in ts]
    print(n, 'timed trees:', len(out))
    json.dump(out, open(f'trees_{n}.json', 'w'))
    for c in out[:2]: print(c)
