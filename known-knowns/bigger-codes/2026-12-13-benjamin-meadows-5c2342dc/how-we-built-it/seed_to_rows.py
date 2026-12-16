#!/usr/bin/env python3
"""Convert a code file from Brouwer's site to plain 0/1 rows, keeping the file's word order, optionally derived.

usage: python3 seed_to_rows.py CODE_FILE n                      the code itself (words of length n)
       python3 seed_to_rows.py CODE_FILE n lengthen BIT         words of length n, each followed by one more digit BIT
       python3 seed_to_rows.py CODE_FILE n shorten I BIT        keep the words with digit BIT at position I (0-based,
                                                                left to right) and delete that position
n is always the word length of CODE_FILE. Formats handled: plain rows of 0/1, and files starting with the line
$BASE=16, where each line is one word written as a hexadecimal number whose binary expansion, padded on the left to
n digits, is the word.
"""
import sys


def words(path, n):
    lines = [l.strip() for l in open(path) if l.strip() and not l.startswith('#')]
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
