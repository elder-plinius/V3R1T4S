#!/usr/bin/env python3
"""Exhaustive checker for a 1-D Gallai/Rado colouring.

Usage: check_1d.py cert.txt N 0,a,b [0,c,d ...]

The certificate is one line per position: "i c" (extra key fields are ignored,
the last field is the colour).  Checks every homothet of every shape with k>=1
inside {0,...,N-1}.
"""
import sys

def main():
    cert = sys.argv[1]; N = int(sys.argv[2])
    shapes = [tuple(map(int, s.split(','))) for s in sys.argv[3:]]
    col = {}
    for line in open(cert):
        p = list(map(int, line.split()))
        if not p:
            continue
        col[p[0]] = p[-1]
    if set(col) != set(range(N)):
        missing = sorted(set(range(N)) - set(col))[:5]
        extra = sorted(set(col) - set(range(N)))[:5]
        raise SystemExit(f'positions do not cover 0..{N-1}: missing {missing}, extra {extra}')
    checked = 0; bad = 0
    for S in shapes:
        m = max(S)
        for k in range(1, N):
            base = 0
            while base + k * m < N:
                tri = tuple(base + k * x for x in S)
                checked += 1
                if len({col[t] for t in tri}) == 1:
                    bad += 1
                    if bad <= 5:
                        print(f'BAD shape={S} base={base} k={k} colour={col[tri[0]]}')
                base += 1
    print(f'window: {N}')
    print(f'shapes: {shapes}')
    print(f'homothets checked: {checked}')
    print(f'monochromatic homothets: {bad}')
    print('PASS' if bad == 0 else 'FAIL')
    return 0 if bad == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
