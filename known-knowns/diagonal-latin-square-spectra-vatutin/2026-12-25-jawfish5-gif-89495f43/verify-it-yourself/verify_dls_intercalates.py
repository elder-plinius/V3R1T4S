#!/usr/bin/env python3
"""verify_dls_intercalates.py - standalone pure-Python verifier for the claim A307163(21) <= 7.

Written independently of the C verifier. Checks that the input file is an exact 21 x 21 grid
of integers, every symbol in 0..20, every row and every column a permutation of 0..20, the
main diagonal and the anti-diagonal each a permutation of 0..20 (a diagonal Latin square),
and counts the intercalates (2 x 2 Latin subsquares). It counts them through the
symbol-position definition: for each pair of rows and each pair of symbols, the two symbols
form an intercalate exactly when their columns are exchanged between the two rows.
By default it accepts only if the count is exactly 7 and strictly less than 11 (the live
A307163 upper bound for n = 21 posted by E. I. Vatutin, as fetched on 2026-12-25).

Usage: verify_dls_intercalates.py FILE [--expect K] [--bar B] [--dls-only]
  --expect K   require the intercalate count to be exactly K (default 7)
  --bar B      require the intercalate count to be strictly less than B (default 11)
  --dls-only   only check that the file is a diagonal Latin square and report its count
Exit status: 0 accepted, 1 mathematical rejection (a line starting "REJECT: "),
             2 usage error or unreadable file.
"""
import re
import sys

N = 21
INT_RE = re.compile(r"[+-]?[0-9]+")


def reject(msg):
    print("REJECT: " + msg)
    return 1


def main(argv):
    path = None
    expect, bar, dls_only = 7, 11, False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--expect" and i + 1 < len(argv):
            expect = int(argv[i + 1]); i += 2; continue
        if a == "--bar" and i + 1 < len(argv):
            bar = int(argv[i + 1]); i += 2; continue
        if a == "--dls-only":
            dls_only = True; i += 1; continue
        if a.startswith("--"):
            print("usage: verify_dls_intercalates.py FILE [--expect K] [--bar B] [--dls-only]", file=sys.stderr)
            return 2
        if path is None:
            path = a
        else:
            print("usage: verify_dls_intercalates.py FILE [--expect K] [--bar B] [--dls-only]", file=sys.stderr)
            return 2
        i += 1
    if path is None:
        print("usage: verify_dls_intercalates.py FILE [--expect K] [--bar B] [--dls-only]", file=sys.stderr)
        return 2
    try:
        with open(path, "r") as fh:
            text = fh.read()
    except OSError:
        print("cannot open input file", file=sys.stderr)
        return 2

    lines = [ln for ln in text.splitlines() if ln.strip()]
    if len(lines) != N:
        return reject("expected %d rows, got %d" % (N, len(lines)))
    grid = []
    for r, ln in enumerate(lines):
        toks = ln.split()
        if len(toks) != N:
            return reject("row %d has %d entries, expected %d" % (r, len(toks), N))
        row = []
        for c, t in enumerate(toks):
            if not INT_RE.fullmatch(t):
                return reject("non-integer token in row %d" % r)
            v = int(t)
            if not 0 <= v < N:
                return reject("entry out of range at (%d,%d): %d is not in 0..%d" % (r, c, v, N - 1))
            row.append(v)
        grid.append(row)

    symbols = list(range(N))
    for r in range(N):
        if sorted(grid[r]) != symbols:
            return reject("row %d is not a permutation of 0..%d" % (r, N - 1))
    for c in range(N):
        if sorted(grid[r][c] for r in range(N)) != symbols:
            return reject("column %d is not a permutation of 0..%d" % (c, N - 1))
    if sorted(grid[i][i] for i in range(N)) != symbols:
        return reject("main diagonal is not a permutation of 0..%d" % (N - 1))
    if sorted(grid[i][N - 1 - i] for i in range(N)) != symbols:
        return reject("anti-diagonal is not a permutation of 0..%d" % (N - 1))

    # column of each symbol in each row
    where = [[0] * N for _ in range(N)]
    for r in range(N):
        for c in range(N):
            where[r][grid[r][c]] = c
    inter = 0
    for r1 in range(N):
        for r2 in range(r1 + 1, N):
            for s1 in range(N):
                for s2 in range(s1 + 1, N):
                    if where[r1][s1] == where[r2][s2] and where[r1][s2] == where[r2][s1]:
                        inter += 1

    print("Python verifier: n=%d grid=%dx%d symbols=0..%d rows=permutation columns=permutation "
          "main_diagonal=permutation anti_diagonal=permutation diagonal_latin_square=yes intercalates=%d"
          % (N, N, N, N - 1, inter))
    if dls_only:
        print("VALID DLS: intercalates=%d" % inter)
        return 0
    if inter != expect:
        return reject("intercalate count %d does not equal expected %d" % (inter, expect))
    if not inter < bar:
        return reject("intercalate count %d is not strictly less than %d" % (inter, bar))
    print("ACCEPT: diagonal Latin square of order %d with %d intercalates == %d and %d < %d" % (N, inter, expect, inter, bar))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
