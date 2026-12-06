#!/usr/bin/env python3
"""Exhaustive checker for a 4-colouring of {0,...,N-1} with no monochromatic
homothet of {0,1,3}.

A homothet is {b, b+k, b+3k} with k >= 1 and b+3k <= N-1.  The certificate is
one line per position: "i 0 0 0 colour" (or just "i colour").
"""
import sys

def load(path):
    col = {}
    for line in open(path):
        p = list(map(int, line.split()))
        if not p:
            continue
        col[p[0]] = p[-1]
    return col

def main():
    path, N = sys.argv[1], int(sys.argv[2])
    col = load(path)
    if set(col) != set(range(N)):
        raise SystemExit(f'positions {sorted(set(col))[:5]}... do not cover 0..{N-1}')
    checked = 0
    bad = 0
    for k in range(1, N):
        for b in range(N - 3 * k):
            checked += 1
            if col[b] == col[b + k] == col[b + 3 * k]:
                bad += 1
                if bad <= 5:
                    print(f'BAD b={b} k={k} colour={col[b]}')
    print(f'window: {N}')
    print(f'homothets checked: {checked}')
    print(f'monochromatic homothets: {bad}')
    print('PASS' if bad == 0 else 'FAIL')
    return 0 if bad == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
