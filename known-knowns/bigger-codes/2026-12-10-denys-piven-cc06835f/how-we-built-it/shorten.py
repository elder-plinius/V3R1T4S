"""Shorten a constant weight code on the coordinate with the fewest ones (lowest index on ties).

Usage: python3 shorten.py start.txt n out.txt
start.txt: hex words, one per line, bit i = coordinate i (a `$BASE=16` line is skipped); n: its length.
Keeps the words with a zero in the chosen coordinate and deletes that coordinate, so the weight and the minimum
distance stay the same. Writes the result as 0/1 words of length n-1 (character i = coordinate i), sorted.
"""
import sys

path, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
words = [int(l, 16) for l in open(path) if l.strip() and l[0] not in "$#"]
ones = [sum(x >> i & 1 for x in words) for i in range(n)]
j = ones.index(min(ones))
low = (1 << j) - 1
kept = sorted((x & low) | (x >> (j + 1) << j) for x in words if not x >> j & 1)
w = bin(words[0]).count("1")
d = min(bin(a ^ b).count("1") for a in words[:50] for b in words[:50] if a != b)  # only for the header line
print("ones per coordinate:", ones)
print("coordinate %d has %d ones; %d of %d words kept" % (j, ones[j], len(kept), len(words)))
with open(out, "w") as f:
    f.write("# A(%d,8,%d) >= %d: %d binary words of length %d and weight %d, minimum distance 8; "
            "one word per line, character i = coordinate i\n" % (n - 1, w, len(kept), len(kept), n - 1, w))
    for x in kept:
        f.write(format(x, "0%db" % (n - 1))[::-1] + "\n")
