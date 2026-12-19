#!/usr/bin/env python3
"""Check a list of stable matchings against an instance -- no search involved.

Usage:
    python3 check_list.py INSTANCE.prefs MATCHINGS.txt [EXPECTED_NUMBER_OF_LINES]

MATCHINGS.txt: one matching per line, as n numbers; the i-th number is the wife of man i
(women numbered 1..n).  The script checks that every line is a perfect matching, that it has
no blocking pair (straight from the definition), and that all lines are distinct.  If all
checks pass, the instance has AT LEAST as many stable matchings as there are lines.

All checks are explicit tests, not assert statements, so `python -O` does not disable them.
Exit status 0 iff every check passes (and the number of lines equals EXPECTED, when given).
"""
import sys


def fail(message):
    print('FAIL: ' + message)
    sys.exit(1)


def load_prefs(path):
    rows = [line.split() for line in open(path) if line.strip() and not line.startswith('#')]
    declared = None
    if len(rows) % 2 == 1 and len(rows[0]) == 1:      # optional leading line holding n
        declared = int(rows[0][0])
        rows = rows[1:]
    n = len(rows) // 2
    if n < 1 or len(rows) != 2 * n:
        fail('expected 2n preference lists')
    if declared is not None and declared != n:
        fail('the first line says n = %d, but %d lists follow' % (declared, len(rows)))
    men = [[int(x) - 1 for x in rows[i]] for i in range(n)]
    women = [[int(x) - 1 for x in rows[n + i]] for i in range(n)]
    for lst in men + women:
        if sorted(lst) != list(range(n)):
            fail('a preference list is not a permutation of 1..n')
    return n, men, women


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    n, men, women = load_prefs(sys.argv[1])
    mr = [[0] * n for _ in range(n)]
    wr = [[0] * n for _ in range(n)]
    for m in range(n):
        for pos, w in enumerate(men[m]):
            mr[m][w] = pos
    for w in range(n):
        for pos, m in enumerate(women[w]):
            wr[w][m] = pos
    seen = set()
    for lineno, line in enumerate(open(sys.argv[2]), 1):
        if not line.strip() or line.startswith('#'):
            continue
        wife = [int(x) - 1 for x in line.split()]
        if sorted(wife) != list(range(n)):
            fail('line %d is not a perfect matching' % lineno)
        husband = [0] * n
        for m in range(n):
            husband[wife[m]] = m
        for m in range(n):
            for w in range(n):
                if mr[m][w] < mr[m][wife[m]] and wr[w][m] < wr[w][husband[w]]:
                    fail('line %d: man %d and woman %d block' % (lineno, m + 1, w + 1))
        key = tuple(wife)
        if key in seen:
            fail('line %d repeats an earlier matching' % lineno)
        seen.add(key)
    print('n = %d: %d distinct stable matchings verified' % (n, len(seen)))
    if len(sys.argv) > 3 and len(seen) != int(sys.argv[3]):
        fail('expected %s lines' % sys.argv[3])
    return 0


if __name__ == '__main__':
    sys.exit(main())
