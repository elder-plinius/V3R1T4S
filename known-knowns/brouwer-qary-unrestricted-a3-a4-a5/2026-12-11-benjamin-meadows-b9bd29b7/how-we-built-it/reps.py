#!/usr/bin/env python3
"""reps.py DGEN CODE OUT

Checks that CODE (one word per line after optional lines starting with '#') is a union of complete cosets w + D of
the linear ternary code D spanned by the rows of DGEN (lines starting with '#' skipped), and writes the smallest word
of each coset to OUT, sorted, one per line. Python 3 standard library only.
"""
import itertools
import sys


def words_of(path):
    return [l.strip() for l in open(path) if l.strip() and not l.startswith('#')]


def span(rows):
    n = len(rows[0])
    out = set()
    for m in itertools.product(range(3), repeat=len(rows)):
        c = [0] * n
        for a, r in zip(m, rows):
            if a:
                for j in range(n):
                    c[j] = (c[j] + a * int(r[j])) % 3
        out.add(''.join(map(str, c)))
    return sorted(out)


def add(x, y):
    return ''.join(str((int(a) + int(b)) % 3) for a, b in zip(x, y))


def main(argv):
    D = span(words_of(argv[1]))
    code = set(words_of(argv[2]))
    reps = set()
    for w in code:
        coset = [add(w, c) for c in D]
        if not all(x in code for x in coset):
            print("word %s: its coset is not complete in the code" % w)
            return 1
        reps.add(min(coset))
    with open(argv[3], 'w') as f:
        f.write(''.join(r + '\n' for r in sorted(reps)))
    print("%d cosets of %d words -> %s" % (len(reps), len(D), argv[3]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
