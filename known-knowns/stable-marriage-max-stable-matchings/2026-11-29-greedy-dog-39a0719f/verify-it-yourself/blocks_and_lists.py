#!/usr/bin/env python3
"""Two checks on an explicit list of stable matchings of an instance.

  blocks_and_lists.py INSTANCE LIST [EXPECTED_COUNT]

LIST has one matching per line: "w1 w2 ... wn" = the woman of man 1, of man 2, ...

A. List check (no search): every line is a permutation, has no blocking pair by the definition, and no two
   lines are equal. Prints the number of distinct stable matchings in the list.

B. Composition patterns, read off the stable pairs (the pairs (m, w) that occur in at least one matching of
   the list; this needs the list to be complete, which the counters establish separately). For every person,
   the stable partners are put in that person's order of preference ("stable list").
   B1. Direct sum. If the instance is the disjoint union of two smaller instances, no stable pair joins the
       two parts, so the bipartite graph of stable pairs is disconnected. A connected graph rules it out.
   B2w. Weak twin test (first version, kept for the record). In a product with an order-2 instance every
       person has a twin with the same SET of stable partners. This is necessary but very weak: when most
       people have everybody as a stable partner it holds trivially. "present" here proves nothing.
   B2a. Doubling H[K2]. In the lexicographic product the two copies (w,1), (w,2) of a woman are adjacent in
       every man's list, and both or neither are stable partners of a given man. So every stable list has
       even length and its entries at positions (1,2), (3,4), ... are couples, and these couples are the
       same pairing of all the women for every man; likewise with men and women exchanged. If the couples
       read off the stable lists do not form one consistent pairing on each side, the instance is not a
       doubling (not even after renaming people or changing entries that are in no stable matching).
   B2b. The other product K2[H]. Every man ranks all the women of one copy of H before all the women of the
       other, and has the same stable partners in both copies. So every stable list has even length, its
       first half lies in one copy and its second half in the other: the women can be 2-coloured, half
       and half, so that every man's stable list is one colour followed by the other; likewise with the
       sides exchanged. If no such colouring exists, the instance is not K2[H].
   All are necessary patterns only. B2a and B2b are validated in this run on products built with lexprod.py
   (closure_audit.py: every H[K2] must show B2a, every K2[H] must show B2b).
"""
import sys


def read_instance(path):
    rows = [[int(x) for x in ln.split()] for ln in open(path, encoding="utf-8")
            if ln.strip() and not ln.lstrip().startswith("#")]
    if len(rows[0]) == 1 and len(rows) % 2 == 1:
        rows = rows[1:]
    n = len(rows) // 2
    return n, rows[:n], rows[n:]


def list_check(n, men, women, matchings):
    mrank = [{w: i for i, w in enumerate(r)} for r in men]
    wrank = [{m: i for i, m in enumerate(r)} for r in women]
    full = list(range(1, n + 1))
    bad = 0
    for line_no, mt in enumerate(matchings, 1):
        if sorted(mt) != full:
            print("line %d is not a perfect matching" % line_no)
            bad += 1
            continue
        hus = {w: m for m, w in enumerate(mt, 1)}
        blocking = [(m, w) for m in full for w in full
                    if w != mt[m - 1] and mrank[m - 1][w] < mrank[m - 1][mt[m - 1]]
                    and wrank[w - 1][m] < wrank[w - 1][hus[w]]]
        if blocking:
            print("line %d has blocking pair %s" % (line_no, blocking[0]))
            bad += 1
    distinct = len(set(tuple(m) for m in matchings))
    return bad, distinct


def stable_lists(n, men, women, matchings):
    """Stable partners (1-based) of every man and woman, in the order of that person's preference list."""
    pm = [set() for _ in range(n)]
    pw = [set() for _ in range(n)]
    for mt in matchings:
        for m, w in enumerate(mt, 1):
            pm[m - 1].add(w)
            pw[w - 1].add(m)
    lm = [[w for w in men[m] if w in pm[m]] for m in range(n)]
    lw = [[m for m in women[w] if m in pw[w]] for w in range(n)]
    return lm, lw


def connected(n, lm):
    by_w = {}
    for m, lst in enumerate(lm):
        for w in lst:
            by_w.setdefault(w, []).append(m)
    seen_m, seen_w, stack = {0}, set(), [("m", 0)]
    while stack:
        side, x = stack.pop()
        if side == "m":
            for w in lm[x]:
                if w not in seen_w:
                    seen_w.add(w)
                    stack.append(("w", w))
        else:
            for m in by_w[x]:
                if m not in seen_m:
                    seen_m.add(m)
                    stack.append(("m", m))
    return len(seen_m) == n and len(seen_w) == n


def lonely(lists):
    sets = [frozenset(l) for l in lists]
    return sum(sets.count(s) == 1 for s in sets)


def couples_consistent(n, lists):
    """B2a for one side: positions (1,2), (3,4), ... of every stable list give one pairing of the other side."""
    mate = {}
    for lst in lists:
        if len(lst) % 2:
            return False
        for a, b in zip(lst[0::2], lst[1::2]):
            if mate.setdefault(a, b) != b or mate.setdefault(b, a) != a:
                return False
    return len(mate) == n


def halves_colourable(n, lists):
    """B2b for one side: a half-and-half 2-colouring with every stable list = one colour, then the other."""
    if n % 2:
        return False
    parent = list(range(2 * n + 2))      # node 2x = "x has colour 0", 2x+1 = "x has colour 1"

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def same(a, b):
        parent[find(2 * a)] = find(2 * b)
        parent[find(2 * a + 1)] = find(2 * b + 1)

    def differ(a, b):
        parent[find(2 * a)] = find(2 * b + 1)
        parent[find(2 * a + 1)] = find(2 * b)

    for lst in lists:
        if len(lst) % 2 or not lst:
            return False
        h = len(lst) // 2
        first, second = lst[:h], lst[h:]
        for x in first[1:]:
            same(first[0], x)
        for x in second[1:]:
            same(second[0], x)
        differ(first[0], second[0])
    for x in range(1, n + 1):
        if find(2 * x) == find(2 * x + 1):
            return False
    # components can be flipped independently; is some choice half and half?
    comp = {}
    for x in range(1, n + 1):
        r0, r1 = find(2 * x), find(2 * x + 1)
        key = min(r0, r1)
        comp.setdefault(key, [0, 0])[0 if r0 == key else 1] += 1
    reachable = {0}
    for a, b in comp.values():
        reachable = {t + a for t in reachable} | {t + b for t in reachable}
    return n // 2 in reachable


def patterns(n, men, women, matchings, quiet=False):
    lm, lw = stable_lists(n, men, women, matchings)
    res = {
        "pairs": sum(len(l) for l in lm),
        "connected": connected(n, lm),
        "lonely_men": lonely(lm), "lonely_women": lonely(lw),
        "b2a": couples_consistent(n, lm) and couples_consistent(n, lw),
        "b2b": halves_colourable(n, lm) and halves_colourable(n, lw),
    }
    if not quiet:
        print("stable pairs: %d; lengths of the men's stable lists: %s" % (res["pairs"], sorted(len(l) for l in lm)))
        print("B1  direct sum: stable-pair graph is %s -> %s"
              % ("connected" if res["connected"] else "DISCONNECTED",
                 "ruled out" if res["connected"] else "PATTERN PRESENT"))
        weak = not (res["lonely_men"] or res["lonely_women"])
        print("B2w weak twin test: men without a twin %d, women without a twin %d -> %s"
              % (res["lonely_men"], res["lonely_women"],
                 "present (proves nothing, see the docstring)" if weak else "product with an order-2 instance ruled out"))
        print("B2a doubling H[K2] (consistent adjacent couples on both sides): %s"
              % ("PATTERN PRESENT" if res["b2a"] else "ruled out"))
        print("B2b product K2[H] (stable lists split half and half by a 2-colouring, both sides): %s"
              % ("PATTERN PRESENT" if res["b2b"] else "ruled out"))
    return res


def main():
    n, men, women = read_instance(sys.argv[1])
    matchings = [[int(x) for x in ln.split()] for ln in open(sys.argv[2], encoding="utf-8") if ln.strip()]
    bad, distinct = list_check(n, men, women, matchings)
    print("list check: %d lines, %d rejected, %d distinct stable matchings" % (len(matchings), bad, distinct))
    status = 0
    if bad:
        status = 1
    if len(sys.argv) > 3 and distinct != int(sys.argv[3]):
        print("MISMATCH with expected count %s" % sys.argv[3])
        status = 1
    if not bad:
        patterns(n, men, women, matchings)
    return status


if __name__ == "__main__":
    sys.exit(main())
