#!/usr/bin/env python3
"""B(n) <= E ?  with the broadcast tree of a degree-2 vertex 0 fixed (see trees.py).
Every broadcast graph on n=23 vertices with <= 33 edges (resp. 34) has a vertex of degree 2 (degrees are >= 2 and
sum(deg-3) = 2E - 3n < 0); its 5-round broadcast tree is one of the enumerated timed trees.  Vertex labels are the
canonical tree labels, so the remaining label symmetry is gone.
Per-originator constraints for originators 1..n-1 as in bcast_sat.py; originator 0 is covered by the fixed tree.
Option --busy adds the WLOG constraint that an informed vertex with an uninformed neighbour makes a call."""
import sys, json, time, argparse, math
from itertools import combinations
from pathlib import Path
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def fixed_degree_limits(n, tree_edges, cube):
    adjacent = [[] for _ in range(n)]
    for a, b in tree_edges:
        adjacent[a].append(b)
        adjacent[b].append(a)
    minimum = [max(2, len(neighbors)) for neighbors in adjacent]
    for vertex, degree, _ in cube:
        minimum[vertex] = max(minimum[vertex], degree)

    def visit(vertex, parent):
        children = [visit(child, vertex) for child in adjacent[vertex] if child != parent]
        omit = sum(max(without, with_vertex) for without, with_vertex in children)
        take = 1 + sum(without for without, _ in children) if minimum[vertex] == 2 else -n
        return omit, take

    return minimum, visit(0, None)[1]


def small_cut_extras(n, tree_edges, pairs=False, full_connectivity=False):
    adjacent = [[] for _ in range(n)]
    for a, b in tree_edges:
        adjacent[a].append(b)
        adjacent[b].append(a)
    branches = []

    def collect(v, parent):
        subtree = {v}
        for w in adjacent[v]:
            if w != parent:
                subtree.update(collect(w, v))
        if parent is not None:
            branches.append(subtree)
        return subtree

    collect(0, None)

    def extras(side, complement=None):
        if complement is None:
            complement = set(range(n)) - side
        return [(v, w) for v in sorted(side) for w in sorted(complement)
                if (min(v, w), max(v, w)) not in tree_edges]

    for side in branches:
        # In a bridge cut, a source off the bridge endpoint on the smaller
        # side has time to reach at most eight vertices across the bridge.
        # With two crossing edges and a 3..6 vertex side, choose a source off
        # both endpoints. At most 16 vertices can be reached across.
        # A two-vertex side also requires at least three crossing edges by
        # minimum degree two and the independence of degree-two vertices.
        smaller = min(len(side), n - len(side))
        need_two = smaller >= 2 if full_connectivity else (2 if pairs else 3) <= smaller <= 6
        need = 2 if need_two else 1
        if pairs and 4 <= smaller <= 6:
            need = 3
        yield extras(side), need
    if pairs:
        for a, b in combinations(branches, 2):
            side = a ^ b
            smaller = min(len(side), n - len(side))
            if smaller >= 2 and (full_connectivity or smaller <= 6):
                # The symmetric difference crosses exactly the two tree
                # edges defining a and b. Require one further crossing.
                yield extras(side), 2 if 4 <= smaller <= 6 else 1
        for a, b, c in combinations(branches, 3):
            side = a ^ b ^ c
            if 4 <= min(len(side), n - len(side)) <= 6:
                # With at most three crossing edges an origin off all
                # endpoints permits at most one crossing in round two.
                # The other two can reach only four vertices each.
                yield extras(side), 1
    if full_connectivity:
        for removed in range(n):
            components = []
            for neighbor in adjacent[removed]:
                vertices = {neighbor}
                stack = [(neighbor, removed)]
                while stack:
                    v, parent = stack.pop()
                    for w in adjacent[v]:
                        if w != parent:
                            vertices.add(w)
                            stack.append((w, v))
                components.append(vertices)
            if len(components) < 2:
                continue
            # B(23) with at most 33 edges has no cut vertex. Pin component
            # zero on the first side to visit each partition just once.
            for mask in range((1 << (len(components) - 1)) - 1):
                side = set(components[0])
                for index, component in enumerate(components[1:]):
                    if mask & (1 << index):
                        side.update(component)
                complement = set(range(n)) - side - {removed}
                yield extras(side, complement), 1


def rooted_symmetries(n, tree_edges, fixed):
    adjacent = [[] for _ in range(n)]
    for a, b in tree_edges:
        adjacent[a].append(b)
        adjacent[b].append(a)
    children = {}
    shapes = {}

    def visit(v, parent):
        descendants = [w for w in adjacent[v] if w != parent]
        for w in descendants:
            visit(w, v)
        children[v] = sorted(descendants, key=lambda w: (shapes[w], w))
        shapes[v] = (v if v in fixed else -1, tuple(shapes[w] for w in children[v]))

    def swap(a, b, permutation):
        permutation[a], permutation[b] = b, a
        for u, v in zip(children[a], children[b]):
            swap(u, v, permutation)

    visit(0, None)
    for siblings in children.values():
        for a, b in zip(siblings, siblings[1:]):
            if shapes[a] == shapes[b]:
                permutation = list(range(n))
                swap(a, b, permutation)
                yield permutation


def lex_edge_order(cnf, pool, x, edges, permutation, key):
    comparisons = [(x(a, b), x(permutation[a], permutation[b])) for a, b in edges]
    comparisons = [(a, b) for a, b in comparisons if a != b]
    first = []
    for position, (a, b) in enumerate(comparisons):
        cnf.append(first + [-a, b])
        if position + 1 < len(comparisons):
            prefix = pool.id(('lex_prefix', key, position))
            cnf.append(first + [a, b, prefix])
            cnf.append(first + [-a, -b, prefix])
            first = [-prefix]


def build(n, E, tree, busy=False, T=None, lemmas=False, cube=None, distinct=False,
          degree2_schedule=False, degree_structure=False, root_neighborhood=False,
          origins=None, symmetry=False, low_round4=False, tight_edges=False,
          more_cuts=False, canonical_root=False, root_max=None, no_low_to_three=False):
    T = T or math.ceil(math.log2(n))
    if (degree2_schedule or degree_structure) and (not lemmas or n != 23 or T != 5):
        raise ValueError("Degree constraints require n=23, T=5, and lemmas")
    if root_neighborhood and not degree_structure:
        raise ValueError("Root neighborhood constraints require degree structure")
    if low_round4 and (not degree2_schedule or not degree_structure or not distinct):
        raise ValueError("Round-four constraints require distinct calls and both degree options")
    if (more_cuts or canonical_root or no_low_to_three) and not degree_structure:
        raise ValueError("Additional graph constraints require degree structure")
    if canonical_root and (E not in (33, 34) or tight_edges):
        raise ValueError("Use the normal edge bound with a canonical root at E=33 or 34")
    if root_max is not None and not canonical_root:
        raise ValueError("A root maximum requires a canonical root")
    if no_low_to_three and (E != 33 or tight_edges):
        raise ValueError("The degree-two edge restriction requires the normal 33-edge bound")
    origins = range(1, n) if origins is None else tuple(origins)
    pool = IDPool(); cnf = CNF()
    def x(u, v):
        if u > v: u, v = v, u
        return pool.id(('x', u, v))
    for a in range(n):
        for b in range(a+1, n): x(a, b)
    I = lambda s, v, t: pool.id(('I', s, v, t))
    C = lambda s, a, b, t: pool.id(('C', s, a, b, t))
    tree_edges = set((min(c, p), max(c, p)) for c, p, r in tree)
    for (a, b) in tree_edges: cnf.append([x(a, b)])
    nb0 = [b for (a, b) in tree_edges if a == 0]
    for w in range(1, n):
        if w not in nb0: cnf.append([-x(0, w)])
    if symmetry:
        fixed = {v for v, _, _ in (cube or [])}
        edges = list(combinations(range(n), 2))
        for key, permutation in enumerate(rooted_symmetries(n, tree_edges, fixed)):
            lex_edge_order(cnf, pool, x, edges, permutation, key)
    for s in origins:
        for w in range(n):
            cnf.append([I(s, w, 0)] if w == s else [-I(s, w, 0)])
            cnf.append([I(s, w, T)])
        for t in range(1, T+1):
            for a in range(n):
                calls = []
                for b in range(n):
                    if b == a: continue
                    c = C(s, a, b, t); calls.append(c)
                    cnf.append([-c, x(a, b)]); cnf.append([-c, I(s, a, t-1)])
                    cnf.append([-c, -I(s, b, t-1)]); cnf.append([-c, I(s, b, t)])
                cnf.extend(CardEnc.atmost(calls, 1, vpool=pool, encoding=EncType.seqcounter).clauses)
                if busy:
                    for b in range(n):
                        if b != a:
                            # With distinct recipients, require a maximal matching:
                            # an unused caller cannot reach an uncovered recipient.
                            covered_at = t if distinct else t - 1
                            cnf.append([-I(s, a, t-1), -x(a, b), I(s, b, covered_at)] + calls)
            if t < T:   # counting bound: after round t at least ceil(n / 2^(T-t)) vertices are informed
                need = -(-n // (1 << (T - t)))
                cnf.extend(CardEnc.atleast([I(s, w, t) for w in range(n)], need, vpool=pool, encoding=EncType.seqcounter).clauses)
            for w in range(n):
                incoming = [C(s, a, w, t) for a in range(n) if a != w]
                if distinct:
                    cnf.extend(CardEnc.atmost(incoming, 1, vpool=pool, encoding=EncType.seqcounter).clauses)
                cnf.append([-I(s, w, t-1), I(s, w, t)])
                cnf.append([-I(s, w, t), I(s, w, t-1)] + incoming)
    if tight_edges:
        # Root zero already has exactly its tree edges. Outside zero and
        # any fixed-degree vertices, extra edges can be added freely to a
        # broadcast graph until the budget is exhausted.
        locked = {0} | {v for v, _, lower_bound in (cube or []) if not lower_bound}
        if math.comb(n - len(locked), 2) < E:
            raise ValueError("Not enough unrestricted edges to require a filled budget")
        free_edges = [x(a, b) for a, b in combinations(range(1, n), 2)
                      if (a, b) not in tree_edges]
        cnf.extend(CardEnc.equals(free_edges, E - len(tree_edges), vpool=pool,
                                  encoding=EncType.seqcounter).clauses)
    else:
        xs = [x(a, b) for a in range(n) for b in range(a+1, n)]
        cnf.extend(CardEnc.atmost(xs, E, vpool=pool, encoding=EncType.kmtotalizer).clauses)
    for (v, d, ge) in (cube or []):      # degree cube: deg(v) == d, or deg(v) >= d if ge
        inc = [x(v, w) for w in range(n) if w != v]
        enc = CardEnc.atleast(inc, d, vpool=pool, encoding=EncType.seqcounter) if ge else \
              CardEnc.equals(inc, d, vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(enc.clauses)
    if lemmas:
        # Proven consequences (n=23, T=5): every degree is >= 2; a degree-2 vertex calls its two neighbours in
        # rounds 1, 2 and the round-1 recipient needs >= 3 further calls (degree >= 4), the round-2 recipient
        # needs >= 1 further call (degree >= 3).  Hence: degree-2 vertices are pairwise non-adjacent and each has a
        # neighbour of degree >= 4.
        k_limit = 5 if degree_structure else 4
        if degree_structure:
            minimum, independent_limit = fixed_degree_limits(n, tree_edges, cube or ())
        if no_low_to_three:
            k_limit = max(k_limit, 7)
        if canonical_root:
            # At least ceil((3*n-2*E)/2) vertices must attain the
            # degree threshold k of the largest-degree root neighbor:
            # each degree-two vertex needs a neighbor of degree >= k, and
            # such a neighbor has at most deg(v)-1 degree-two neighbors.
            deficit = 3 * n - 2 * E
            high_count = (deficit + 1) // 2
            ceiling = 3 + (independent_limit - deficit) // high_count
            if E == 33:
                ceiling = min(ceiling, 6)  # see campaigns/canonical_root.md
            k_limit = max(k_limit, ceiling + 1)
            if root_max is not None:
                k_limit = max(k_limit, root_max + 1)
        ge = {}
        for w in range(n):
            inc = [x(w, b) for b in range(n) if b != w]
            for k in range(2, k_limit + 1):
                lit = pool.id(('ge', w, k)); ge[w, k] = lit
                # lit -> deg >= k   and   deg >= k -> lit
                cl_atleast = CardEnc.atleast(inc, k, vpool=pool, encoding=EncType.seqcounter)
                # reify via a fresh selector: (lit -> atleast k)
                for c in cl_atleast.clauses: cnf.append([-lit] + c)
                # (atmost k-1) or lit  : add selector for "deg <= k-1"
                cl_atmost = CardEnc.atmost(inc, k - 1, vpool=pool, encoding=EncType.seqcounter)
                for c in cl_atmost.clauses: cnf.append([lit] + c)
            cnf.append([ge[w, 2]])
        for a in range(n):
            for b in range(a+1, n):
                cnf.append([-x(a, b), ge[a, 3], ge[b, 3]])
                if no_low_to_three:
                    cnf.append([-x(a, b), ge[a, 3], ge[b, 4]])
                    cnf.append([-x(a, b), ge[b, 3], ge[a, 4]])
        if no_low_to_three:
            # Without a degree-two to degree-three edge, degree counting
            # gives maximum degree six and n4 >= n6+6. At degree six
            # the only histogram (using L<=13) has 13 degree-two vertices,
            # seven degree-four vertices and a degree-six vertex, and all
            # high vertices have exactly one core neighbor. No degree-four
            # vertex can receive first: it and its round-three child miss
            # round five, as does either its degree-three round-two child
            # or that child's low round-three child. The degree-six vertex
            # alone cannot be first for all 13 origins. The same count
            # excludes n4=6. With n5=0 the viable first receivers exclude
            # n4=7. With n4=8 the degree-three vertices must induce a
            # four-cycle whose opposite-gateway origin cannot reach the
            # 19 vertices outside it. The 7-by-degree-four / 1-by-degree-five
            # profile and the all-degree-four profile with thirteen low
            # vertices are excluded by exhaustive attachment matrices
            # (see campaigns/coverage.md and the saved C++ runs).
            # The remaining profiles are (12,2,9,0) and (13,1,8,1).
            high = [ge[v, 4] for v in range(n)]
            five = [ge[v, 5] for v in range(n)]
            for v in range(n):
                cnf.append([-ge[v, 6]])
            cnf.extend(CardEnc.equals(high, 9, vpool=pool, encoding=EncType.seqcounter).clauses)
            cnf.extend(CardEnc.atmost(five, 1, vpool=pool, encoding=EncType.seqcounter).clauses)
            low_minus_five = [-ge[v, 3] for v in range(n)] + [-lit for lit in five]
            cnf.extend(CardEnc.equals(low_minus_five, n + 12, vpool=pool,
                                      encoding=EncType.seqcounter).clauses)
        for w in range(n):
            ys = []
            for b in range(n):
                if b == w: continue
                y = pool.id(('y', w, b)); ys.append(y)
                cnf.append([-y, x(w, b)]); cnf.append([-y, ge[b, 4]])
            cnf.append([ge[w, 3]] + ys)
        if canonical_root:
            if root_max is not None:
                cnf.append([ge[a, root_max] for a in nb0])
                for a in nb0:
                    cnf.append([-ge[a, root_max + 1]])
            if ceiling < 4:
                cnf.append([])
            else:
                for a in nb0:
                    cnf.append([-ge[a, ceiling + 1]])
                if E == 33 and ceiling == 6:
                    for a, b in ((nb0[0], nb0[1]), (nb0[1], nb0[0])):
                        cnf.append([-ge[a, 6], -ge[b, 4]])
                for k in range(4, ceiling + 1):
                    count = CardEnc.atleast([ge[v, k] for v in range(n)], high_count,
                                            vpool=pool, encoding=EncType.seqcounter)
                    for a in nb0:
                        cnf.extend([[-ge[a, k]] + clause for clause in count.clauses])
                    if k == 4:
                        continue
                    for u in range(1, n):
                        hits = []
                        for v in range(n):
                            if u == v:
                                continue
                            hit = pool.id(('canonical_hit', u, v, k))
                            cnf.extend([[-hit, x(u, v)], [-hit, ge[v, k]]])
                            hits.append(hit)
                        for a in nb0:
                            cnf.append([ge[u, 3], -ge[a, k]] + hits)
        if degree_structure:
            for edges, need in small_cut_extras(n, tree_edges, pairs=more_cuts,
                                               full_connectivity=more_cuts and E <= 33):
                crossing = [x(u, v) for u, v in edges]
                cnf.extend(CardEnc.atleast(crossing, need, vpool=pool,
                                          encoding=EncType.seqcounter).clauses)
            # Each vertex needs a neighbor of degree at least three: even
            # using five degree-two children, the branches cover only 21.
            # A degree-three root with at most one such neighbor needs a
            # degree-four neighbor: the best branch sizes otherwise are
            # 13, 5 and 3, covering only 22 vertices including the root.
            core2 = {}
            high_neighbor = {}
            for a in range(n):
                core_neighbors = []
                high_neighbors = []
                for b in range(n):
                    if b == a:
                        continue
                    for k, neighbors in ((3, core_neighbors), (4, high_neighbors)):
                        y = pool.id(('neighbor_degree', a, b, k))
                        cnf.extend([[-y, x(a, b)], [-y, ge[b, k]], [y, -x(a, b), -ge[b, k]]])
                        neighbors.append(y)
                cnf.append(core_neighbors)
                guard = [ge[a, 4], -ge[a, 3]] + high_neighbors
                core_minimum = CardEnc.atleast(core_neighbors, 2, vpool=pool,
                                              encoding=EncType.seqcounter)
                cnf.extend([guard + clause for clause in core_minimum.clauses])
                if root_neighborhood:
                    core2[a] = pool.id(('two_core_neighbors', a))
                    high_neighbor[a] = pool.id(('high_neighbor', a))
                    cnf.extend([[-core2[a]] + clause for clause in core_minimum.clauses])
                    cnf.append([-high_neighbor[a]] + high_neighbors)
            if root_neighborhood:
                support = {}
                if low_round4:
                    for a in range(n):
                        support[a] = pool.id(('supports_early_four', a))
                        hits = []
                        for b in range(n):
                            if a == b:
                                continue
                            hit = pool.id(('supports_early_four_neighbor', a, b))
                            cnf.extend([[-hit, x(a, b)], [-hit, ge[b, 4]], [-hit, core2[b]]])
                            hits.append(hit)
                        cnf.append([-support[a]] + hits)
                for u in range(n):
                    for a in range(n):
                        if a == u:
                            continue
                        first = pool.id(('y', u, a))
                        if low_round4:
                            # A degree-four first recipient with one core
                            # neighbor spends two idle slots on itself and
                            # its round-three low child. Its sole core
                            # neighbor needs another core neighbor for r3.
                            cnf.append([-first, ge[a, 5], core2[a], support[a]])
                        for b in range(n):
                            if b in (u, a):
                                continue
                            # If u calls a first and b second, a must call
                            # a different degree >= 3 vertex in round two.
                            guard = [-first, -x(u, b), core2[a]]
                            cnf.append(guard + [-x(a, b)])
                            # The two neighbors cannot use their mutual
                            # edge as a broadcast-tree edge from u.
                            triangle = [-first, -x(u, b), -x(a, b)]
                            cnf.append(triangle + [ge[a, 5]])
                            cnf.append(triangle + [ge[b, 4]])
                            # If a has only one eligible core neighbor, its
                            # round-three child loses one of two slack slots.
                            # At most one more slot can be lost by a, b, and
                            # the unique core neighbor, respectively.
                            cnf.append(guard + [ge[a, 5], ge[b, 4]])
                            cnf.append(guard + [ge[a, 5], high_neighbor[a]])
                            cnf.append(guard + [ge[b, 4], high_neighbor[a]])
            degree_two = [-ge[v, 3] for v in range(n)]
            surplus = [max(0, d - 3) for d in minimum]
            excess = sum(surplus)
            minimum_count = 3 * n - 2 * E + excess
            if no_low_to_three:
                minimum_count = max(minimum_count, 12)
            if minimum_count > independent_limit:
                cnf.append([])
            else:
                cnf.extend(CardEnc.atmost(degree_two, independent_limit, vpool=pool,
                                          encoding=EncType.seqcounter).clauses)
                if minimum_count > 0:
                    cnf.extend(CardEnc.atleast(degree_two, minimum_count, vpool=pool,
                                               encoding=EncType.seqcounter).clauses)
                for v in range(n):
                    maximum = 3 + independent_limit - minimum_count + surplus[v]
                    if maximum < n - 1:
                        incident = [x(v, w) for w in range(n) if w != v]
                        cnf.extend(CardEnc.atmost(incident, maximum, vpool=pool,
                                                  encoding=EncType.seqcounter).clauses)
            # The flags below count the first three units of degree above two.
            # Units past those thresholds are also counted when forced.
            degree_units = [ge[v, k] for v in range(n) for k in (3, 4, 5)]
            budget = 2 * E - 2 * n - sum(max(0, d - 5) for d in minimum)
            if budget < 0:
                cnf.append([])
            else:
                cnf.extend(CardEnc.atmost(degree_units, budget, vpool=pool,
                                          encoding=EncType.seqcounter).clauses)
        if degree2_schedule:
            for s in origins:
                # A degree-2 origin must inform its neighbors in rounds 1 and 2.
                degree_at_least_three = ge[s, 3]
                cnf.append([degree_at_least_three]
                           + [C(s, s, v, 2) for v in range(n) if v != s])
                no_round_five = []
                for v in range(n):
                    if v == s:
                        continue
                    # The first recipient needs at least three children.
                    cnf.append([degree_at_least_three, -C(s, s, v, 1), ge[v, 4]])
                    # A degree-2 round-2 recipient's branch has at most five
                    # vertices, which would subtract at least three from 25.
                    cnf.append([degree_at_least_three, -I(s, v, 2), ge[v, 3]])
                    # Any missing eligible non-root call in rounds 2 and 3
                    # would subtract at least four vertices from the full tree.
                    for t in range(2, 5 if low_round4 else 4):
                        cnf.append([degree_at_least_three, -I(s, v, t - 1)]
                                   + [C(s, v, w, t) for w in range(n) if w != v])
                    if low_round4:
                        # A root of degree at most three cannot start with
                        # a degree-two recipient: its total is at most
                        # one root plus branches of sizes 9, 8, and 4.
                        cnf.append([-C(s, s, v, 1), ge[s, 4], ge[v, 3]])
                        if root_neighborhood:
                            # A degree-four root whose sole core neighbor
                            # has degree three must use that neighbor in
                            # round one. Otherwise the capacity is at most
                            # one root plus 9, 7, 3, and 2.
                            cnf.append([-ge[s, 4], ge[s, 5], core2[s],
                                        -x(s, v), -ge[v, 3], ge[v, 4],
                                        C(s, s, v, 1)])
                        for t in (1, 2, 3):
                            short = pool.id(('early_idle', s, v, t))
                            no_round_five.append(short)
                            cnf.append([-I(s, v, t), I(s, v, t - 1), ge[v, 6 - t], short])
                if low_round4:
                    # The otherwise complete tree of a degree-two source has 25
                    # vertices. An idle round-four caller must call in round
                    # five to reach 23 at all. Its call can be moved one round
                    # earlier with the same informed set after round five.
                    # With a full round four, ten of twelve nonroot vertices
                    # must call in round five. A vertex with insufficient
                    # degree after its parent edge and earlier required calls
                    # consumes one of the two allowed idle positions.
                    idle_limit = CardEnc.atmost(no_round_five, 2, vpool=pool,
                                               encoding=EncType.seqcounter)
                    cnf.extend([[degree_at_least_three] + c for c in idle_limit.clauses])
    return cnf, pool

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('n', type=int); ap.add_argument('E', type=int); ap.add_argument('trees', help='indices, e.g. 0-71 or 3,5')
    ap.add_argument('--solver', default='cadical195'); ap.add_argument('--busy', action='store_true')
    ap.add_argument('--dump', default=''); ap.add_argument('--lemmas', action='store_true')
    ap.add_argument('--distinct', action='store_true')
    ap.add_argument('--degree2-schedule', action='store_true')
    ap.add_argument('--tlimit', type=float, default=0); ap.add_argument('--reps', action='store_true')
    ap.add_argument('--cube', default='', help='e.g. 1:4,2:5+  (deg(1)=4, deg(2)>=5)')
    a = ap.parse_args()
    data = Path(__file__).resolve().parent
    trees = json.loads((data / f'trees_{a.n}.json').read_text())
    idx = []
    for part in a.trees.split(','):
        if '-' in part: lo, hi = map(int, part.split('-')); idx += list(range(lo, hi+1))
        else: idx.append(int(part))
    if a.reps:
        reps = set(json.loads((data / f'tree_reps_{a.n}.json').read_text()))
        idx = [i for i in idx if i in reps]
    import threading
    for i in idx:
        t0 = time.time()
        cube = []
        for part in [c for c in a.cube.split(',') if c]:
            v, d = part.split(':'); ge = d.endswith('+'); cube.append((int(v), int(d.rstrip('+')), ge))
        cnf, pool = build(a.n, a.E, trees[i], busy=a.busy, lemmas=a.lemmas,
                          cube=cube, distinct=a.distinct, degree2_schedule=a.degree2_schedule)
        if a.dump:
            cnf.to_file(f'{a.dump}_{a.n}_{a.E}_t{i}.cnf'); print('dumped', i, flush=True); continue
        with Solver(name=a.solver, bootstrap_with=cnf.clauses) as S:
            if a.tlimit:
                timer = threading.Timer(a.tlimit, lambda: S.interrupt()); timer.start()
                r = S.solve_limited(expect_interrupt=True); timer.cancel()
            else:
                r = S.solve()
            dt = time.time() - t0
            if r is None:
                print(f'tree {i}: UNKNOWN (time limit {a.tlimit:.0f}s)', flush=True); continue
            if r:
                m = set(l for l in S.get_model() if l > 0)
                edges = sorted((u, w) for u in range(a.n) for w in range(u+1, a.n) if pool.id(('x', u, w)) in m)
                print(f'tree {i}: SAT ({dt:.1f}s) edges={len(edges)} {edges}', flush=True)
                (data / f'sol_{a.n}_{a.E}_t{i}.json').write_text(
                    json.dumps({'n': a.n, 'E': a.E, 'tree': i, 'edges': edges}))
            else:
                print(f'tree {i}: UNSAT ({dt:.1f}s)', flush=True)
