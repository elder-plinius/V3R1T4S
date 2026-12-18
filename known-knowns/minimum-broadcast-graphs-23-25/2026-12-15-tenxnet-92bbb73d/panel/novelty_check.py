#!/usr/bin/env python3
"""Novelty-panel checks for the claim B(23) <= 33 (object/bcast_n23_e33.json).

Written independently for the novelty review; shares no code with the package.
Python 3.8+, standard library only (networkx, if installed, is used only for an
optional planarity / automorphism cross-check).

Usage, from the package root or from panel/:
    python3 panel/novelty_check.py

What it does
  1. Re-verifies the object hash against INDEX.csv.
  2. Self-tests the broadcast checker against a naive brute force on random small graphs.
  3. Re-checks the object: simple graph, 23 vertices, 33 edges, 5-round broadcast from
     every source, and edge-minimality.
  4. Computes invariants: degree sequence, diameter, radius, girth, bipartiteness,
     triangles, 4-cycles, vertex/edge connectivity, automorphism group order,
     the 13-vertex core left after suppressing degree-2 vertices.
  5. Composition tests against published objects:
     a. object minus any vertex is not a 22-vertex 5-round broadcast graph, so the
        object is not a published (or any) 22-vertex broadcast graph plus one vertex;
     b. G23_35: the 23-vertex broadcast graph drawn in G. Barsky's 2011 thesis, Fig. 28
        (attributed there to Bermond, Hell, Liestman and Peters 1992). As drawn it has
        35 edges (the caption/text says 34). It is a broadcast graph and edge-minimal,
        so it contains no 34- or 33-edge broadcast graph;
     c. G24_36: the 24-vertex 36-edge broadcast graph drawn in the same thesis, Fig. 10
        (Bermond et al. 1992). No vertex deletion gives a 23-vertex broadcast graph, and
        no vertex deletion plus one added edge gives one either;
     d. hypercube / Knoedel comparison: the object is neither regular nor bipartite.

Transcription of the published drawings: the figures were extracted from
Barsky_MCompSc_S2011.pdf (https://spectrum.library.concordia.ca/7474/1/Barsky_MCompSc_S2011.pdf,
sha256 32dc7586302add4092ce0a54f081239b95cbe4f75d7f31f4154a75fe18724803; Fig. 10 on PDF page 39,
Fig. 28 on PDF page 57), vertices were found as filled/hollow discs, and edges by darkness sampling
along every vertex-pair segment, then checked by eye on an overlay. Validation: both transcriptions
are 5-round broadcast graphs (a random misreading would almost surely not be) and the 24-vertex one
has exactly the stated 36 edges.
"""
import hashlib
import json
import os
import random
import sys
from collections import Counter, deque
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OBJ = os.path.join(ROOT, "object", "bcast_n23_e33.json")
INDEX = os.path.join(ROOT, "INDEX.csv")

# Barsky 2011, Fig. 28, relabelled: ring 0..21 clockwise from the top, hub 22.
# Structure: 22-cycle, chords (2j, 2j+5 mod 22) for j = 0..10, hub adjacent to 10 and 21.
G23_35 = (
    [(i, (i + 1) % 22) for i in range(22)]
    + [(2 * j, (2 * j + 5) % 22) for j in range(11)]
    + [(10, 22), (21, 22)]
)
# Barsky 2011, Fig. 10 (24 vertices, 36 edges), labels as transcribed.
G24_36 = [(0, 2), (0, 12), (0, 14), (1, 7), (1, 11), (1, 13), (2, 15), (2, 16), (3, 11),
          (3, 16), (3, 17), (4, 13), (4, 15), (4, 17), (5, 14), (5, 19), (5, 20), (6, 12),
          (6, 18), (6, 20), (7, 18), (7, 19), (8, 16), (8, 22), (8, 23), (9, 15), (9, 21),
          (9, 23), (10, 17), (10, 21), (10, 22), (11, 14), (12, 13), (18, 21), (19, 22), (20, 23)]


# ----------------------------------------------------------------------------- broadcast
def popcount(x):
    return bin(x).count("1")


def adjacency(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u == v:
            raise ValueError("loop")
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def make_checker(n, edges):
    """Return can(s, R): can source s inform all n vertices within R rounds?"""
    adj = adjacency(n, edges)
    full = (1 << n) - 1
    balls = []  # balls[v][r] = bitmask of vertices within distance r of v
    for v in range(n):
        seen = 1 << v
        layers = [seen]
        frontier = seen
        while True:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                f ^= b
                nxt |= adj[b.bit_length() - 1]
            nxt &= ~seen
            if not nxt:
                break
            seen |= nxt
            frontier = nxt
            layers.append(seen)
        balls.append(layers)

    def last_round(informed):
        unin = [v for v in range(n) if not (informed >> v) & 1]
        if len(unin) > popcount(informed):
            return False
        owner = {}

        def augment(v, seen):
            c = adj[v] & informed
            while c:
                b = c & -c
                c ^= b
                u = b.bit_length() - 1
                if u in seen:
                    continue
                seen.add(u)
                if u not in owner or augment(owner[u], seen):
                    owner[u] = v
                    return True
            return False

        return all(augment(v, set()) for v in unin)

    failed = set()

    def rec(informed, left):
        if informed == full:
            return True
        if left == 0 or (popcount(informed) << left) < n:
            return False
        key = (informed, left)
        if key in failed:
            return False
        reach = 0
        m = informed
        while m:
            b = m & -m
            m ^= b
            L = balls[b.bit_length() - 1]
            reach |= L[min(left, len(L) - 1)]
        if reach != full:
            failed.add(key)
            return False
        if left == 1:
            ok = last_round(informed)
            if not ok:
                failed.add(key)
            return ok
        callers = []
        m = informed
        while m:
            b = m & -m
            m ^= b
            u = b.bit_length() - 1
            if adj[u] & ~informed:
                callers.append(u)
        succ = set()

        def enum(i, taken, idle_need):
            # maximal matchings informed -> uninformed: a caller may stay idle only if all of
            # its uninformed neighbours end up called by someone else (superset states dominate)
            if i == len(callers):
                if idle_need & ~taken == 0:
                    succ.add(taken)
                return
            u = callers[i]
            o = adj[u] & ~informed & ~taken
            oo = o
            while oo:
                b = oo & -oo
                oo ^= b
                enum(i + 1, taken | b, idle_need)
            enum(i + 1, taken, idle_need | (adj[u] & ~informed))

        enum(0, 0, 0)
        for s in sorted(succ, key=popcount, reverse=True):
            if rec(informed | s, left - 1):
                return True
        failed.add(key)
        return False

    def can(s, R):
        failed.clear()
        return rec(1 << s, R)

    return can


def failing_sources(n, edges, R=5):
    can = make_checker(n, edges)
    return [s for s in range(n) if not can(s, R)]


def is_broadcast(n, edges, R=5):
    """Early-exit version: True iff every source informs all vertices within R rounds.
    Low-degree sources are tried first because they fail most often."""
    deg = Counter(v for e in edges for v in e)
    can = make_checker(n, edges)
    return all(can(s, R) for s in sorted(range(n), key=lambda v: (deg[v], v)))


def naive_can(n, edges, s, R):
    adj = adjacency(n, edges)
    states = {1 << s}
    for _ in range(R):
        nxt = set()
        for inf in states:
            callers = [u for u in range(n) if (inf >> u) & 1]

            def go(i, taken):
                if i == len(callers):
                    nxt.add(inf | taken)
                    return
                go(i + 1, taken)
                o = adj[callers[i]] & ~inf & ~taken
                while o:
                    b = o & -o
                    o ^= b
                    go(i + 1, taken | b)

            go(0, 0)
        states = nxt
    return ((1 << n) - 1) in states


# ----------------------------------------------------------------------------- invariants
def nbrs(n, edges):
    N = [set() for _ in range(n)]
    for u, v in edges:
        N[u].add(v)
        N[v].add(u)
    return N


def bfs(N, s, removed=frozenset()):
    dist = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for w in N[u]:
            if w not in dist and w not in removed:
                dist[w] = dist[u] + 1
                q.append(w)
    return dist


def connected(N, n, removed_v=frozenset(), removed_e=frozenset()):
    alive = [v for v in range(n) if v not in removed_v]
    if not alive:
        return True
    seen = {alive[0]}
    q = deque([alive[0]])
    while q:
        u = q.popleft()
        for w in N[u]:
            if w in removed_v or w in seen or frozenset((u, w)) in removed_e:
                continue
            seen.add(w)
            q.append(w)
    return len(seen) == len(alive)


def girth(N, n):
    best = None
    for s in range(n):
        dist, par = {s: 0}, {s: -1}
        q = deque([s])
        while q:
            u = q.popleft()
            for w in N[u]:
                if w not in dist:
                    dist[w], par[w] = dist[u] + 1, u
                    q.append(w)
                elif par[u] != w:
                    c = dist[u] + dist[w] + 1
                    best = c if best is None else min(best, c)
    return best


def bipartite(N, n):
    col = {}
    for s in range(n):
        if s in col:
            continue
        col[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in N[u]:
                if w not in col:
                    col[w] = 1 - col[u]
                    q.append(w)
                elif col[w] == col[u]:
                    return False
    return True


def automorphism_count(N, n):
    D = [bfs(N, v) for v in range(n)]
    color = [(len(N[v]), tuple(sorted(Counter(D[v].values()).items()))) for v in range(n)]
    while True:  # colour refinement
        new = [(color[v], tuple(sorted(color[w] for w in N[v]))) for v in range(n)]
        relabel = {c: i for i, c in enumerate(sorted(set(new)))}
        new = [relabel[c] for c in new]
        if len(set(new)) == len(set(color)):
            color = new
            break
        color = new
    size = Counter(color)
    # BFS order, starting each component at a vertex of a smallest colour class, so that every
    # later vertex has an already-mapped neighbour (its anchor) and its image must be adjacent
    # to the anchor's image
    order, seen = [], set()
    for s in sorted(range(n), key=lambda v: (size[color[v]], v)):
        if s in seen:
            continue
        seen.add(s)
        q = deque([s])
        while q:
            u = q.popleft()
            order.append(u)
            for w in sorted(N[u]):
                if w not in seen:
                    seen.add(w)
                    q.append(w)
    pos = {v: i for i, v in enumerate(order)}
    anchor = {}
    for v in order:
        earlier = [w for w in N[v] if pos[w] < pos[v]]
        anchor[v] = min(earlier, key=lambda w: pos[w]) if earlier else None
    count = 0
    mapping = {}
    used = set()

    def bt(i):
        nonlocal count
        if i == n:
            count += 1
            return
        v = order[i]
        cands = sorted(N[mapping[anchor[v]]]) if anchor[v] is not None else range(n)
        for img in cands:
            if img in used or color[img] != color[v]:
                continue
            if all((w in N[v]) == (mapping[w] in N[img]) for w in mapping):
                mapping[v] = img
                used.add(img)
                bt(i + 1)
                del mapping[v]
                used.discard(img)

    bt(0)
    return count


def invariants(n, edges):
    N = nbrs(n, edges)
    deg = [len(N[v]) for v in range(n)]
    ecc = [max(bfs(N, v).values()) for v in range(n)]
    tri = sum(1 for a, b, c in combinations(range(n), 3) if b in N[a] and c in N[a] and c in N[b])
    c4 = sum(len(N[a] & N[b]) * (len(N[a] & N[b]) - 1) // 2 for a, b in combinations(range(n), 2)) // 2
    vconn = 1 if any(not connected(N, n, {v}) for v in range(n)) else (
        2 if any(not connected(N, n, {a, b}) for a, b in combinations(range(n), 2)) else ">=3")
    E = [frozenset(e) for e in edges]
    econn = 1 if any(not connected(N, n, removed_e={e}) for e in E) else (
        2 if any(not connected(N, n, removed_e={e, f}) for e, f in combinations(E, 2)) else ">=3")
    return {
        "n": n, "m": len(edges),
        "degree_counts": dict(sorted(Counter(deg).items())),
        "diameter": max(ecc), "radius": min(ecc),
        "girth": girth(N, n), "bipartite": bipartite(N, n),
        "triangles": tri, "four_cycles": c4,
        "vertex_connectivity": vconn, "edge_connectivity": econn,
        "automorphisms": automorphism_count(N, n),
        "regular": len(set(deg)) == 1,
    }


def suppress_degree_two(n, edges):
    """Repeatedly replace a degree-2 vertex by an edge between its two neighbours."""
    N = nbrs(n, edges)
    alive = set(range(n))
    changed = True
    while changed:
        changed = False
        for v in sorted(alive):
            if len(N[v]) == 2:
                a, b = sorted(N[v])
                if b in N[a]:
                    continue
                for x in (a, b):
                    N[x].discard(v)
                N[a].add(b)
                N[b].add(a)
                N[v] = set()
                alive.discard(v)
                changed = True
                break
    m = sum(len(N[v]) for v in alive) // 2
    return len(alive), m, sorted((len(N[v]) for v in alive), reverse=True)


# ----------------------------------------------------------------------------- main
def main():
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except AttributeError:
        pass
    ok = True

    def report(cond, msg):
        nonlocal ok
        ok = ok and cond
        print(("OK   " if cond else "FAIL ") + msg)

    raw = open(OBJ, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    index_hash = None
    for line in open(INDEX):
        if "bcast_n23_e33.json" in line:
            index_hash = line.strip().split(",")[-1]
    report(digest == index_hash, "object sha256 %s matches INDEX.csv" % digest)

    obj = json.loads(raw)
    n = obj["n"]
    edges = [tuple(e) for e in obj["edges"]]
    simple = (len({frozenset(e) for e in edges}) == len(edges)
              and all(0 <= u < n and 0 <= v < n and u != v for u, v in edges))
    report(n == 23 and len(edges) == 33 and simple, "simple graph, n=%d, m=%d" % (n, len(edges)))

    # checker self-test
    rng = random.Random(20261215)
    tests = mism = 0
    for _ in range(300):
        k = rng.randint(4, 10)
        R = (k - 1).bit_length()
        p = rng.choice([0.25, 0.35, 0.5])
        E = [(i, j) for i in range(k) for j in range(i + 1, k) if rng.random() < p]
        can = make_checker(k, E)
        for s in range(k):
            tests += 1
            mism += can(s, R) != naive_can(k, E, s, R)
    Q4 = [(u, u ^ (1 << b)) for u in range(16) for b in range(4) if u < u ^ (1 << b)]
    report(mism == 0 and not failing_sources(16, Q4, 4) and failing_sources(16, Q4[1:], 4),
           "checker self-test: %d random (graph, source) cases agree with brute force; "
           "Q4 passes in 4 rounds, Q4 minus an edge fails" % tests)

    bad = failing_sources(n, edges, 5)
    report(not bad, "object: every one of the 23 sources informs all vertices within 5 rounds")
    removable = [e for e in edges if is_broadcast(n, [f for f in edges if f != e], 5)]
    report(not removable, "object is edge-minimal (no edge can be deleted; consistent with B(23) >= 33)")

    inv = invariants(n, edges)
    print("     invariants:", json.dumps(inv))
    core = suppress_degree_two(n, edges)
    print("     after suppressing the 10 degree-2 vertices: %d vertices, %d edges, degrees %s" % core)
    try:
        import networkx as nx
        from networkx.algorithms.isomorphism import GraphMatcher
        G = nx.Graph(edges)
        naut = sum(1 for _ in GraphMatcher(G, G).isomorphisms_iter())
        print("     networkx %s cross-check: planar=%s, |Aut|=%d" % (nx.__version__, nx.check_planarity(G)[0], naut))
        report(naut == inv["automorphisms"], "automorphism count agrees with networkx")
    except ImportError:
        print("     (networkx not installed: planarity cross-check skipped)")

    # 5a. object minus a vertex
    from_22 = []
    for w in range(n):
        keep = [v for v in range(n) if v != w]
        lab = {v: i for i, v in enumerate(keep)}
        E = [(lab[u], lab[v]) for u, v in edges if w not in (u, v)]
        if is_broadcast(22, E, 5):
            from_22.append(w)
    report(not from_22, "object minus any one vertex is NOT a 22-vertex 5-round broadcast graph "
                        "(so it is not a 22-vertex broadcast graph, e.g. a B(22)=31 graph, plus a vertex)")

    # 5b. published 23-vertex drawing
    inv23 = invariants(23, G23_35)
    report(not failing_sources(23, G23_35, 5),
           "Barsky Fig. 28 graph (as drawn, %d edges) is a 5-round broadcast graph on 23 vertices" % len(G23_35))
    rem23 = [e for e in G23_35 if is_broadcast(23, [f for f in G23_35 if f != e], 5)]
    report(not rem23, "Barsky Fig. 28 graph is edge-minimal, so it contains no 34- or 33-edge broadcast graph")
    print("     Fig. 28 invariants:", json.dumps(inv23))
    report(max(Counter(v for e in edges for v in e).values()) > max(inv23["degree_counts"]),
           "object has a degree-5 vertex, so it is not a subgraph of the Fig. 28 graph (max degree %d)"
           % max(inv23["degree_counts"]))

    # 5c. published 24-vertex graph
    inv24 = invariants(24, G24_36)
    report(not failing_sources(24, G24_36, 5) and len(G24_36) == 36,
           "Barsky Fig. 10 graph (Bermond et al.) is a 5-round broadcast graph on 24 vertices with 36 edges")
    print("     Fig. 10 invariants:", json.dumps(inv24))
    del_ok, del_plus = [], []
    for w in range(24):
        keep = [v for v in range(24) if v != w]
        lab = {v: i for i, v in enumerate(keep)}
        E = [(lab[u], lab[v]) for u, v in G24_36 if w not in (u, v)]
        if is_broadcast(23, E, 5):
            del_ok.append(w)
        Es = {frozenset(e) for e in E}
        for a, b in combinations(range(23), 2):
            if frozenset((a, b)) not in Es and is_broadcast(23, E + [(a, b)], 5):
                del_plus.append((w, a, b))
    report(not del_ok, "no vertex deletion of the Fig. 10 graph is a 23-vertex broadcast graph (would be 33 edges)")
    report(not del_plus,
           "no vertex deletion plus one added edge of the Fig. 10 graph is a 23-vertex broadcast graph "
           "(24 x 220 = 5280 cases, 34 edges)")

    # 5d. standard families
    report(not inv["regular"] and not inv["bipartite"],
           "object is not regular (not a Knoedel graph or hypercube) and not bipartite (not a subgraph of any hypercube)")

    print("NOVELTY-CHECK:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
