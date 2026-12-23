"""Where the start code comes from: shorten a code of the table at one coordinate and compare with another file.
Reads a table code file P of length n+1 ($BASE=16, one hexadecimal number per line), keeps the words whose bit of
value 2^k is 0, deletes that bit (bits above it move down by one) and compares the result, as a set of numbers and in
file order, with the table code file Q of length n.
usage: python3 shorten.py P Q k
Python 3 standard library only."""
import sys


def load(p):
    lines = [l.strip() for l in open(p, encoding='ascii') if l.strip()]
    assert lines[0].replace(' ', '') == '$BASE=16', lines[0]
    return [int(x, 16) for x in lines[1:]]


P, Q, k = load(sys.argv[1]), load(sys.argv[2]), int(sys.argv[3])
low = (1 << k) - 1
kept = [x for x in P if not x >> k & 1]
short = [(x & low) | ((x >> (k + 1)) << k) for x in kept]
print('%s: %d words; %d with bit 2^%d equal to 0' % (sys.argv[1].split('/')[-1], len(P), len(kept), k))
print('%s: %d words' % (sys.argv[2].split('/')[-1], len(Q)))
print('shortened code equals it as a set: %s; in the same order: %s' % (set(short) == set(Q), short == Q))
for j in range(26):
    print('bit 2^%d: %d words with that bit 0' % (j, sum(1 for x in P if not x >> j & 1)))
