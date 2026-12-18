#!/usr/bin/env python3
"""Build the .hg NAE instance for 1-D Gallai/Rado windows.

Usage: gen_1d.py N r 0,a,b [0,c,d ...] out.hg

Every homothet {base+k*x : x in S} with k>=1 and base+k*max(S) < N becomes a
3-uniform NAE constraint.  Two shapes give the Rado instance.
"""
import sys

def main():
    N = int(sys.argv[1]); r = int(sys.argv[2])
    shapes = [tuple(map(int, s.split(','))) for s in sys.argv[3:-1]]
    out = sys.argv[-1]
    cons = set()
    for S in shapes:
        m = max(S)
        for k in range(1, N):
            base = 0
            while base + k * m < N:
                cons.add(tuple(base + k * x for x in S))
                base += 1
    cons = sorted(cons)
    with open(out, 'w') as f:
        f.write(f'{N} {len(cons)} 3 {r}\n')
        for i in range(N):
            f.write(f'{i} 0 0 0\n')
        for c in cons:
            f.write(' '.join(map(str, c)) + '\n')
    print(f'N={N} r={r} shapes={shapes} constraints={len(cons)} -> {out}')

if __name__ == '__main__':
    main()
