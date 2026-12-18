#!/usr/bin/env python3
"""Check a claimed broadcast graph together with its explicit telephone-model schedules.

Written from the definition of bank target minimum-broadcast-graphs-23-25: a simple graph on n labelled
vertices with the claimed number of edges and, for every source, an explicit schedule of at most five rounds.
In each round every listed pair must be an edge, the pairs must form a matching, one endpoint of each pair
must be informed at the start of the round and the other not, and all updates of a round are simultaneous.
After the last round all n vertices must be informed.

Usage: check_schedules.py OBJECT.json N EDGES MAX_ROUNDS      (Python standard library only)
"""
import json
import sys


def fail(message):
    print("check_schedules: FAIL: " + message)
    sys.exit(1)


def no_duplicate_keys(pairs):
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)):
        fail("duplicate JSON key in %r" % keys)
    return dict(pairs)


def is_label(value, n):
    return type(value) is int and 0 <= value < n


def main():
    path, n_claim, m_claim, max_rounds = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    with open(path) as handle:
        data = json.load(handle, object_pairs_hook=no_duplicate_keys)
    n = data.get("n")
    if type(n) is not int or n != n_claim:
        fail("n is %r, expected %d" % (n, n_claim))
    edges = set()
    for edge in data.get("edges", []):
        if not isinstance(edge, list) or len(edge) != 2 or not all(type(v) is int for v in edge):
            fail("malformed edge %r" % (edge,))
        a, b = edge
        if not (is_label(a, n) and is_label(b, n)):
            fail("edge %r has a vertex outside 0..%d" % (edge, n - 1))
        if a == b:
            fail("loop at vertex %d" % a)
        key = (min(a, b), max(a, b))
        if key in edges:
            fail("parallel edge %r" % (key,))
        edges.add(key)
    if len(edges) != m_claim:
        fail("%d edges, expected %d" % (len(edges), m_claim))
    schedules = data.get("schedules")
    if not isinstance(schedules, list) or len(schedules) != n:
        fail("expected one schedule for each of the %d sources" % n)
    for source, schedule in enumerate(schedules):
        if not isinstance(schedule, list) or len(schedule) > max_rounds:
            fail("source %d: %d rounds, at most %d allowed" % (source, len(schedule), max_rounds))
        informed = {source}
        for number, calls in enumerate(schedule, 1):
            if not isinstance(calls, list):
                fail("source %d round %d: malformed round" % (source, number))
            busy, newly = set(), set()
            for pair in calls:
                if not isinstance(pair, list) or len(pair) != 2 or not all(is_label(v, n) for v in pair):
                    fail("source %d round %d: malformed call %r" % (source, number, pair))
                u, v = pair
                if (min(u, v), max(u, v)) not in edges:
                    fail("source %d round %d: %d-%d is not an edge" % (source, number, u, v))
                if u in busy or v in busy:
                    fail("source %d round %d: the calls do not form a matching" % (source, number))
                busy.update((u, v))
                if (u in informed) == (v in informed):
                    fail("source %d round %d: call %d-%d does not join an informed and an uninformed vertex"
                         % (source, number, u, v))
                newly.add(v if u in informed else u)
            informed |= newly
        if len(informed) != n:
            fail("source %d: only %d of %d vertices informed" % (source, len(informed), n))
    print("check_schedules: OK: simple graph, n=%d, %d edges, every source informs all vertices within %d rounds"
          % (n, len(edges), max_rounds))


if __name__ == "__main__":
    main()
