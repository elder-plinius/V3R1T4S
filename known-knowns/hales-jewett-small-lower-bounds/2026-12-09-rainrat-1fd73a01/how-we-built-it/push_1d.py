#!/usr/bin/env python3
"""Push a 1-D Gallai/Rado window upward until a window resists.

Usage: push_1d.py shape N0 Nmax r [seeds] [seconds]

shape is "0,a,b" (or several shapes separated by ';' for the Rado instance).
For each N it generates the instance, runs a few breakout seeds, and checks the
first witness with the exhaustive Python checker.  Stops at the first N with no
witness.
"""
import os, subprocess, sys

def main():
    shapes = sys.argv[1]
    N0 = int(sys.argv[2]); Nmax = int(sys.argv[3]); r = int(sys.argv[4])
    seeds = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    secs = sys.argv[6] if len(sys.argv) > 6 else '15'
    tag = shapes.replace(',', '').replace(';', '_')
    out = '../output/push'
    os.makedirs(out, exist_ok=True)
    best = N0 - 1
    for N in range(N0, Nmax + 1):
        hg = f'{out}/{tag}_{N}.hg'
        subprocess.run(['python3', 'gen_1d.py', str(N), str(r), *shapes.split(';'), hg],
                       check=True, stdout=subprocess.DEVNULL)
        good = None
        for s in range(1, seeds + 1):
            cert = f'{out}/{tag}_{N}_s{s}.cert'
            try:
                subprocess.run(['./walk_hg', hg, secs, str(s), cert],
                               check=False, timeout=float(secs) + 10,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except subprocess.TimeoutExpired:
                continue
            res = subprocess.run(['python3', 'check_1d.py', cert, str(N), *shapes.split(';')],
                                 capture_output=True, text=True)
            if res.returncode == 0:
                good = cert
                break
        if good:
            best = N
            print(f'N={N} SAT {good}', flush=True)
        else:
            print(f'N={N} FAIL best={best} (=> record >= {best+1})', flush=True)
            break

if __name__ == '__main__':
    main()
