#!/usr/bin/env python3
"""Expand a code file in the orbit format of Brouwer's site into plain 0/1 rows (sorted), one word per line.

usage: python3 orbit_rows.py CODE_FILE n > rows.txt

The file starts with the line "$EXEC orbit", then one generator per line in cycle notation on the coordinates
0..n-1, a line "..", and the representative words as 0/1 strings. The code is the union of the orbits of the
representatives under the permutation group the generators generate. Coordinates are numbered from the right: in a
written word, the character j places from the left end (j = 0, 1, ...) is coordinate n-1-j. The rows written here
keep the same left-to-right order as the file's representatives. (Numbering from the left instead gives, for the
file used here, 5376 words that are not a code with the table's distance; numbering from the right gives the
2688 words the table lists.)
"""
import re
import sys


def main(argv):
    path, n = argv[1], int(argv[2])
    lines = [l.strip() for l in open(path) if l.strip()]
    if lines[0].replace(' ', '') != '$EXECorbit':
        sys.exit('not an orbit file')
    gens, reps = [], []
    for l in lines[1:]:
        if l.startswith('('):
            p = list(range(n))
            for cyc in re.findall(r'\(([^)]*)\)', l):
                c = [int(x) for x in cyc.split(',')]
                for a, b in zip(c, c[1:] + c[:1]):
                    p[a] = b
            gens.append(p)
        elif l == '..':
            continue
        elif len(l) == n and set(l) <= {'0', '1'}:
            reps.append(l)
        else:
            sys.exit('unexpected line %r' % l)
    # a word as the tuple of its digits by coordinate: coordinate i is character n-1-i of the written word
    seen = set()
    todo = []
    for r in reps:
        x = tuple(r[::-1])
        if x not in seen:
            seen.add(x)
            todo.append(x)
    while todo:
        x = todo.pop()
        for p in gens:
            y = [''] * n
            for i in range(n):
                y[p[i]] = x[i]
            y = tuple(y)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    rows = sorted(''.join(x)[::-1] for x in seen)
    sys.stdout.write(''.join(r + '\n' for r in rows))


if __name__ == '__main__':
    main(sys.argv)
