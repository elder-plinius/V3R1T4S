#!/usr/bin/env python3
"""Trivial-edit floor for MAJ_13, EXHAUSTIVE over every way of fixing inputs.
Run from the package root:  python3 tools/floor.py
For each published circuit with m inputs (m >= 13) we try EVERY choice of which inputs are fixed to 0 and which to 1
(sets, not samples): all C(m,z) * C(m-z, m-13-z) assignments for z = 0..m-13 zeros. Then constant and functional
propagation (simp.simplify), and EVERY output wire, plain or negated, is tested against MAJ_13. The free inputs are
mapped to x1..x13 in order; MAJ_13 is symmetric, so the order of the free inputs does not change the circuit size.
Prints the count of combinations tried per file and the overall floor."""
import sys, itertools, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'how-we-built-it'))
import ckt, simp
PUB = os.path.join(here, '..', 'published')
n = 13
t13, full = ckt.inp_tts(n); tgt = ckt.target_maj(n)
def best_for(path, m):
    i, g, o = ckt.parse(path); best = None; tried = 0; hits = 0
    for z in range(0, m - n + 1):
        b = m - n - z
        for zs in itertools.combinations(range(m), z):
            rest = [j for j in range(m) if j not in zs]
            for os_ in itertools.combinations(rest, b):
                tried += 1
                tts = []; k = 0
                for j in range(m):
                    if j in zs: tts.append(0)
                    elif j in os_: tts.append(full)
                    else: tts.append(t13[k]); k += 1
                v = ckt.ev(i, g, full, tts)
                for oo in o:
                    for neg in (0, 1):
                        if (v[oo] ^ (full if neg else 0)) == tgt:
                            try: free, ng, no = simp.simplify(i, g, [oo], tts, full)
                            except Exception: continue
                            vv = ckt.ev(free, ng, full, t13)
                            if vv[no[0]] == tgt:
                                hits += 1
                                if best is None or len(ng) < best: best = len(ng)
    return best, tried, hits
files = [('maj13_size46.ckt', 13), ('maj15_size48.ckt', 15), ('sort13_size62.ckt', 13),
         ('sort14_size68.ckt', 14), ('sort15_size73.ckt', 15), ('sort16_size83.ckt', 16)]
floor = None
for f, m in files:
    b, tried, hits = best_for(os.path.join(PUB, f), m)
    print('%-20s m=%2d combinations tried (exhaustive) %5d, correct MAJ_13 circuits found %5d, best %s' % (f, m, tried, hits, b))
    if b is not None and (floor is None or b < floor): floor = b
print('FLOOR', floor)
