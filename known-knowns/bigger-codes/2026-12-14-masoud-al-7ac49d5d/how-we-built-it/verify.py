"""Verify a binary constant weight code.

Usage:
    python verify.py codes/d6/a26.6.11.12514.txt        # n, d, w (and size) read from the name
    python verify.py <file> <n> <d> <w>

The file holds one word per line in hexadecimal (an optional first line `$BASE=16`; lines
starting with `#` are ignored). Checks: words are distinct, fit in n bits, have weight w, and
every pair is at Hamming distance >= d (all pairs, nothing sampled). Prints one line starting
with OK or FAIL; the exit code is 0 only for OK.
"""
import os
import re
import sys

try:
    import numpy as np
except ImportError:  # pure Python fallback, slower
    np = None


def load(path):
    words = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith(("$", "#")):
            continue
        words.append(int(line.split()[0], 16))
    return words


def popcount(x):
    if hasattr(np, "bitwise_count"):
        return np.bitwise_count(x)
    pc = np.zeros(x.shape, dtype=np.uint8)
    y = x.copy()
    while y.any():
        pc += (y & np.uint64(1)).astype(np.uint8)
        y >>= np.uint64(1)
    return pc


def min_distance(C):
    if len(C) < 2:
        return 99
    if np is not None:
        a = np.array(C, dtype=np.uint64)
        best = 64
        for i in range(0, len(a), 1024):
            k = min(1024, len(a) - i)
            pc = popcount(a[i:i + k, None] ^ a[None, i:])
            pc[np.arange(k), np.arange(k)] = 255  # each word against itself
            best = min(best, int(pc.min()))
        return best
    from itertools import combinations
    return min((x ^ y).bit_count() for x, y in combinations(C, 2))


def main():
    path = sys.argv[1]
    m = re.match(r"a(\d+)\.(\d+)\.(\d+)(?:\.(\d+))?", os.path.basename(path))
    if len(sys.argv) >= 5:
        n, d, w = (int(x) for x in sys.argv[2:5])
        size = None
    elif m:
        n, d, w = int(m.group(1)), int(m.group(2)), int(m.group(3))
        size = int(m.group(4)) if m.group(4) else None
    else:
        sys.exit("FAIL: give n d w, or name the file a<n>.<d>.<w>.<size>.txt")
    C = load(path)
    errors = []
    if len(set(C)) != len(C):
        errors.append("duplicate words")
    if any(x >= 1 << n for x in C):
        errors.append(f"a word longer than {n} bits")
    if any(bin(x).count("1") != w for x in C):
        errors.append(f"a word with weight other than {w}")
    if size is not None and size != len(C):
        errors.append(f"file name says {size} words, file has {len(C)}")
    dmin = None
    if not errors:
        dmin = min_distance(C)
        if dmin < d:
            errors.append(f"minimum distance {dmin} < {d}")
    if errors:
        print(f"FAIL: A({n},{d},{w}) {len(C)} words: " + "; ".join(errors))
        sys.exit(1)
    pairs = len(C) * (len(C) - 1) // 2
    print(f"OK: A({n},{d},{w}) >= {len(C)}: {len(C)} words, length {n}, weight {w}, "
          f"minimum distance {dmin} ({pairs} pairs checked)")


if __name__ == "__main__":
    main()
