#!/usr/bin/env python3
"""Is an instance a composition of smaller instances?  Two necessary-condition tests.

Usage:
    python3 composition_tests.py INSTANCE.prefs [...]
    python3 composition_tests.py --check EXPECTED.tsv     (exit status 1 if a result is unexpected)

With --check, the instances listed in EXPECTED.tsv (same folder) are tested: one whose origin
is "search" must show neither pattern, one whose origin starts with "doubling of" must show
the doubling pattern.

Both tests look only at the stable pairs of the instance (the pairs (m, w) that occur in at
least one stable matching), so they do not depend on the irrelevant tails of the lists.

1. direct sum      If the instance is a disjoint union of two smaller instances (so that its
                   number of stable matchings is a product), the bipartite graph of stable
                   pairs is disconnected.  "connected" therefore rules a direct sum out.
2. doubling H[K2]  In a lexicographic product with Knuth's order-2 instance, the list of
                   stable partners of every man consists of consecutive couples {(w,1),(w,2)},
                   the same couples for all men, and the two men (m,1), (m,2) meet the same
                   couples in the same order, each couple in opposite internal order (and the
                   same with the roles of men and women exchanged).  "not a doubling" is
                   reported when this pattern fails.

Stable pairs are obtained from the man-optimal matching and the rotations
(verify/count_by_rotations.py), i.e. the pairs of the man-optimal matching plus every pair
created by a rotation.
"""
import os
import sys

sys.dont_write_bytecode = True      # leave no __pycache__ next to the counters
_HERE = os.path.dirname(os.path.abspath(__file__))
for _folder in ('verify', 'verify-it-yourself'):        # where count_by_rotations.py lives
    sys.path.insert(0, os.path.join(_HERE, '..', _folder))
import count_by_rotations as cr  # noqa: E402


def stable_partner_lists(path):
    size, mpref, wpref = cr.load(path)
    rots, _before = cr.rotations_and_poset(size, mpref, wpref)
    wrank = [{m: i for i, m in enumerate(lst)} for lst in wpref]
    start = cr.gale_shapley(size, mpref, wrank)
    partners = [[start[m]] for m in range(size)]          # chronological = preference order
    for rot in rots:
        for m, old, new in rot:
            if partners[m][-1] != old:
                raise RuntimeError('internal error: rotations do not chain')
            partners[m].append(new)
    wpartners = [[] for _ in range(size)]
    for m in range(size):
        for w in partners[m]:
            wpartners[w].append(m)
    for w in range(size):
        wpartners[w].sort(key=lambda m: wrank[w][m])
    return size, partners, wpartners


def connected(size, partners):
    seen_m, seen_w, stack = {0}, set(), [('m', 0)]
    by_w = [[] for _ in range(size)]
    for m in range(size):
        for w in partners[m]:
            by_w[w].append(m)
    while stack:
        side, x = stack.pop()
        if side == 'm':
            for w in partners[x]:
                if w not in seen_w:
                    seen_w.add(w)
                    stack.append(('w', w))
        else:
            for m in by_w[x]:
                if m not in seen_m:
                    seen_m.add(m)
                    stack.append(('m', m))
    return len(seen_m) == size and len(seen_w) == size


def couples_from(lists):
    """couples induced by positions (1,2), (3,4), ... of every list; None if inconsistent"""
    mate = {}
    for lst in lists:
        if len(lst) % 2:
            return None
        for a, b in zip(lst[0::2], lst[1::2]):
            if mate.setdefault(a, b) != b or mate.setdefault(b, a) != a:
                return None
    return mate


def half_test(own, other_couples):
    """own: partner lists of one side.  Find the pairing of this side into twins."""
    size = len(own)
    blocks = [tuple(frozenset(p) for p in zip(lst[0::2], lst[1::2])) for lst in own]
    twin = {}
    for a in range(size):
        cands = [b for b in range(size) if b != a and blocks[b] == blocks[a]
                 and all(own[a][2 * k] == own[b][2 * k + 1] for k in range(len(blocks[a])))]
        if len(cands) != 1:
            return False
        twin[a] = cands[0]
    return all(twin[twin[a]] == a for a in twin)


def doubling(size, partners, wpartners):
    if size % 2:
        return False
    wc, mc = couples_from(partners), couples_from(wpartners)
    if wc is None or mc is None or len(wc) != size or len(mc) != size:
        return False
    return half_test(partners, wc) and half_test(wpartners, mc)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    paths, origin = sys.argv[1:], {}
    if sys.argv[1] == '--check':
        folder = os.path.dirname(os.path.abspath(sys.argv[2]))
        paths = []
        for line in open(sys.argv[2]):
            if line.strip() and not line.startswith('#'):
                name, _n, _count, where = line.rstrip('\n').split('\t')
                paths.append(os.path.join(folder, name))
                origin[paths[-1]] = where
    unexpected = 0
    for path in paths:
        size, partners, wpartners = stable_partner_lists(path)
        pairs = sum(len(p) for p in partners)
        is_sum = not connected(size, partners)
        is_double = doubling(size, partners, wpartners)
        note = ''
        if path in origin:
            want_double = origin[path].startswith('doubling of')
            if is_sum or is_double != want_double:
                unexpected += 1
                note = '   UNEXPECTED for origin "%s"' % origin[path]
        print('%-34s n=%-3d stable pairs=%-4d direct sum: %-12s doubling H[K2]: %s%s' % (
            os.path.basename(path), size, pairs,
            'POSSIBLE' if is_sum else 'ruled out',
            'PATTERN PRESENT' if is_double else 'ruled out', note))
    if origin:
        print('PASS' if unexpected == 0 else 'FAIL')
    return 1 if unexpected else 0


if __name__ == '__main__':
    sys.exit(main())
