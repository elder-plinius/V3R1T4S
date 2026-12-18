#!/usr/bin/env python3
"""Run Cirbo v1.1.0 subcircuit minimisation (minimize_subcircuits, XAIG basis) on MAJ_13, from a .ckt start file.
Usage: python3 cirbo_min.py START.ckt SEED MINUTES OUT.ckt
Loads the circuit_improvement .ckt format (tt = f(0,0) f(0,1) f(1,0) f(1,1)), checks it on all 8192 inputs,
then repeats minimize_subcircuits with random cut_size / max_subcircuit_size / solver limits until the deadline.
Every candidate is re-verified exhaustively before it is accepted."""
import sys, time, random, logging
from cirbo.core import Circuit, Gate, gate
from cirbo.minimization import minimize_subcircuits, cleanup
import cirbo
TT = {'0001': gate.AND, '0010': gate.GT, '0100': gate.LT, '0110': gate.XOR, '0111': gate.OR,
      '1000': gate.NOR, '1001': gate.NXOR, '1110': gate.NAND, '1011': gate.GEQ, '1101': gate.LEQ}
def load(path):
    L = [l.split() for l in open(path) if l.strip()]
    n, G, m = map(int, L[0]); names = L[1]
    c = Circuit.bare_circuit_with_labels(names) if hasattr(Circuit, 'bare_circuit_with_labels') else None
    for l in L[2:2+G]:
        c.add_gate(Gate(l[0], TT[l[3]], (l[1], l[2])))
    c.set_outputs([L[2+G][0]])
    return c, names
def ok(c, n=13):
    for x in range(1 << n):
        bits = [bool((x >> k) & 1) for k in range(n)]
        if c.evaluate(bits)[0] != (bin(x).count('1') >= 7): return False
    return True
def size(c): return c.gates_number()
def main():
    start, seed, mins, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    c, names = load(start)
    assert ok(c), 'start circuit is not MAJ_13'
    print('cirbo', cirbo.__file__, 'start size', size(c), flush=True)
    rnd = random.Random(seed); best = c; dl = time.time() + 60*mins; it = 0
    cur = c
    while time.time() < dl:
        it += 1
        kw = dict(max_subcircuit_size=rnd.choice([6, 7, 8, 9, 10]), cut_size=rnd.choice([4, 5, 6]),
                  cut_limit=rnd.choice([10, 25, 50]), solver_time_limit_sec=rnd.choice([5, 15, 30]))
        t0 = time.time()
        try:
            cand = minimize_subcircuits(cleanup(cur, use_heavy=True), 'XAIG', **kw)
            cand = cleanup(cand, use_heavy=True)
        except Exception as e:
            print('it', it, kw, 'error', repr(e)[:120], flush=True); continue
        good = ok(cand)
        print('it', it, kw, 'size', size(cand), 'correct', good, 'sec %.0f' % (time.time()-t0), flush=True)
        if good and size(cand) <= size(cur):
            cur = cand
            if size(cand) < size(best): best = cand; print('BEST', size(best), flush=True)
    print('END best', size(best), 'correct', ok(best), flush=True)
    open(out + '.size', 'w').write(str(size(best)) + '\n')
if __name__ == '__main__': main()
