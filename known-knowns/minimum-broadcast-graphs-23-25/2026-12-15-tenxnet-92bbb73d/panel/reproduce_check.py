#!/usr/bin/env python3
"""reproduce_check.py - independent checker (review panel, role: reproduce) for the
claim "minimum-broadcast-graphs-23-25": a simple graph on 23 vertices with 33 edges
and an explicit five-round telephone-model broadcast schedule from every vertex.

Written from the problem definition alone, before reading the package's
verify-it-yourself/ code or its how-we-built-it/ checkers.  Python 3 standard
library only.

Model.  Classical telephone broadcasting: in each round every informed vertex may
call at most one neighbour; every vertex takes part in at most one call per round;
a vertex informed in a round can call from the next round on.  For each source,
start with only that source informed.  In each round every listed pair must be an
edge, the pairs must form a matching, and one endpoint must be informed at the
start of the round and the other not; updates are simultaneous.  All n vertices
must be informed after at most five rounds.

Usage (paths are arguments; files are written only to --outdir / --workdir):
  python3 -I reproduce_check.py check      OBJECT.json [--n 23] [--edges 33] [--rounds 5]
  python3 -I reproduce_check.py index      INDEX.csv          (sha256 of each listed file)
  python3 -I reproduce_check.py selftest   OBJECT.json [--outdir DIR]
  python3 -I reproduce_check.py crosscheck OBJECT.json        (two search methods agree?)
  python3 -I reproduce_check.py pkgcompare PACKAGE_DIR --workdir DIR
      (runs the package's verify-it-yourself/ checkers on variants and subgraphs)
Exit status 0 iff every check passes.
"""

import argparse
import copy
import csv
import hashlib
import json
import os
import random
import sys
import time
from collections import deque

# ---------------------------------------------------------------------------
# strict loading
# ---------------------------------------------------------------------------


def _pairs_no_dup(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate JSON key %r" % (k,))
        out[k] = v
    return out


def _reject_constant(name):
    raise ValueError("non-standard JSON constant %s" % name)


def loads_strict(text):
    """json.loads that rejects duplicate keys and NaN/Infinity."""
    return json.loads(text, object_pairs_hook=_pairs_no_dup,
                      parse_constant=_reject_constant)


def load_strict(path):
    with open(path, "rb") as f:
        raw = f.read()
    return loads_strict(raw.decode("utf-8"))


def is_int(x):
    # JSON true/false load as Python bool, a subclass of int: reject them.
    return type(x) is int


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 16), b""):
            h.update(block)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# graph and schedule validation (straight from the definition)
# ---------------------------------------------------------------------------


def parse_graph(data, n_req, m_req, errs):
    """Validate n and the edge list.  Returns (n, adj) with adj a list of sets,
    or (None, None) if the graph cannot be built at all."""
    if not isinstance(data, dict):
        errs.append("top level is not a JSON object")
        return None, None
    for key in ("n", "edges", "schedules"):
        if key not in data:
            errs.append("missing key %r" % key)
    if "n" not in data or "edges" not in data:
        return None, None
    n = data["n"]
    if not is_int(n) or n < 1:
        errs.append("n is not a positive integer: %r" % (n,))
        return None, None
    if n != n_req:
        errs.append("n = %d, required %d" % (n, n_req))
    edges = data["edges"]
    if not isinstance(edges, list):
        errs.append("edges is not a list")
        return None, None
    adj = [set() for _ in range(n)]
    seen = set()
    for i, e in enumerate(edges):
        if not (isinstance(e, list) and len(e) == 2 and is_int(e[0]) and is_int(e[1])):
            errs.append("edge #%d %r is not a pair of integers" % (i, e))
            continue
        u, v = e
        if not (0 <= u < n and 0 <= v < n):
            errs.append("edge #%d %r has a label outside 0..%d" % (i, e, n - 1))
            continue
        if u == v:
            errs.append("edge #%d %r is a loop" % (i, e))
            continue
        key = (min(u, v), max(u, v))
        if key in seen:
            errs.append("edge #%d %r is a parallel (repeated) edge" % (i, e))
            continue
        seen.add(key)
        adj[u].add(v)
        adj[v].add(u)
    if len(edges) != m_req:
        errs.append("edge list has %d entries, required %d" % (len(edges), m_req))
    if len(seen) != m_req:
        errs.append("%d distinct valid edges, required %d" % (len(seen), m_req))
    return n, adj


def replay(n, adj, source, sched, max_rounds):
    """Replay one explicit schedule from `source` against the definition.
    Returns (errors, caller_first); caller_first is False if some valid call was
    written [uninformed, informed] instead of [caller, callee]."""
    errs = []
    caller_first = True
    if not isinstance(sched, list):
        return ["schedule is not a list of rounds"], caller_first
    if len(sched) > max_rounds:
        errs.append("schedule lists %d rounds, more than %d" % (len(sched), max_rounds))
    informed = [False] * n
    informed[source] = True
    for r, calls in enumerate(sched, start=1):
        if not isinstance(calls, list):
            errs.append("round %d is not a list of calls" % r)
            continue
        busy = set()
        newly = []
        for c in calls:
            if not (isinstance(c, list) and len(c) == 2 and is_int(c[0]) and is_int(c[1])):
                errs.append("round %d: call %r is not a pair of integers" % (r, c))
                continue
            a, b = c
            if not (0 <= a < n and 0 <= b < n):
                errs.append("round %d: call %r has a label outside 0..%d" % (r, c, n - 1))
                continue
            ok = True
            if b not in adj[a]:
                errs.append("round %d: call %r is not an edge of the graph" % (r, c))
                ok = False
            if a == b or a in busy or b in busy:
                errs.append("round %d: call %r uses a vertex that is already in a call "
                            "this round (not a matching)" % (r, c))
                ok = False
            busy.add(a)
            busy.add(b)
            if informed[a] == informed[b]:
                errs.append("round %d: call %r joins two %s vertices"
                            % (r, c, "informed" if informed[a] else "uninformed"))
                ok = False
            if ok:
                if not informed[a]:
                    caller_first = False
                newly.append(b if informed[a] else a)
        for v in newly:          # simultaneous update at the end of the round
            informed[v] = True
    missing = [v for v in range(n) if not informed[v]]
    if missing:
        errs.append("after %d listed rounds these vertices are uninformed: %s"
                    % (len(sched), missing))
    return errs, caller_first


# ---------------------------------------------------------------------------
# exhaustive search from the edge list alone
# ---------------------------------------------------------------------------


def all_pairs_dist(n, adj):
    INF = n + 1
    dist = []
    for s in range(n):
        d = [INF] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if d[v] == INF:
                    d[v] = d[u] + 1
                    q.append(v)
        dist.append(d)
    return dist


class Searcher:
    """Decides, by exhaustive search, whether `source` can inform every vertex
    within `rounds` rounds.  Only sound pruning is used:
      (a) counting: the informed set can at most double per round;
      (b) distance: with k rounds left, every uninformed vertex must lie within
          distance k of the informed set;
      (c) dominance: within one round, a set of newly informed vertices N1 that is
          strictly contained in another achievable set N2 need not be explored
          (telephone broadcasting is monotone: from a superset of informed
          vertices one can imitate any schedule of a subset, skipping calls whose
          callee is already informed);
      (d) the last round is decided exactly by bipartite matching (Kuhn).
    A successful search returns an explicit schedule, which the caller re-checks
    with replay(); an unsuccessful search is a proof of impossibility."""

    def __init__(self, n, adj):
        self.n = n
        self.adj = [sorted(a) for a in adj]
        self.nbr = [sum(1 << v for v in a) for a in adj]
        self.full = (1 << n) - 1
        self.dist = all_pairs_dist(n, adj)
        self.states = 0

    def last_round(self, mask):
        n, adj = self.n, self.adj
        match_of = {}                      # informed u -> uninformed v it calls

        def augment(v, seen):
            for u in adj[v]:
                if (mask >> u) & 1 and u not in seen:
                    seen.add(u)
                    if u not in match_of or augment(match_of[u], seen):
                        match_of[u] = v
                        return True
            return False

        for v in range(n):
            if not (mask >> v) & 1:
                if not augment(v, set()):
                    return None
        return [[u, v] for u, v in sorted(match_of.items())]

    def options(self, mask):
        """All inclusion-maximal sets of vertices that can be newly informed in one
        round from informed set `mask`, each with one witnessing call list.
        Exact: a dynamic programme over the informed vertices (each calls nobody or
        one still-free uninformed neighbour) enumerates every achievable set; the
        future choices depend only on which targets are taken, so deduplicating on
        that set loses nothing.  Non-maximal sets are then dropped (sound by
        monotonicity, see the class docstring)."""
        nbr = self.nbr
        free_all = ~mask & self.full
        reach = {0: []}
        for u in range(self.n):
            if not (mask >> u) & 1:
                continue
            fu = nbr[u] & free_all
            if not fu:
                continue
            new = dict(reach)                       # u makes no call
            for t, calls in reach.items():
                avail = fu & ~t
                while avail:                        # u calls one free neighbour
                    low = avail & -avail
                    t2 = t | low
                    if t2 not in new:
                        new[t2] = calls + [[u, low.bit_length() - 1]]
                    avail ^= low
            reach = new
        maximal = []
        for t in sorted(reach, key=lambda x: -bin(x).count("1")):
            if t and not any(t & m == t for m in maximal):
                maximal.append(t)
        return [(t, reach[t]) for t in maximal]

    def solve(self, source, rounds):
        self.dead = [set() for _ in range(rounds + 1)]
        return self._solve(1 << source, rounds)

    def _solve(self, mask, k):
        self.states += 1
        n = self.n
        if mask == self.full:
            return []
        if k == 0 or (bin(mask).count("1") << k) < n or mask in self.dead[k]:
            return None
        inf = [u for u in range(n) if (mask >> u) & 1]
        for v in range(n):
            if not (mask >> v) & 1 and min(self.dist[u][v] for u in inf) > k:
                self.dead[k].add(mask)
                return None
        if k == 1:
            calls = self.last_round(mask)
            if calls is None:
                self.dead[1].add(mask)
                return None
            return [calls]
        for newmask, calls in self.options(mask):
            rest = self._solve(mask | newmask, k - 1)
            if rest is not None:
                return [calls] + rest
        self.dead[k].add(mask)
        return None


def naive_can_broadcast(n, adj, source, rounds):
    """Definition-level brute force for small graphs: all reachable informed sets,
    round by round, every informed vertex calling nobody or one uninformed
    neighbour, callees distinct.  No pruning, no dominance, no matching shortcut."""
    full = (1 << n) - 1
    layer = {1 << source}
    if full in layer:
        return True
    for _ in range(rounds):
        nxt = set()
        for mask in layer:
            callers = [u for u in range(n) if (mask >> u) & 1]

            def rec(i, new):
                if i == len(callers):
                    nxt.add(mask | new)
                    return
                rec(i + 1, new)
                for v in adj[callers[i]]:
                    if not (mask >> v) & 1 and not (new >> v) & 1:
                        rec(i + 1, new | (1 << v))

            rec(0, 0)
        layer = nxt
        if full in layer:
            return True
    return False


def layered_can_broadcast(n, adj, source, rounds):
    """Second, deliberately less clever decision procedure (used to cross-check
    Searcher): build every informed set reachable after rounds-1 rounds, with no
    dominance, distance or counting pruning, then decide the last round with a
    separately written breadth-first augmenting-path matching.  Returns
    (possible, number of sets before the last round)."""
    nb = [0] * n
    for u in range(n):
        for v in adj[u]:
            nb[u] |= 1 << v
    full = (1 << n) - 1
    layer = {1 << source}
    for _ in range(max(rounds - 1, 0)):
        nxt = set()
        for m in layer:
            reach = {0}
            for u in range(n):
                if (m >> u) & 1:
                    fu = nb[u] & ~m & full
                    if fu:
                        add = set()
                        for t in reach:
                            a = fu & ~t
                            while a:
                                low = a & -a
                                add.add(t | low)
                                a ^= low
                        reach |= add
            for t in reach:
                nxt.add(m | t)
        layer = nxt
    if rounds == 0:
        return full in layer, len(layer)
    for m in layer:
        if m == full or _cover_bfs(n, nb, m):
            return True, len(layer)
    return False, len(layer)


def _cover_bfs(n, nb, m):
    """Is there a matching from informed vertices (bits of m) that covers every
    uninformed vertex?  BFS augmenting paths from each uninformed vertex."""
    mate_l = {}
    for v0 in [v for v in range(n) if not (m >> v) & 1]:
        prev = {}
        q = deque([v0])
        seen_r = {v0}
        seen_l = set()
        end = None
        while q and end is None:
            v = q.popleft()
            for u in range(n):
                if (m >> u) & 1 and (nb[v] >> u) & 1 and u not in seen_l:
                    seen_l.add(u)
                    prev[u] = v
                    if u not in mate_l:
                        end = u
                        break
                    w = mate_l[u]
                    if w not in seen_r:
                        seen_r.add(w)
                        q.append(w)
        if end is None:
            return False
        u = end
        while True:                 # flip the augmenting path
            v = prev[u]
            old = next((x for x, y in mate_l.items() if y == v), None)
            mate_l[u] = v
            if v == v0:
                break
            u = old
    return True


def exhaustive_all_sources(n, adj, rounds):
    """Returns (list of sources that cannot finish, total states, seconds);
    every success is re-verified by replaying the found schedule."""
    s = Searcher(n, adj)
    bad = []
    t0 = time.time()
    for src in range(n):
        sched = s.solve(src, rounds)
        if sched is None:
            bad.append(src)
            continue
        e, _ = replay(n, adj, src, sched, rounds)
        if e:
            raise RuntimeError("internal error: search witness for source %d fails replay: %s"
                               % (src, e[:3]))
    return bad, s.states, time.time() - t0


# ---------------------------------------------------------------------------
# full check of an object
# ---------------------------------------------------------------------------


def check_object(data, n_req=23, m_req=33, rounds_req=5, exhaustive=True, info=None):
    """Returns the list of errors (empty = pass).  Fills `info` if given."""
    errs = []
    info = {} if info is None else info
    n, adj = parse_graph(data, n_req, m_req, errs)
    if n is None:
        return errs
    if "rounds" in data and data["rounds"] != rounds_req:
        errs.append("declared rounds = %r, required %d" % (data["rounds"], rounds_req))
    extra = sorted(set(data) - {"n", "rounds", "edges", "schedules"})
    info["extra_keys"] = extra
    deg = [len(a) for a in adj]
    info["isolated"] = [v for v in range(n) if deg[v] == 0]
    hist = {}
    for d in deg:
        hist[d] = hist.get(d, 0) + 1
    info["degree_sequence"] = " ".join("%d^%d" % (d, hist[d]) for d in sorted(hist))
    dist = all_pairs_dist(n, adj)
    ecc = [max(row) for row in dist]
    info["connected"] = max(ecc) <= n
    info["diameter"] = max(ecc) if info["connected"] else None
    info["radius"] = min(ecc) if info["connected"] else None

    scheds = data.get("schedules")
    good = 0
    all_caller_first = True
    if not isinstance(scheds, list):
        errs.append("schedules is not a list")
    else:
        if len(scheds) != n:
            errs.append("%d schedules listed, need one per source (%d)" % (len(scheds), n))
        for src in range(n):
            if src >= len(scheds):
                errs.append("source %d: no schedule" % src)
                continue
            e, cf = replay(n, adj, src, scheds[src], rounds_req)
            all_caller_first = all_caller_first and cf
            if e:
                errs.extend("source %d: %s" % (src, m) for m in e)
            else:
                good += 1
    info["schedules_valid"] = good
    info["caller_first"] = all_caller_first

    if exhaustive:
        bad, states, secs = exhaustive_all_sources(n, adj, rounds_req)
        info["exhaustive_bad"] = bad
        info["exhaustive_states"] = states
        info["exhaustive_seconds"] = secs
        for src in bad:
            errs.append("edge-list search: source %d cannot inform all vertices within %d rounds"
                        % (src, rounds_req))
    return errs


def cmd_check(args):
    path = args.object
    print("object: %s" % path)
    print("sha256: %s" % sha256_file(path))
    try:
        data = load_strict(path)
    except Exception as exc:                       # noqa: BLE001
        print("FAIL: cannot parse strictly: %s" % exc)
        return 1
    info = {}
    errs = check_object(data, args.n, args.edges, args.rounds, True, info)
    if "degree_sequence" in info:
        print("graph: n=%s, edge entries=%d, required n=%d edges=%d"
              % (data.get("n"), len(data.get("edges", [])), args.n, args.edges))
        print("degree sequence: %s; isolated vertices: %s; connected: %s; diameter: %s; radius: %s"
              % (info["degree_sequence"], info["isolated"] or "none", info["connected"],
                 info["diameter"], info["radius"]))
        print("extra top-level keys: %s" % (info["extra_keys"] or "none"))
        print("explicit schedules valid: %d/%d; every call written [informed, uninformed]: %s"
              % (info["schedules_valid"], data.get("n"), info["caller_first"]))
        if "exhaustive_bad" in info:
            print("edge-list-only exhaustive search: %d/%d sources inform all within %d rounds "
                  "(%d search states, %.2fs; witnesses re-verified by replay); failing: %s"
                  % (data["n"] - len(info["exhaustive_bad"]), data["n"], args.rounds,
                     info["exhaustive_states"], info["exhaustive_seconds"],
                     info["exhaustive_bad"] or "none"))
        if is_int(data.get("n")) and (1 << (args.rounds - 1)) < data["n"]:
            print("note: %d rounds cannot suffice (2^%d = %d < %d), so every source has "
                  "broadcast time exactly %d" % (args.rounds - 1, args.rounds - 1,
                                                 1 << (args.rounds - 1), data["n"], args.rounds))
    for e in errs[:40]:
        print("ERROR: %s" % e)
    if len(errs) > 40:
        print("... %d more errors" % (len(errs) - 40))
    print("RESULT: %s" % ("PASS" if not errs else "FAIL (%d errors)" % len(errs)))
    return 0 if not errs else 1


def cmd_index(args):
    root = os.path.dirname(os.path.abspath(args.index))
    with open(args.index, newline="") as f:
        rows = list(csv.DictReader(f))
    ok = True
    for row in rows:
        p = os.path.join(root, row["file"])
        actual = sha256_file(p)
        same = actual == row["sha256"].strip().lower()
        ok = ok and same
        print("%s: INDEX.csv %s, actual %s -> %s"
              % (row["file"], row["sha256"], actual, "MATCH" if same else "MISMATCH"))
        print("  row: target_id=%s cell=%s value=%s table_value=%s"
              % (row.get("target_id"), row.get("cell"), row.get("value"), row.get("table_value")))
    print("RESULT: %s" % ("PASS" if ok and rows else "FAIL"))
    return 0 if ok and rows else 1


# ---------------------------------------------------------------------------
# self tests
# ---------------------------------------------------------------------------


def g_from_edges(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def hypercube(k):
    n = 1 << k
    return n, [(u, u ^ (1 << i)) for u in range(n) for i in range(k) if u < u ^ (1 << i)]


def validate_search(log):
    """Cross-validate Searcher against the naive brute force and known values."""
    ok = True
    rng = random.Random(20261215)
    compared = 0
    mism = 0
    for _ in range(400):
        n = rng.randint(3, 9)
        p = rng.choice([0.25, 0.35, 0.5, 0.7])
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < p]
        adj = g_from_edges(n, edges)
        for rounds in (2, 3, 4):
            s = Searcher(n, adj)
            for src in range(n):
                a = s.solve(src, rounds)
                b = naive_can_broadcast(n, adj, src, rounds)
                compared += 1
                if (a is not None) != b:
                    mism += 1
                if a is not None and replay(n, adj, src, a, rounds)[0]:
                    mism += 1
    log("  random graphs (n=3..9, rounds 2..4): %d (graph, source, rounds) cases vs naive "
        "brute force, %d disagreements" % (compared, mism))
    ok = ok and mism == 0

    def btime(n, adj, src, cap=40):
        s = Searcher(n, adj)
        for r in range(cap + 1):
            if s.solve(src, r) is not None:
                return r
        return None

    fails = []
    for n in range(3, 14):            # cycles: ceil(n/2)
        adj = g_from_edges(n, [(i, (i + 1) % n) for i in range(n)])
        if any(btime(n, adj, s) != (n + 1) // 2 for s in range(n)):
            fails.append("C%d" % n)
    for n in range(2, 13):            # paths
        adj = g_from_edges(n, [(i, i + 1) for i in range(n - 1)])
        for s in range(n):
            a, b = s, n - 1 - s
            want = max(a, b) if a != b else a + 1
            if btime(n, adj, s) != want:
                fails.append("P%d/%d" % (n, s))
    for n in range(2, 18):            # complete graphs: ceil(log2 n)
        adj = g_from_edges(n, [(u, v) for u in range(n) for v in range(u + 1, n)])
        if btime(n, adj, 0) != (n - 1).bit_length():
            fails.append("K%d" % n)
    for m in range(1, 10):            # stars: m from every vertex
        adj = g_from_edges(m + 1, [(0, i) for i in range(1, m + 1)])
        if btime(m + 1, adj, 0) != m or btime(m + 1, adj, 1) != m:
            fails.append("K1,%d" % m)
    log("  known broadcast times (cycles C3..C13, paths P2..P12, K2..K17, stars): %s"
        % ("all correct" if not fails else "WRONG: %s" % fails))
    ok = ok and not fails

    # Hypercubes are minimum broadcast graphs (B(8)=12, B(16)=32): every vertex
    # broadcasts in k rounds, and deleting any edge must break some vertex.
    for k in (3, 4):
        n, edges = hypercube(k)
        bad, _, _ = exhaustive_all_sources(n, g_from_edges(n, edges), k)
        broken = 0
        for i in range(len(edges)):
            sub = edges[:i] + edges[i + 1:]
            b2, _, _ = exhaustive_all_sources(n, g_from_edges(n, sub), k)
            broken += bool(b2)
        good = (not bad) and broken == len(edges)
        log("  Q%d: all %d vertices broadcast in %d rounds: %s; single-edge deletions that "
            "leave some vertex unable to finish in %d rounds: %d/%d (expected all, since "
            "B(%d)=%d)" % (k, n, k, not bad, k, broken, len(edges), n, len(edges)))
        ok = ok and good
    return ok


def build_variants(base):
    """Corrupted copies of the object (in memory).  Each entry:
    (name, data_or_text, n_req, m_req, expected error substring)."""
    n = base["n"]
    adj = g_from_edges(n, [tuple(e) for e in base["edges"]])
    out = []

    def clone():
        return copy.deepcopy(base)

    # 1. delete an edge used by schedule 0 (claim still says 33 edges)
    d = clone()
    e0 = d["schedules"][0][0][0]
    d["edges"] = [e for e in d["edges"] if sorted(e) != sorted(e0)]
    out.append(("deleted edge %s (32 edges left, claim 33)" % e0, d, n, 33, "required 33"))

    # 2. call to a non-neighbour
    d = clone()
    a, b = d["schedules"][0][0][0]
    x = min(v for v in range(n) if v != a and v not in adj[a])
    d["schedules"][0][0][0] = [a, x]
    out.append(("source 0 round 1: [%d,%d] -> [%d,%d] (non-neighbour)" % (a, b, a, x),
                d, n, 33, "is not an edge"))

    # 3. call by an uninformed vertex
    d = clone()
    a, b = d["schedules"][0][0][0]
    y = min(w for w in adj[b] if w != a)
    d["schedules"][0][0][0] = [y, b]
    out.append(("source 0 round 1: [%d,%d] -> [%d,%d] (caller uninformed)" % (a, b, y, b),
                d, n, 33, "joins two uninformed"))

    # 4. call to an already informed vertex
    d = clone()
    src = 0
    informed = {src}
    done = False
    for r, calls in enumerate(d["schedules"][src]):
        busy = {v for c in calls for v in c}
        if r >= 1 and not done:
            for i, (p, q) in enumerate(calls):
                tgt = [w for w in sorted(adj[p]) if w in informed and w not in busy]
                if tgt:
                    calls[i] = [p, tgt[0]]
                    desc = "source 0 round %d: [%d,%d] -> [%d,%d] (callee already informed)" % (
                        r + 1, p, q, p, tgt[0])
                    done = True
                    break
        for p, q in base["schedules"][src][r]:
            informed.add(p)
            informed.add(q)
    out.append((desc, d, n, 33, "joins two informed"))

    # 5. not a matching: a caller makes a second call in the same round
    d = clone()
    src = 0
    informed = {src}
    done = False
    for r, calls in enumerate(d["schedules"][src]):
        busy = {v for c in calls for v in c}
        if not done:
            for p, q in list(calls):
                free = [w for w in sorted(adj[p]) if w not in informed and w not in busy]
                if free:
                    calls.append([p, free[0]])
                    desc = "source 0 round %d: extra call [%d,%d] while %d also calls %d" % (
                        r + 1, p, free[0], p, q)
                    done = True
                    break
        for p, q in base["schedules"][src][r]:
            informed.add(p)
            informed.add(q)
    out.append((desc, d, n, 33, "not a matching"))

    # 6. a vertex informed in round 1 relays in round 1 (simultaneity)
    d = clone()
    a, b = d["schedules"][0][0][0]
    z = min(w for w in adj[b] if w != a)
    d["schedules"][0][0].append([b, z])
    out.append(("source 0 round 1: newly informed %d also calls %d in round 1" % (b, z),
                d, n, 33, "not a matching"))

    # 7. six rounds: last call of round 5 moved to a round 6
    d = clone()
    last = d["schedules"][0][4].pop()
    d["schedules"][0].append([last])
    out.append(("source 0: call %s moved to a sixth round" % last, d, n, 33,
                "more than 5"))

    # 8. schedule copied from another source
    d = clone()
    d["schedules"][5] = copy.deepcopy(d["schedules"][4])
    out.append(("schedule of source 5 replaced by that of source 4", d, n, 33,
                "source 5:"))

    # 9. one schedule for all sources
    d = clone()
    d["schedules"] = [copy.deepcopy(d["schedules"][0]) for _ in range(n)]
    out.append(("every source given the schedule of source 0", d, n, 33, "source 22:"))

    # 10. missing schedule
    d = clone()
    d["schedules"].pop()
    out.append(("schedule of source 22 removed (22 schedules)", d, n, 33, "no schedule"))

    # 11. parallel edge
    d = clone()
    d["edges"][-1] = [d["edges"][0][1], d["edges"][0][0]]
    out.append(("last edge replaced by %s, a repeat of edge #0" % d["edges"][-1], d, n, 33,
                "parallel"))

    # 12. loop
    d = clone()
    d["edges"][-1] = [5, 5]
    out.append(("last edge replaced by loop [5,5]", d, n, 33, "loop"))

    # 13. label out of range
    d = clone()
    d["edges"][-1] = [n - 1, n]
    out.append(("last edge replaced by [%d,%d] (label out of range)" % (n - 1, n), d, n, 33,
                "outside"))

    # 14. n changed to 24
    d = clone()
    d["n"] = n + 1
    out.append(("n changed to %d" % (n + 1), d, n, 33, "required %d" % n))

    # 15. booleans as labels
    d = clone()
    d["edges"][0] = [False, True]
    out.append(("edge #0 written [false, true]", d, n, 33, "not a pair of integers"))

    # 16. floats as labels
    d = clone()
    d["edges"][0] = [float(d["edges"][0][0]), float(d["edges"][0][1])]
    out.append(("edge #0 written as floats", d, n, 33, "not a pair of integers"))

    # 17. duplicated JSON key (text level)
    txt = json.dumps(base, separators=(",", ":"))
    txt = txt.replace('"edges":', '"edges":[[0,1]],"edges":', 1)
    out.append(("JSON text with a duplicated \"edges\" key", txt, n, 33, "duplicate JSON key"))
    return out


def cmd_selftest(args):
    base = load_strict(args.object)
    lines = []

    def log(s):
        print(s)
        sys.stdout.flush()
        lines.append(s)

    allok = True
    log("[1] validating the exhaustive search")
    t0 = time.time()
    v = validate_search(log)
    log("  -> %s (%.1fs)" % ("OK" if v else "FAILED", time.time() - t0))
    allok = allok and v

    log("[2] the unmodified object must pass")
    e = check_object(base)
    log("  -> %s" % ("accepted (OK)" if not e else "REJECTED: %s" % e[:3]))
    allok = allok and not e

    log("[3] corrupted variants must be rejected (for the expected reason)")
    if args.outdir:
        os.makedirs(args.outdir, exist_ok=True)
    for i, (name, obj, n_req, m_req, want) in enumerate(build_variants(base), start=1):
        if isinstance(obj, str):
            try:
                loads_strict(obj)
                errs = []
            except ValueError as exc:
                errs = [str(exc)]
            text = obj
        else:
            errs = check_object(obj, n_req, m_req, 5, True)
            text = json.dumps(obj, separators=(",", ":"))
        if args.outdir:
            with open(os.path.join(args.outdir, "variant_%02d.json" % i), "w") as f:
                f.write(text)
        hit = any(want in x for x in errs)
        good = bool(errs) and hit
        allok = allok and good
        log("  variant %02d %-62s %s; %d errors; first: %s"
            % (i, name, "REJECTED" if errs else "ACCEPTED (BAD)", len(errs),
               (errs[0] if errs else "-")[:110]))
        if errs and not hit:
            log("    (expected an error containing %r)" % want)

    log("[4] 32-edge subgraphs (every single-edge deletion), claim adjusted to 32 edges")
    n = base["n"]
    edges = [tuple(e) for e in base["edges"]]
    t0 = time.time()
    summary = []
    all_broken = True
    for i, e in enumerate(edges):
        sub = edges[:i] + edges[i + 1:]
        bad, states, _ = exhaustive_all_sources(n, g_from_edges(n, sub), 5)
        summary.append((e, bad, states))
        all_broken = all_broken and bool(bad)
        d = copy.deepcopy(base)
        d["edges"] = [list(x) for x in sub]
        errs = check_object(d, n, 32, 5, False)
        sched_rejected = bool(errs)
        allok = allok and sched_rejected
        if args.outdir and i == 0:
            with open(os.path.join(args.outdir, "subgraph32_minus_%d_%d.json" % e), "w") as f:
                json.dump(d, f, separators=(",", ":"))
        log("  G - %-9s edge-list search: %2d source(s) cannot finish in 5 rounds %s; "
            "explicit schedules rejected: %s"
            % ("{%d,%d}" % e, len(bad), bad if len(bad) <= 6 else str(bad[:6])[:-1] + ", ...]",
               sched_rejected))
    log("  -> every 32-edge subgraph has a source that cannot finish in 5 rounds: %s "
        "(%.1fs)" % (all_broken, time.time() - t0))
    allok = allok and all_broken
    log("SELFTEST RESULT: %s" % ("PASS" if allok else "FAIL"))
    return 0 if allok else 1


def cmd_crosscheck(args):
    """Compare the two decision procedures on the object's graph and on all of its
    single-edge-deleted subgraphs (every source), after validating the second
    procedure against the naive brute force on random small graphs."""
    rng = random.Random(7)
    mism = cases = 0
    for _ in range(300):
        n = rng.randint(3, 9)
        p = rng.choice([0.25, 0.35, 0.5, 0.7])
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < p]
        adj = g_from_edges(n, edges)
        for rounds in (1, 2, 3, 4):
            for src in range(n):
                cases += 1
                if layered_can_broadcast(n, adj, src, rounds)[0] != \
                        naive_can_broadcast(n, adj, src, rounds):
                    mism += 1
    print("layered procedure vs naive brute force on random small graphs: %d cases, "
          "%d disagreements" % (cases, mism))
    base = load_strict(args.object)
    n = base["n"]
    edges = [tuple(e) for e in base["edges"]]
    graphs = [("G (all %d edges)" % len(edges), edges)]
    graphs += [("G - {%d,%d}" % e, edges[:i] + edges[i + 1:]) for i, e in enumerate(edges)]
    t0 = time.time()
    disagreements = 0
    total = 0
    largest = 0
    for name, E in graphs:
        adj = g_from_edges(n, E)
        s = Searcher(n, adj)
        fa, fb = [], []
        for src in range(n):
            a = s.solve(src, 5) is not None
            b, size = layered_can_broadcast(n, adj, src, 5)
            largest = max(largest, size)
            total += 1
            if not a:
                fa.append(src)
            if not b:
                fb.append(src)
            disagreements += a != b
        print("  %-16s failing sources: search %s | layered %s%s"
              % (name, fa or "none", fb or "none", "" if fa == fb else "   <-- DISAGREE"))
    print("compared %d (graph, source) pairs: %d disagreements; up to %d informed sets "
          "enumerated before the last round; %.1fs" % (total, disagreements, largest,
                                                        time.time() - t0))
    ok = mism == 0 and disagreements == 0
    print("CROSSCHECK RESULT: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def cmd_pkgcompare(args):
    """Run the package's own checkers (verify-it-yourself/) on the object, on the
    corrupted variants and on every 32-edge subgraph, and compare with this
    checker.  Input files are written only into --workdir."""
    import subprocess
    root = os.path.abspath(args.package)
    sch = os.path.join(root, "verify-it-yourself", "check_schedules.py")
    exh = os.path.join(root, "verify-it-yourself", "check_exhaustive.py")
    os.makedirs(args.workdir, exist_ok=True)
    base = load_strict(os.path.join(root, "object", "bcast_n23_e33.json"))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")

    def run(script, path, m):
        p = subprocess.run([sys.executable, "-B", script, path, "23", str(m), "5"],
                           capture_output=True, text=True, env=env)
        lines = (p.stdout + p.stderr).strip().splitlines() or [""]
        return p.returncode, lines[-1]

    def write(name, text):
        path = os.path.join(args.workdir, name)
        with open(path, "w") as f:
            f.write(text)
        return path

    ok = True
    path = write("object_copy.json", json.dumps(base, separators=(",", ":")))
    r1, r2 = run(sch, path, 33), run(exh, path, 33)
    print("object: package check_schedules exit %d, check_exhaustive exit %d" % (r1[0], r2[0]))
    ok = ok and r1[0] == 0 and r2[0] == 0
    accepted = []
    for i, (name, obj, n_req, m_req, _) in enumerate(build_variants(base), start=1):
        text = obj if isinstance(obj, str) else json.dumps(obj, separators=(",", ":"))
        path = write("variant_%02d.json" % i, text)
        r1, r2 = run(sch, path, m_req), run(exh, path, m_req)
        rejected = r1[0] != 0 or r2[0] != 0
        if not rejected:
            accepted.append(i)
        print("  variant %02d %-62s package: %s (%s)" % (
            i, name, "REJECTED" if rejected else "ACCEPTED",
            (r1[1] if r1[0] else r2[1])[:70]))
    print("variants rejected by this checker: all; accepted by the package's checkers: %s"
          % (accepted or "none"))
    edges = [tuple(e) for e in base["edges"]]
    same = 0
    for i, e in enumerate(edges):
        sub = edges[:i] + edges[i + 1:]
        d = dict(base, edges=[list(x) for x in sub])
        path = write("minus_%d_%d.json" % e, json.dumps(d, separators=(",", ":")))
        code, last = run(exh, path, 32)
        pkg = json.loads(last.split("source(s) ")[1]) if "source(s) " in last else None
        s = Searcher(base["n"], g_from_edges(base["n"], sub))
        mine = [src for src in range(base["n"]) if s.solve(src, 5) is None]
        same += pkg == mine
    print("32-edge subgraphs: package check_exhaustive failing-source sets identical to "
          "this checker's on %d/%d" % (same, len(edges)))
    ok = ok and same == len(edges)
    print("PKGCOMPARE RESULT: %s" % ("AGREE" if ok else "DISAGREE"))
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("object")
    c.add_argument("--n", type=int, default=23)
    c.add_argument("--edges", type=int, default=33)
    c.add_argument("--rounds", type=int, default=5)
    i = sub.add_parser("index")
    i.add_argument("index")
    s = sub.add_parser("selftest")
    s.add_argument("object")
    s.add_argument("--outdir", default=None)
    x = sub.add_parser("crosscheck")
    x.add_argument("object")
    pc = sub.add_parser("pkgcompare")
    pc.add_argument("package")
    pc.add_argument("--workdir", required=True)
    args = ap.parse_args(argv)
    sys.setrecursionlimit(10000)
    if args.cmd == "check":
        return cmd_check(args)
    if args.cmd == "index":
        return cmd_index(args)
    if args.cmd == "crosscheck":
        return cmd_crosscheck(args)
    if args.cmd == "pkgcompare":
        return cmd_pkgcompare(args)
    return cmd_selftest(args)


if __name__ == "__main__":
    sys.exit(main())
