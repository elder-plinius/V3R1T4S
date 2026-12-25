#!/usr/bin/env python3
"""Independent pure-Python verifier. Shares no code with the solver or the C verifier.
Usage: verify_py.py square.txt n record [diagonal]
"""
import sys

def main():
    if len(sys.argv) < 4:
        print("usage: verify_py.py square.txt n record [diagonal]")
        return 2
    path, n, record = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    want_diag = len(sys.argv) > 4 and sys.argv[4] == "diagonal"
    toks = open(path).read().split()
    try:
        vals = [int(t) for t in toks]
    except ValueError:
        print("REJECT: non-integer token")
        return 1
    if len(vals) != n * n:
        print(f"REJECT: expected {n*n} entries, got {len(vals)}")
        return 1
    L = [vals[i*n:(i+1)*n] for i in range(n)]
    symbols = set(range(n))
    for i, row in enumerate(L):
        if set(row) != symbols or len(row) != n:
            print(f"REJECT: row {i} is not a permutation of 0..{n-1}")
            return 1
    for j in range(n):
        col = [L[i][j] for i in range(n)]
        if set(col) != symbols:
            print(f"REJECT: column {j} is not a permutation of 0..{n-1}")
            return 1
    if want_diag:
        if len({L[i][i] for i in range(n)}) != n:
            print("REJECT: main diagonal is not a transversal")
            return 1
        if len({L[i][n-1-i] for i in range(n)}) != n:
            print("REJECT: antidiagonal is not a transversal")
            return 1
    # exhaustive enumeration of 2x2 subarrays on row pairs and column pairs
    inter = 0
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            for c1 in range(n):
                for c2 in range(c1 + 1, n):
                    if L[r1][c1] == L[r2][c2] and L[r1][c2] == L[r2][c1]:
                        # a 2x2 Latin subsquare also needs the two symbols distinct, which follows
                        # because each row is a permutation
                        inter += 1
    ub = n * n * (n - 1) // 4 if n % 2 == 0 else n * (n - 1) * (n - 3) // 4
    print(f"Python verifier: n={n} latin=yes{' diagonal=yes' if want_diag else ''} intercalates={inter} record={record} upper_bound={ub}")
    if inter > ub:
        print("REJECT: count exceeds proven upper bound")
        return 1
    if inter <= record:
        print(f"REJECT: intercalate count {inter} does not strictly exceed record {record}")
        return 1
    print(f"ACCEPT: {inter} > {record}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
