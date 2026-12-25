#!/usr/bin/env python3
"""Reverse prolongation ("LS N+1 -> N") of a Latin square, self-contained.

Standard library only; reads no files outside the ones named on the command line.

Usage:
  python3 reduce_prolongation.py LIST_FILE ORDER SYMBOL [OUT_FILE]

LIST_FILE is an OEIS proving list in the format of
https://oeis.org/A092237/a092237_3.txt (blocks headed "n=NN, a(NN)>=VVV",
followed by the rows of the square). ORDER is the order of the source square
in that list (23 for the order-22 start square used here) and SYMBOL is the
symbol whose cells play the role of the prolonged transversal (8 here).

Reverse prolongation: delete one row r and the column c where row r holds
SYMBOL, and at every other cell holding SYMBOL put the symbol that the
deleted column c holds in that cell's row. If the result is a Latin square
of order ORDER-1 on ORDER-1 symbols, its symbols are relabelled to
0..ORDER-2 in increasing order and it is printed (and written to OUT_FILE).
The intercalate count of the source square and of each reduced square is
printed as well.
"""
import re
import sys


def parse(fn):
    out = {}
    cur = None
    for line in open(fn):
        m = re.match(r"^n=(\d+), a\(\d+\)\s*(>=|=)\s*(\d+)", line)
        if m:
            cur = int(m.group(1))
            out[cur] = {"claim": int(m.group(3)), "rows": []}
            continue
        if cur is None:
            continue
        s = line.split()
        if s and all(x.isdigit() for x in s):
            out[cur]["rows"].append([int(x) for x in s])
    return out


def latin(L):
    n = len(L)
    if any(len(r) != n for r in L):
        return False
    S = set(range(n))
    if any(set(r) != S for r in L):
        return False
    if any(set(L[i][j] for i in range(n)) != S for j in range(n)):
        return False
    return True


def count(L):
    n = len(L)
    c = 0
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            pos = {L[r2][j]: j for j in range(n)}
            for c1 in range(n):
                c2 = pos[L[r1][c1]]
                if c2 > c1 and L[r2][c1] == L[r1][c2]:
                    c += 1
    return c


def reduce_symbol(L, s):
    """All Latin squares obtained by reverse prolongation on symbol s."""
    n = len(L)
    col = [-1] * n
    for i in range(n):
        for j in range(n):
            if L[i][j] == s:
                col[i] = j
    out = []
    for r in range(n):
        c = col[r]
        rows = [i for i in range(n) if i != r]
        cols = [j for j in range(n) if j != c]
        if any(col[i] == c for i in rows):
            continue
        N = n - 1
        ridx = {i: k for k, i in enumerate(rows)}
        cidx = {j: k for k, j in enumerate(cols)}
        M = [[None] * N for _ in range(N)]
        for i in rows:
            for j in cols:
                M[ridx[i]][cidx[j]] = L[i][c] if L[i][j] == s else L[i][j]
        if any(None in row for row in M):
            continue
        syms = sorted(set(x for row in M for x in row))
        mp = {v: k for k, v in enumerate(syms)}
        M = [[mp[x] for x in row] for row in M]
        if len(syms) == N and latin(M):
            out.append((r, c, M))
    return out


def main(argv):
    if len(argv) not in (4, 5):
        print(__doc__)
        return 2
    fn, order, sym = argv[1], int(argv[2]), int(argv[3])
    d = parse(fn)
    if order not in d:
        print("no square of order %d in %s" % (order, fn))
        return 2
    L = d[order]["rows"]
    if len(L) != order or not latin(L):
        print("source square of order %d is not a Latin square" % order)
        return 1
    print("source: order %d, listed a(%d) >= %d, intercalates = %d"
          % (order, order, d[order]["claim"], count(L)))
    reds = reduce_symbol(L, sym)
    if not reds:
        print("symbol %d: no Latin reduction" % sym)
        return 1
    for r, c, M in reds:
        print("symbol %d, deleted row %d, column %d: order %d Latin, intercalates = %d"
              % (sym, r, c, order - 1, count(M)))
        text = "\n".join(" ".join(str(x) for x in row) for row in M) + "\n"
        sys.stdout.write(text)
        if len(argv) == 5:
            open(argv[4], "w").write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
