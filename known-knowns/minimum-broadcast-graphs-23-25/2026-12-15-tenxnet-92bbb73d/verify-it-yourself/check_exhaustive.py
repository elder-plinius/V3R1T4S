#!/usr/bin/env python3
"""Decide from the edge list alone, by exhaustive search, that every vertex can inform all others within
MAX_ROUNDS rounds of the classical telephone model. The schedules in the object are ignored.

In each round every informed vertex calls at most one uninformed neighbour and every uninformed vertex is
called at most once. It suffices to try the assignments in which a vertex stays idle only when all of its
uninformed neighbours are already called in that round, because informing more vertices never hurts.
Informed sets that cannot finish are memoized.

Usage: check_exhaustive.py OBJECT.json N EDGES MAX_ROUNDS      (Python standard library only)
"""
import json
import sys
from functools import lru_cache


def fail(message):
    print("check_exhaustive: FAIL: " + message)
    sys.exit(1)


def no_duplicate_keys(pairs):
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)):
        fail("duplicate JSON key in %r" % keys)
    return dict(pairs)


def can_broadcast(neighbours, n, source, rounds):
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def go(informed, left):
        if informed == full:
            return True
        if left == 0 or bin(informed).count("1") << left < n:
            return False
        callers = [v for v in range(n) if informed >> v & 1 and neighbours[v] & ~informed]
        results = set()

        def assign(index, called):
            if index == len(callers):
                results.add(called)
                return
            options = neighbours[callers[index]] & ~informed & ~called
            if not options:
                assign(index + 1, called)
                return
            while options:
                bit = options & -options
                options ^= bit
                assign(index + 1, called | bit)

        assign(0, 0)
        return any(go(informed | called, left - 1) for called in sorted(results, key=lambda c: -bin(c).count("1")))

    return go(1 << source, rounds)


def main():
    path, n_claim, m_claim, max_rounds = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    with open(path) as handle:
        data = json.load(handle, object_pairs_hook=no_duplicate_keys)
    n = data.get("n")
    if type(n) is not int or n != n_claim:
        fail("n is %r, expected %d" % (n, n_claim))
    raw = data.get("edges")
    if not isinstance(raw, list) or not all(isinstance(e, list) and len(e) == 2 and all(type(v) is int for v in e)
                                            for e in raw):
        fail("edges must be a list of pairs of integers")
    edges = {(min(a, b), max(a, b)) for a, b in raw}
    if len(edges) != len(raw) or len(edges) != m_claim or any(a == b for a, b in edges):
        fail("not a simple graph with %d edges" % m_claim)
    if any(not (0 <= a < n and 0 <= b < n) for a, b in edges):
        fail("vertex outside 0..%d" % (n - 1))
    neighbours = [0] * n
    for a, b in edges:
        neighbours[a] |= 1 << b
        neighbours[b] |= 1 << a
    bad = [s for s in range(n) if not can_broadcast(neighbours, n, s, max_rounds)]
    if bad:
        fail("no %d-round broadcast from source(s) %s" % (max_rounds, bad))
    print("check_exhaustive: OK: every one of the %d vertices informs all others within %d rounds" % (n, max_rounds))


if __name__ == "__main__":
    main()
