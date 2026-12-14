"""Check a binary constant weight code from the definition (Python 3 standard library only).

Usage: python3 check_cw.py FILE n d w [--lo L] [--hi H]

FILE holds one word per line as a 0/1 string of length n; lines starting with '#' are comments.
Checks: alphabet, length n, weight exactly w, all words distinct, and every pair at Hamming
distance >= d, by two independent routes:
  1. all M(M-1)/2 pairs: popcount(x XOR y), with the full distance histogram;
  2. two distinct words of weight w are at distance < d exactly when they share more than
     t = w - d/2 ones, so no (t+1)-subset of positions may occur in two words.
With --lo / --hi it also checks lo < M <= hi. Prints OK or FAIL on the last line; exit 0 only on OK.
"""
import sys
from collections import Counter
from itertools import combinations


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    opts = {a.split("=")[0]: int(a.split("=")[1]) for a in argv if a.startswith("--")}
    path, n, d, w = args[0], int(args[1]), int(args[2]), int(args[3])
    errors = []
    words = []
    for k, line in enumerate(open(path, encoding="ascii"), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if len(s) != n or set(s) - {"0", "1"}:
            errors.append("line %d: not a 0/1 string of length %d" % (k, n))
            continue
        if s.count("1") != w:
            errors.append("line %d: weight %d, not %d" % (k, s.count("1"), w))
        words.append(int(s[::-1], 2))  # bit i = character i
    M = len(words)
    if len(set(words)) != M:
        errors.append("%d duplicate words" % (M - len(set(words))))
    print("words: %d, distinct: %d" % (M, len(set(words))))

    # route 1: every pair
    hist = Counter()
    for i in range(M):
        x = words[i]
        hist.update((x ^ y).bit_count() for y in words[i + 1:])
    print("pairs: %d, distance histogram: %s" % (sum(hist.values()), dict(sorted(hist.items()))))
    dmin = min(hist) if hist else None
    if dmin is not None and dmin < d:
        errors.append("route 1: %d pairs at distance < %d" % (sum(v for k, v in hist.items() if k < d), d))
    print("route 1 minimum distance: %s" % dmin)

    # route 2: no shared (t+1)-subset of ones
    t = w - d // 2
    seen = {}
    clash = 0
    for i, x in enumerate(words):
        ones = [b for b in range(n) if x >> b & 1]
        for sub in combinations(ones, t + 1):
            if sub in seen and seen[sub] != x:
                clash += 1
            seen.setdefault(sub, x)
    print("route 2: %d subsets of size %d, %d clashes" % (len(seen), t + 1, clash))
    if clash:
        errors.append("route 2: %d (t+1)-subsets occur in two words" % clash)

    if "--lo" in opts and not M > opts["--lo"]:
        errors.append("size %d does not exceed the lower bound %d" % (M, opts["--lo"]))
    if "--hi" in opts and not M <= opts["--hi"]:
        errors.append("size %d exceeds the upper bound %d (a bug)" % (M, opts["--hi"]))
    for e in errors:
        print("error:", e)
    print("FAIL" if errors else "OK: A(%d,%d,%d) >= %d" % (n, d, w, M))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
