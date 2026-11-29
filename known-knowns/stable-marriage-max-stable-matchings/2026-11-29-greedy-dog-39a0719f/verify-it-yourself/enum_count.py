#!/usr/bin/env python3
"""Count the stable matchings of a stable marriage instance straight from the definition.

Written in the V3R1T4S workspace from the bank definition of stable-marriage-max-stable-matchings:
  an instance of size n has complete strict preference lists for n men and n women; a perfect
  matching is stable if no man and woman prefer each other to their partners.

Input file: lines starting with '#' and blank lines are ignored; an optional line holding only n;
then n lines with the men's lists (women 1..n, most preferred first) and n lines with the women's
lists (men 1..n, most preferred first).

Method: depth-first assignment of a woman to man 1, 2, ..., n. A partial assignment is abandoned
only when it already contains a blocking pair among the assigned people (such a pair stays
blocking in every completion). Every completed matching is then re-checked in full against the
definition (all n*n pairs) before it is counted. Python standard library only.

Usage: enum_count.py FILE [EXPECTED]   -> prints "n=<n> stable_matchings=<count>"; exit 1 on a
malformed instance or when EXPECTED is given and differs.
"""
import sys


def load(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            rows.append([int(x) for x in s.split()])
    if rows and len(rows[0]) == 1 and len(rows) == 2 * rows[0][0] + 1:
        rows = rows[1:]
    if len(rows) % 2 or not rows:
        raise ValueError("expected 2n list lines, found %d" % len(rows))
    n = len(rows) // 2
    full = list(range(1, n + 1))
    for i, r in enumerate(rows):
        if sorted(r) != full:
            raise ValueError("list line %d is not a permutation of 1..%d" % (i + 1, n))
    men = [[w - 1 for w in r] for r in rows[:n]]
    women = [[m - 1 for m in r] for r in rows[n:]]
    return n, men, women


def is_stable(n, mrank, wrank, wife):
    husband = [None] * n
    for m in range(n):
        husband[wife[m]] = m
    if None in husband:
        return False
    for m in range(n):
        for w in range(n):
            if w != wife[m] and mrank[m][w] < mrank[m][wife[m]] and wrank[w][m] < wrank[w][husband[w]]:
                return False
    return True


def count(n, men, women, collect=None):
    mrank = [[0] * n for _ in range(n)]
    wrank = [[0] * n for _ in range(n)]
    for m in range(n):
        for pos, w in enumerate(men[m]):
            mrank[m][w] = pos
    for w in range(n):
        for pos, m in enumerate(women[w]):
            wrank[w][m] = pos
    wife = [-1] * n
    husband = [-1] * n
    total = 0
    recheck_failures = 0

    def ok(m, w):
        # would (m, w) create a blocking pair with an earlier assigned couple (m2, w2)?
        for m2 in range(m):
            w2 = wife[m2]
            # pair (m, w2): m prefers w2 to w and w2 prefers m to m2
            if mrank[m][w2] < mrank[m][w] and wrank[w2][m] < wrank[w2][m2]:
                return False
            # pair (m2, w): m2 prefers w to w2 and w prefers m2 to m
            if mrank[m2][w] < mrank[m2][w2] and wrank[w][m2] < wrank[w][m]:
                return False
        return True

    def rec(m):
        nonlocal total, recheck_failures
        if m == n:
            if is_stable(n, mrank, wrank, wife):
                total += 1
                if collect is not None:
                    collect.append(tuple(wife))
            else:
                recheck_failures += 1
            return
        for w in men[m]:
            if husband[w] == -1 and ok(m, w):
                wife[m] = w
                husband[w] = m
                rec(m + 1)
                husband[w] = -1
                wife[m] = -1

    sys.setrecursionlimit(10000)
    rec(0)
    if recheck_failures:
        raise AssertionError("pruning let %d unstable matchings through to the full re-check" % recheck_failures)
    return total


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        n, men, women = load(argv[1])
    except (OSError, ValueError) as e:
        print("MALFORMED: %s" % e)
        return 1
    c = count(n, men, women)
    print("n=%d stable_matchings=%d" % (n, c))
    if len(argv) > 2 and int(argv[2]) != c:
        print("MISMATCH: expected %s" % argv[2])
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
