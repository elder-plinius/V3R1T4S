#!/usr/bin/env python3
"""Convert a token-network (list of ops) into an explicit stable-marriage instance.

Input (argv[1]): a string like "(0,8,3) (5,8) (4,6) ..." with 0-indexed men (wires).
argv[2]: n.
Output: instance file on stdout:
  line 1: n
  next n lines: men's preference lists (women, 1-indexed, most preferred first)
  next n lines: women's preference lists (men, 1-indexed, most preferred first)
Convention: man i initially holds woman i; op (m0,m1,...,mk-1) means man m_i moves on to the
woman currently held by man m_{i+1} (cyclically).
"""
import re
import sys


def build(n, ops):
    holder = list(range(n))            # holder[m] = woman currently held by man m
    mseq = [[m] for m in range(n)]     # women held by man m, in time order (best first)
    wseq = [[w] for w in range(n)]     # men visited by woman w, in time order (worst first)
    for op in ops:
        k = len(op)
        newtok = [holder[op[(i + 1) % k]] for i in range(k)]
        for i in range(k):
            m = op[i]
            w = newtok[i]
            if w in mseq[m]:
                raise ValueError("a token returns to a wire it has been on: invalid word")
            holder[m] = w
            mseq[m].append(w)
            wseq[w].append(m)
    men = []
    for m in range(n):
        rest = [w for w in range(n) if w not in mseq[m]]
        men.append(mseq[m] + rest)
    women = []
    for w in range(n):
        rest = [m for m in range(n) if m not in wseq[w]]
        women.append(list(reversed(wseq[w])) + rest)
    return men, women


def main():
    s = sys.argv[1]
    n = int(sys.argv[2])
    ops = [tuple(int(x) for x in grp.split(',')) for grp in re.findall(r'\(([^)]*)\)', s)]
    men, women = build(n, ops)
    print(n)
    for row in men:
        print(' '.join(str(x + 1) for x in row))
    for row in women:
        print(' '.join(str(x + 1) for x in row))


if __name__ == '__main__':
    main()
