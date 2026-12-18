#!/usr/bin/env python3
"""Count the stable matchings of a stable marriage instance straight from the definition.

Usage:
    python3 count_by_enumeration.py INSTANCE.prefs [EXPECTED_COUNT]

Input format (lines starting with '#' are comments):
    n lines : preference list of man 1..n   (women 1..n, most preferred first)
    n lines : preference list of woman 1..n (men 1..n, most preferred first)

Definition.  A perfect matching M is stable if there is no pair (m, w), not matched to each
other, such that m prefers w to his partner in M and w prefers m to her partner in M.

Method.  Backtracking over ALL perfect matchings, assigning men 1..n in order.  A partial
assignment is abandoned as soon as two already assigned couples block each other; this is
sound because whether (m, w) blocks depends only on the partners of m and of w.  Every
completed matching is then re-checked against the full definition (all n*n pairs) before it
is counted.  No rotation or lattice theory is used.

Python standard library only.  Exit status 0 iff the count equals EXPECTED_COUNT (when given).
"""
import sys


def read_instance(path):
    rows = []
    with open(path) as handle:
        for line in handle:
            line = line.strip()
            if line and not line.startswith('#'):
                rows.append([int(tok) for tok in line.split()])
    declared = None
    if len(rows) % 2 == 1 and len(rows[0]) == 1:      # optional leading line holding n
        declared = rows[0][0]
        rows = rows[1:]
    n = len(rows) // 2
    if n < 1 or len(rows) != 2 * n:
        raise ValueError('expected 2n preference lists')
    if declared is not None and declared != n:
        raise ValueError('the first line says n = %d, but %d lists follow' % (declared, len(rows)))
    for row in rows:
        if sorted(row) != list(range(1, n + 1)):
            raise ValueError('every preference list must be a permutation of 1..n')
    men = [[w - 1 for w in row] for row in rows[:n]]
    women = [[m - 1 for m in row] for row in rows[n:]]
    return n, men, women


def count_stable_matchings(n, men, women):
    man_rank = [[0] * n for _ in range(n)]      # man_rank[m][w]: position of w in m's list
    woman_rank = [[0] * n for _ in range(n)]    # woman_rank[w][m]: position of m in w's list
    for m in range(n):
        for position, w in enumerate(men[m]):
            man_rank[m][w] = position
    for w in range(n):
        for position, m in enumerate(women[w]):
            woman_rank[w][m] = position

    wife = [-1] * n
    husband = [-1] * n
    count = 0
    # iterative depth-first search; choice[m] = next woman to try for man m
    choice = [0] * (n + 1)
    m = 0
    while m >= 0:
        if m == n:
            # full re-check against the definition
            for a in range(n):
                rank_a = man_rank[a]
                own = rank_a[wife[a]]
                for b in range(n):
                    if rank_a[b] < own and woman_rank[b][a] < woman_rank[b][husband[b]]:
                        raise RuntimeError('internal error: pruned search reached an unstable matching')
            count += 1
            m -= 1
            if m >= 0:
                husband[wife[m]] = -1
                wife[m] = -1
            continue
        placed = False
        w = choice[m]
        rank_m = man_rank[m]
        while w < n:
            if husband[w] < 0:
                ok = True
                rank_w = woman_rank[w]
                for m2 in range(m):
                    w2 = wife[m2]
                    # (m2, w) blocks: m2 prefers w to w2, and w prefers m2 to m
                    if man_rank[m2][w] < man_rank[m2][w2] and rank_w[m2] < rank_w[m]:
                        ok = False
                        break
                    # (m, w2) blocks: m prefers w2 to w, and w2 prefers m to m2
                    if rank_m[w2] < rank_m[w] and woman_rank[w2][m] < woman_rank[w2][m2]:
                        ok = False
                        break
                if ok:
                    wife[m] = w
                    husband[w] = m
                    choice[m] = w + 1
                    m += 1
                    choice[m] = 0
                    placed = True
                    break
            w += 1
        if not placed:
            m -= 1
            if m >= 0:
                husband[wife[m]] = -1
                wife[m] = -1
    return count


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    n, men, women = read_instance(sys.argv[1])
    count = count_stable_matchings(n, men, women)
    print('n = %d  stable matchings = %d  (enumeration from the definition)' % (n, count))
    if len(sys.argv) > 2:
        expected = int(sys.argv[2])
        if count != expected:
            print('FAIL: expected %d' % expected)
            return 1
        print('PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
