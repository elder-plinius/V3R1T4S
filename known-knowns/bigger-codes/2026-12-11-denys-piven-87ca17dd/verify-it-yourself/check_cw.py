"""Check a binary constant weight code from the definition (Python 3 standard library only).

Usage: python3 check_cw.py FILE n d w [--lo=L] [--hi=H]

FILE holds one word per line; lines starting with '#' are comments. Two line formats, told apart
by the line length:
  - a 0/1 string of length n (character i = coordinate i);
  - a string of exactly w characters, the positions of the ones in increasing order, one
    character per position: '0'-'9' = 0-9, 'A'-'Z' = 10-35, 'a'-'z' = 36-61, '+' = 62, '/' = 63
    (used for large codes with n <= 64 so that the file stays below 1 MB; needs w != n).
Checks: alphabet, length n, weight exactly w, all words distinct, and every pair at Hamming
distance >= d, by two independent routes:
  1. pairs. Up to 2*10^8 pairs: popcount(x XOR y) for all M(M-1)/2 pairs, with the full distance
     histogram. Above that: for every word, every weight-w word at distance 2, 4, ..., d-2 from it
     (exchange j ones for j zeros, j < d/2) is generated and looked up in the set of words; any
     hit is a pair at distance < d, and every such pair is hit.
  2. two distinct words of weight w are at distance < d exactly when they share more than
     t = w - d/2 ones, so no (t+1)-subset of positions may occur in two words.
With --lo / --hi it also checks lo < M <= hi. Prints OK or FAIL on the last line; exit 0 only on OK.
"""
import sys
from collections import Counter
from itertools import combinations

ALPHA = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz+/"
ALL_PAIRS_LIMIT = 200_000_000


def parse_line(s, n, w):
    """Return (word as int with bit i = coordinate i, None) or (None, error text)."""
    if len(s) == n and not set(s) - {"0", "1"}:
        return int(s[::-1], 2), None
    if len(s) == w and w != n and n <= 64:
        pos = [ALPHA.find(ch) for ch in s]
        if min(pos) < 0 or max(pos) >= n:
            return None, "a position outside 0..%d" % (n - 1)
        if any(a >= b for a, b in zip(pos, pos[1:])):
            return None, "positions not strictly increasing"
        return sum(1 << p for p in pos), None
    return None, "neither a 0/1 string of length %d nor %d position characters" % (n, w)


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
        x, err = parse_line(s, n, w)
        if err:
            errors.append("line %d: %s" % (k, err))
            continue
        if x.bit_count() != w:
            errors.append("line %d: weight %d, not %d" % (k, x.bit_count(), w))
        words.append(x)
    M = len(words)
    wset = set(words)
    if len(wset) != M:
        errors.append("%d duplicate words" % (M - len(wset)))
    print("words: %d, distinct: %d" % (M, len(wset)))

    # route 1
    npairs = M * (M - 1) // 2
    if npairs <= ALL_PAIRS_LIMIT:
        hist = Counter()
        for i in range(M):
            x = words[i]
            hist.update((x ^ y).bit_count() for y in words[i + 1:])
        print("pairs: %d, distance histogram: %s" % (sum(hist.values()), dict(sorted(hist.items()))))
        dmin = min(hist) if hist else None
        if dmin is not None and dmin < d:
            errors.append("route 1: %d pairs at distance < %d" % (sum(v for k, v in hist.items() if k < d), d))
        print("route 1 minimum distance: %s" % dmin)
    else:
        lookups = hits = 0
        for x in wset:
            if x.bit_count() != w:
                continue
            ones = [1 << b for b in range(n) if x >> b & 1]
            zeros = [1 << b for b in range(n) if not x >> b & 1]
            for j in range(1, d // 2):
                for out in combinations(ones, j):
                    y0 = x
                    for b in out:
                        y0 ^= b
                    for inn in combinations(zeros, j):
                        y = y0
                        for b in inn:
                            y |= b
                        lookups += 1
                        if y in wset:
                            hits += 1
        print("pairs: %d (more than %d, so route 1 uses neighbourhoods)" % (npairs, ALL_PAIRS_LIMIT))
        print("route 1: %d lookups of weight-%d words at distance 2..%d from a word, %d hits" % (lookups, w, d - 2, hits))
        if hits:
            errors.append("route 1: %d ordered pairs at distance < %d" % (hits, d))
        print("route 1 minimum distance: %s" % (">= %d" % d if not hits else "< %d" % d))

    # route 2: no shared (t+1)-subset of ones
    t = w - d // 2
    seen = {}
    clash = 0
    for x in words:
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
    for e in errors[:20]:
        print("error:", e)
    if len(errors) > 20:
        print("error: ... and %d more" % (len(errors) - 20))
    print("FAIL" if errors else "OK: A(%d,%d,%d) >= %d" % (n, d, w, M))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
