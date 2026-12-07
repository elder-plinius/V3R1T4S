#!/usr/bin/env python3
"""ag29_start.py N SEED OUT: an 89-word start code for A(N,14,8), N in 72..76, from the affine plane AG(2,9).

Points of AG(2,9) are the 81 pairs (x, y) over GF(9); its 90 lines (9 points each) are y = m*x + b and x = c.
Brouwer's table (https://aeb.win.tue.nl/codes/Andw.html, notes on A(n,14,8)) gives A(72,14,8) >= 89 by "deleting
the points of one line from AG(2,9), and removing a point from the eight lines parallel to it". This script builds
the variant with N coordinates: delete the first 81-N points of the line L = {x = 0} (all 9 when N = 72); each line
keeps its points outside the deleted set D; a line left with 9 points loses one point chosen by random.Random(SEED);
a line left with 8 points is kept as it is; a line left with fewer is dropped (only L itself). The words are the
indicator vectors of the 89 kept 8-point sets, with the N remaining points as coordinates (in the order of x, then y);
two lines meet in at most one point, so any two words are at Hamming distance at least 2 * (8 - 1) = 14.
GF(9) = GF(3)[i] with i^2 = -1; the element a + 3b stands for a + b*i.
"""
import random
import sys


def add(u, v):
    return (u % 3 + v % 3) % 3 + 3 * ((u // 3 + v // 3) % 3)


def mul(u, v):
    a, b, c, d = u % 3, u // 3, v % 3, v // 3
    return (a * c - b * d) % 3 + 3 * ((a * d + b * c) % 3)


def ag29(N, seed):
    pts = [(x, y) for x in range(9) for y in range(9)]
    lines = [[(x, add(mul(m, x), b)) for x in range(9)] for m in range(9) for b in range(9)]
    lines += [[(c, y) for y in range(9)] for c in range(9)]
    L = [(0, y) for y in range(9)]
    D = set(L[:81 - N])
    keep = [p for p in pts if p not in D]
    idx = {p: i for i, p in enumerate(keep)}
    assert len(keep) == N
    rng = random.Random(seed)
    out = []
    for ln in lines:
        rest = [p for p in ln if p not in D]
        if len(rest) == 9:
            q = rest[rng.randrange(9)]
            rest = [p for p in rest if p != q]
        if len(rest) != 8:
            continue
        out.append(''.join('1' if i in {idx[p] for p in rest} else '0' for i in range(N)))
    return out


if __name__ == '__main__':
    N, seed, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    assert 72 <= N <= 76
    open(outfn, 'w').write('\n'.join(ag29(N, seed)) + '\n')
