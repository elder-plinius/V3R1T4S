#!/usr/bin/env python3
"""Exact check of a mixed binary/ternary code against a cell of Brouwer's table N(m,n,d).

usage: python3 check_mixed.py CODE_FILE m n d claimed_size table_lower_bound table_upper_bound [expected_sha256]

The code file has one word per line: m binary digits (0 or 1) followed by n ternary digits (0, 1 or 2), m+n
characters with no separators; lines starting with '#' are comments. Checks: every word has length m+n, digits
0/1 in the first m places and 0/1/2 in the last n; all words distinct; the Hamming distance (number of places
where two words differ) of every pair is >= d, computed for all pairs, no sampling; the number of words equals the
claimed size, is strictly greater than the table's lower bound and not greater than its upper bound. Prints PASS or
FAIL on the last line.

Method for the all-pairs distances (Python standard library only): for every place p and symbol s, a bitset over
the words (a Python int, bit j set when word j has symbol s at place p). For word i, the places where word j agrees
with word i are counted for all j > i at once with a bit-sliced adder over these bitsets; the counts give the
distance distribution of all pairs. A second, independent test, using the deletion argument, looks for two words
equal after deleting d-1 places: two distinct words at distance at most d-1 agree after deleting the places where
they differ (padded to d-1 places), so no collision means minimum distance >= d.
"""
import hashlib
import itertools
import sys
from collections import Counter


def read_words(raw, m, n):
    words = [l.strip() for l in raw.decode("ascii", "replace").splitlines() if l.strip() and not l.startswith("#")]
    bad = []
    for k, s in enumerate(words, 1):
        if len(s) != m + n:
            bad.append("word %d has length %d, not %d" % (k, len(s), m + n))
        elif set(s[:m]) - {"0", "1"}:
            bad.append("word %d has a symbol other than 0 and 1 in its first %d (binary) places" % (k, m))
        elif set(s[m:]) - {"0", "1", "2"}:
            bad.append("word %d has a symbol other than 0, 1 and 2 in its last %d (ternary) places" % (k, n))
    return words, bad


def add_bit(planes, x):
    """Add the 0/1 bitset x to the bit-sliced counter planes (least significant plane first)."""
    carry = x
    for k in range(len(planes)):
        if not carry:
            return
        planes[k], carry = planes[k] ^ carry, planes[k] & carry
    planes.append(carry)


def distance_distribution(words, L):
    M = len(words)
    sym = {}
    for p in range(L):
        for j, s in enumerate(words):
            key = (p, s[p])
            sym[key] = sym.get(key, 0) | (1 << j)
    dist = Counter()
    full = (1 << M) - 1
    for i, s in enumerate(words):
        later = full & ~((1 << (i + 1)) - 1)
        if not later:
            break
        planes = []
        for p in range(L):
            add_bit(planes, sym[(p, s[p])] & later)
        while len(planes) < L.bit_length():
            planes.append(0)
        # agree count a -> distance L - a
        for a in range(L + 1):
            sel = later
            for k, pl in enumerate(planes):
                sel &= pl if (a >> k) & 1 else ~pl
                if not sel:
                    break
            if sel:
                dist[L - a] += bin(sel).count("1")
    return dist


def deletion_test(words, L, d):
    """True if no two words are equal after deleting some d-1 places (that is, no pair at distance < d)."""
    for places in itertools.combinations(range(L), d - 1):
        keep = [p for p in range(L) if p not in places]
        seen = set()
        for s in words:
            key = "".join(s[p] for p in keep)
            if key in seen:
                return False, places
            seen.add(key)
    return True, None


def main(argv):
    path = argv[1]
    m, n, d, claimed, lb, ub = (int(x) for x in argv[2:8])
    sha = argv[8] if len(argv) > 8 else None
    raw = open(path, "rb").read()
    ok = True
    if sha is not None:
        got = hashlib.sha256(raw).hexdigest()
        print("file sha256", got)
        if got != sha:
            print("sha256 differs from the expected", sha)
            ok = False
    words, bad = read_words(raw, m, n)
    L = m + n
    print("m = %d binary places, n = %d ternary places, d = %d, words read: %d" % (m, n, d, len(words)))
    for b in bad[:10]:
        print(b)
    if bad:
        print("%d malformed words" % len(bad))
        print("FAIL")
        return 1
    if len(set(words)) != len(words):
        print("duplicate words: %d lines, %d distinct" % (len(words), len(set(words))))
        ok = False
    dist = distance_distribution(words, L)
    pairs = sum(dist.values())
    print("pairs checked: %d of %d (all of them)" % (pairs, len(words) * (len(words) - 1) // 2))
    if pairs != len(words) * (len(words) - 1) // 2:
        ok = False
    print("distance distribution: " + " ".join("%d:%d" % kv for kv in sorted(dist.items())))
    mind = min(dist) if dist else None
    print("minimum distance:", mind)
    if mind is None or mind < d:
        ok = False
    dt, places = deletion_test(words, L, d)
    print("deletion test (no two words equal after deleting any %d places): %s" % (d - 1, "holds" if dt else
          "fails at places %s" % (places,)))
    if not dt:
        ok = False
    M = len(words)
    if M != claimed:
        print("size %d differs from the claimed %d" % (M, claimed))
        ok = False
    print("table lower bound %d, upper bound %d, size %d: margin over the lower bound %d" % (lb, ub, M, M - lb))
    if not (lb < M <= ub):
        ok = False
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
