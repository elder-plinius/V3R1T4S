#!/usr/bin/env python3
"""Standalone checker: 181-knight covering of the 35x35 board (zero-based coords)."""
import sys
from collections import Counter

def main(path):
    R = C = 35
    moves = [(1,2),(1,-2),(-1,2),(-1,-2),(2,1),(2,-1),(-2,1),(-2,-1)]
    coords = []
    bad = 0
    with open(path, encoding='ascii') as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith('#'):
                continue
            t = s.split()
            if len(t) != 2:
                bad += 1; continue
            try:
                r, c = int(t[0]), int(t[1])
            except ValueError:
                bad += 1; continue
            coords.append((r, c))
    cnt = Counter(coords)
    dups = sum(1 for v in cnt.values() if v > 1)
    oob = sum(1 for r, c in coords if not (0 <= r < R and 0 <= c < C))
    covered = set(coords)
    for r, c in coords:
        for dr, dc in moves:
            rr, cc = r + dr, c + dc
            if 0 <= rr < R and 0 <= cc < C:
                covered.add((rr, cc))
    missing = sum(1 for r in range(R) for c in range(C) if (r, c) not in covered)
    print('knights', len(coords), 'distinct', len(cnt), 'bad_lines', bad,
          'duplicates', dups, 'out_of_range', oob)
    print('covered', len(covered), 'of', R * C, 'missing', missing)
    ok = (len(coords) == 181 and len(cnt) == 181 and bad == 0 and
          dups == 0 and oob == 0 and missing == 0)
    print('RESULT', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('usage: check_covering.py OBJECT'); sys.exit(2)
    sys.exit(main(sys.argv[1]))
