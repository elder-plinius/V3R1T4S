#!/usr/bin/env python3
"""check_qary.py CODEFILE Q N D CLAIMED LB UB [SHA256]

Exact check, Python 3 standard library only, that CODEFILE (one word per line, after optional lines starting with '#')
is a set of CLAIMED distinct words of length N over the symbols 0..Q-1 with minimum Hamming distance D, and that
CLAIMED is above the table lower bound LB and not above the upper bound UB.

Minimum distance, without sampling: two distinct words are at distance at most D-1 exactly when they agree after
deleting some D-1 places (the places where they differ, padded with any others). For every set S of D-1 places the
program writes each word with the places in S replaced by a blank and checks that the M results are distinct; all
binom(N, D-1) sets are tried. It then finds a pair at distance exactly D the same way with D places, so the printed
minimum distance is exact. Last line: PASS or FAIL; exit status 0 only on PASS.
"""
import hashlib
import itertools
import sys


def main(argv):
    if len(argv) < 8:
        print(__doc__)
        print("FAIL")
        return 2
    path, q, n, d, claimed, lb, ub = argv[1], int(argv[2]), int(argv[3]), int(argv[4]), int(argv[5]), int(argv[6]), int(argv[7])
    want = argv[8] if len(argv) > 8 else None
    raw = open(path, 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    print("file sha256", sha)
    ok = True
    if want and sha != want:
        print("sha256 differs from the expected", want)
        ok = False
    lines = [ln.strip() for ln in raw.decode('ascii').splitlines()]
    words = [ln for ln in lines if ln and not ln.startswith('#')]
    alphabet = set('0123456789'[:q])
    print("q = %d, n = %d, d = %d, words read: %d" % (q, n, d, len(words)))
    for i, w in enumerate(words):
        if len(w) != n:
            print("word %d has length %d" % (i, len(w)))
            ok = False
            break
        if not set(w) <= alphabet:
            print("word %d has a symbol outside 0..%d" % (i, q - 1))
            ok = False
            break
    if not ok:
        print("FAIL")
        return 1
    m = len(words)
    if len(set(words)) != m:
        print("repeated word: %d distinct of %d" % (len(set(words)), m))
        print("FAIL")
        return 1
    print("distinct words: %d" % m)

    def collision(k):
        # a pair of words that agree after deleting some k places, or None; tries all binom(n, k) sets
        for S in itertools.combinations(range(n), k):
            keep = [j for j in range(n) if j not in S]
            seen = {}
            for i, w in enumerate(words):
                key = ''.join(w[j] for j in keep)
                if key in seen:
                    return seen[key], i, S
                seen[key] = i
        return None

    c = collision(d - 1)
    if c is not None:
        a, b, S = c
        dist = sum(x != y for x, y in zip(words[a], words[b]))
        print("words %d and %d agree outside places %s: distance %d < %d" % (a, b, S, dist, d))
        print("FAIL")
        return 1
    print("deletion test: no two words agree after deleting any %d places (all %d sets), so every pair is at distance >= %d"
          % (d - 1, len(list(itertools.combinations(range(n), d - 1))), d))
    c = collision(d)
    if c is not None:
        a, b, S = c
        dist = sum(x != y for x, y in zip(words[a], words[b]))
        print("words %d and %d are at distance %d" % (a, b, dist))
        print("minimum distance: %d" % dist)
    else:
        print("no pair at distance %d: minimum distance above %d" % (d, d))
    if m != claimed:
        print("size %d differs from the claimed %d" % (m, claimed))
        ok = False
    if not (lb < m <= ub):
        print("size %d is not above the lower bound %d and at most the upper bound %d" % (m, lb, ub))
        ok = False
    else:
        print("table lower bound %d, upper bound %d, size %d: margin over the lower bound %d" % (lb, ub, m, m - lb))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
