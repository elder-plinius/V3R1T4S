#!/usr/bin/env python3
"""planted_bugs.py CODEFILE Q N D CLAIMED LB UB

Runs verify-it-yourself/check_qary.py on copies of the code with one planted fault each, and on one known code.
Each faulty copy must be rejected (exit status 1, last line FAIL); the known code must pass.
  1. pair moved too close: word 1 changed in the places where it differs from word 0, until it is at distance D-1
  2. bad symbol: the first symbol of word 1 set to Q (outside the alphabet)
  3. duplicated word: word 1 written over the last word
  known code: the ternary Golay code, 729 words of length 11 with minimum distance 5 (A3(11,5) = 729), built here
  as the cyclic code of length 11 over GF(3) with generator polynomial x^5 + x^4 - x^3 + x^2 - 1.
The copies are written to a temporary folder that is removed afterwards. Last line: PASS or FAIL.
"""
import itertools
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, 'check_qary.py')


def run(path, args):
    p = subprocess.run([sys.executable, CHECK, path] + [str(a) for a in args], capture_output=True, text=True)
    last = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ''
    return p.returncode, last


def golay():
    g = [2, 0, 1, 2, 1, 1]  # x^5 + x^4 - x^3 + x^2 - 1, coefficients of x^0 .. x^5, mod 3
    words = set()
    for m in itertools.product(range(3), repeat=6):
        c = [0] * 11
        for i, a in enumerate(m):
            for j, b in enumerate(g):
                c[i + j] = (c[i + j] + a * b) % 3
        words.add(''.join(map(str, c)))
    return sorted(words)


def main(argv):
    path, q, n, d, claimed, lb, ub = argv[1], int(argv[2]), int(argv[3]), int(argv[4]), int(argv[5]), int(argv[6]), int(argv[7])
    words = [ln.strip() for ln in open(path) if ln.strip() and not ln.startswith('#')]
    ok = True
    with tempfile.TemporaryDirectory() as t:
        w1 = list(words[1])
        diff = [j for j in range(n) if words[0][j] != w1[j]]
        for j in diff[:len(diff) - (d - 1)]:
            w1[j] = words[0][j]
        close = words[:1] + [''.join(w1)] + words[2:]
        bad = words[:1] + [str(q) + words[1][1:]] + words[2:]
        dup = words[:-1] + [words[1]]
        cases = [('pair moved too close (word 1 brought to distance %d from word 0)' % (d - 1), close),
                 ('bad symbol (word 1, place 0 set to %d)' % q, bad),
                 ('duplicated word (word 1 written over the last word)', dup)]
        for name, ws in cases:
            f = os.path.join(t, 'copy.txt')
            open(f, 'w').write(''.join(w + '\n' for w in ws))
            rc, last = run(f, [q, n, d, claimed, lb, ub])
            good = rc == 1 and last == 'FAIL'
            ok = ok and good
            print('planted bug: %s -> checker exit %d, last line %s (%s)' % (name, rc, last, 'rejected, as required' if good else 'NOT REJECTED'))
        f = os.path.join(t, 'golay.txt')
        G = golay()
        open(f, 'w').write(''.join(w + '\n' for w in G))
        rc, last = run(f, [3, 11, 5, 729, 0, 729])
        good = rc == 0 and last == 'PASS' and len(G) == 729
        ok = ok and good
        print('known code: ternary Golay code, %d words, length 11, d = 5 -> checker exit %d, last line %s (%s)' % (len(G), rc, last, 'accepted, as required' if good else 'NOT ACCEPTED'))
    print('PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
