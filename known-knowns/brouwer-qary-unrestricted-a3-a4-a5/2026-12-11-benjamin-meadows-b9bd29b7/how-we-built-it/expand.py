#!/usr/bin/env python3
"""expand.py DGEN REPS OUT

Writes the union of the cosets r + D, r in REPS, sorted, one word per line, where D is the linear ternary code spanned
by the rows of DGEN (lines starting with '#' skipped in both files). Python 3 standard library only.
"""
import sys

from reps import add, span, words_of


def main(argv):
    D = span(words_of(argv[1]))
    out = sorted({add(r, c) for r in words_of(argv[2]) for c in D})
    with open(argv[3], 'w') as f:
        f.write(''.join(w + '\n' for w in out))
    print("%d words -> %s" % (len(out), argv[3]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
