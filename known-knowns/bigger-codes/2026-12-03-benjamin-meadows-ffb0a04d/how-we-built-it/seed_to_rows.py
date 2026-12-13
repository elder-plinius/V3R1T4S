#!/usr/bin/env python3
"""Convert a code file from Brouwer's site to plain 0/1 rows, optionally derived.

usage: python3 seed_to_rows.py CODE_FILE n                      the code itself (words of length n)
       python3 seed_to_rows.py CODE_FILE n lengthen BIT         words of length n, each followed by one more digit BIT
       python3 seed_to_rows.py CODE_FILE n shorten I BIT        keep the words with digit BIT at position I (0-based,
                                                                left to right) and delete that position
n is always the word length of CODE_FILE. Formats handled:
  - plain rows of 0/1 (output in the file's order);
  - files starting with the line $BASE=16, where each line is one word written as a hexadecimal number whose binary
    expansion, padded on the left to n digits, is the word (output in the file's order);
  - files starting with the line $EXEC orbit: permutation generators in cycle notation, one per line, up to a line
    '..', then 0/1 rows. The code is the union of the orbits of those rows under the group the generators generate.
    A generator acts on the positions of a word read as a binary number: position 0 is the last (rightmost) digit,
    position n-1 the first. The orbit code is written in increasing order of the 0/1 strings.
"""
import re
import sys


def perm_of(line, n):
    p = list(range(n))
    for cyc in re.findall(r'\(([^)]*)\)', line):
        pts = [int(x) for x in re.split(r'[,\s]+', cyc.strip()) if x != '']
        for a, b in zip(pts, pts[1:] + pts[:1]):
            if a >= n or b >= n:
                sys.exit('generator %r moves a position >= %d' % (line, n))
            p[a] = b
    return p


def apply(x, p):
    y = 0
    for j, pj in enumerate(p):
        if x >> j & 1:
            y |= 1 << pj
    return y


def orbit_words(lines, n):
    gens, i = [], 1
    while lines[i] != '..':
        gens.append(perm_of(lines[i], n))
        i += 1
    rows = lines[i + 1:]
    for l in rows:
        if len(l) != n or set(l) - {'0', '1'}:
            sys.exit('line %r is not a 0/1 word of length %d' % (l, n))
    seen = set(int(l, 2) for l in rows)
    todo = list(seen)
    while todo:
        x = todo.pop()
        for p in gens:
            y = apply(x, p)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return sorted(format(x, '0%db' % n) for x in seen)


def words(path, n):
    lines = [l.strip() for l in open(path) if l.strip() and not l.startswith('#')]
    if lines and lines[0].split()[:2] == ['$EXEC', 'orbit']:
        return orbit_words(lines, n)
    hexmode = lines and lines[0] == '$BASE=16'
    if hexmode:
        lines = lines[1:]
    out = []
    for l in lines:
        if hexmode:
            v = int(l, 16)
            if v >> n:
                sys.exit('word %s has more than %d binary digits' % (l, n))
            out.append(format(v, '0%db' % n))
        else:
            if len(l) != n or set(l) - {'0', '1'}:
                sys.exit('line %r is not a 0/1 word of length %d' % (l, n))
            out.append(l)
    return out


def main(argv):
    ws = words(argv[1], int(argv[2]))
    op = argv[3:]
    if op[:1] == ['lengthen'] and len(op) == 2 and op[1] in ('0', '1'):
        ws = [x + op[1] for x in ws]
    elif op[:1] == ['shorten'] and len(op) == 3 and op[2] in ('0', '1'):
        i = int(op[1])
        ws = [x[:i] + x[i + 1:] for x in ws if x[i] == op[2]]
    elif op:
        sys.exit(__doc__)
    sys.stdout.write(''.join(x + '\n' for x in ws))


if __name__ == '__main__':
    main(sys.argv)
