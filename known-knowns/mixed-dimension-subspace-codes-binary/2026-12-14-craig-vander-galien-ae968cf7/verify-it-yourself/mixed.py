"""Check the dimensions and all unordered pairs of the mixed code."""
import hashlib
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path


def check(raw):
    words = []
    for line in raw.decode('ascii').splitlines():
        basis = line.split()
        vectors = [0]
        previous = -1
        for row in basis:
            if len(row) != 8 or set(row) - {'0', '1'} or '1' not in row:
                raise ValueError('row')
            i = row.index('1')
            if i <= previous or sum(b[i] == '1' for b in basis) != 1:
                raise ValueError('RREF')
            previous = i
            vectors += [int(row, 2) ^ x for x in vectors]
        words.append((len(basis), sum(1 << x for x in vectors)))
    hist = [0] * 9
    log = {1 << i: i for i in range(9)}
    for (r, a), (s, b) in combinations(words, 2):
        intersection = log[(a & b).bit_count()]
        rank = r + s - intersection
        d = 2 * rank - r - s
        if d < 3:
            raise ValueError('distance')
        hist[d] += 1
    return dict(sorted(Counter(r for r, a in words).items())), hist


if __name__ == '__main__':
    raw = Path(sys.argv[1]).read_bytes()
    counts, hist = check(raw)
    if counts != {0: 1, 3: 704, 4: 5005, 5: 701, 8: 1} or sum(hist) != 6412*6411//2:
        raise ValueError('count')
    if hashlib.sha256(raw).hexdigest() != sys.argv[2]:
        raise ValueError('digest')
    print('dimensions', counts)
    print('words', sum(counts.values()), 'pairs', sum(hist), 'distances 0..8', hist)
