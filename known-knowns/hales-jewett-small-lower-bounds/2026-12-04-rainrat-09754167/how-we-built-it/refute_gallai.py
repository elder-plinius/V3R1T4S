#!/usr/bin/env python3
"""CNF and CDCL for the Gallai avoidance/forcing instance G_r({0,1,3}) on N points.

One-hot 4 colours per position 0..N-1.  For every homothet (b, b+k, b+3k) and
every colour c, a clause forbidding all three cells colour c.

Usage: refute_gallai.py N --solver cadical --timeout 300 [--proof out.drat]
"""
import argparse, sys, time, threading

def build_cnf(N, r=4):
    nv = N * r
    def var(i, c): return 1 + i * r + c
    clauses = []
    for i in range(N):
        clauses.append([var(i, c) for c in range(r)])
        for a in range(r):
            for b in range(a + 1, r):
                clauses.append([-var(i, a), -var(i, b)])
    ntriples = 0
    for k in range(1, N):
        b = 0
        while b + 3 * k < N:
            for c in range(r):
                clauses.append([-var(b, c), -var(b + k, c), -var(b + 3 * k, c)])
            ntriples += 1
            b += 1
    return nv, clauses, ntriples

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('N', type=int)
    ap.add_argument('--solver', default='cadical')
    ap.add_argument('--timeout', type=float, default=300)
    ap.add_argument('--proof', default=None)
    a = ap.parse_args()
    from pysat.solvers import Cadical195, Kissat404, Glucose4
    names = {'cadical': Cadical195, 'kissat': Kissat404, 'glucose': Glucose4}
    nv, clauses, ntriples = build_cnf(a.N)
    print(f'N={a.N} vars={nv} clauses={len(clauses)} triples={ntriples} solver={a.solver}', flush=True)
    t0 = time.time()
    with names[a.solver](bootstrap_with=clauses, with_proof=bool(a.proof)) as s:
        timer = threading.Timer(a.timeout, s.interrupt)
        timer.start()
        try:
            sat = s.solve_limited(expect_interrupt=True)
        finally:
            timer.cancel()
        dt = time.time() - t0
        if sat is None:
            print(f'UNKNOWN time={dt:.2f}s', flush=True)
            return 2
        if sat:
            model = set(s.get_model())
            col = []
            for i in range(a.N):
                for c in range(5):
                    if 1 + i * 4 + c in model:
                        col.append(c); break
            with open(f'gallai{a.N}.cert', 'w') as f:
                for i, c in enumerate(col):
                    f.write(f'{i} 0 0 0 {c}\n')
            print(f'SAT time={dt:.2f}s -> gallai{a.N}.cert', flush=True)
            return 0
        print(f'UNSAT time={dt:.2f}s', flush=True)
        if a.proof:
            proof = s.get_proof()
            with open(a.proof, 'w') as f:
                for cl in proof:
                    f.write(' '.join(map(str, cl)) + ' 0\n')
            print(f'proof written: {a.proof} ({len(proof)} clauses)', flush=True)
        return 1

if __name__ == '__main__':
    sys.exit(main())
