"""Small difference table for a by-hand check of bases.txt; independent of the constructor and expand.py.
Usage: python3 -B orbits.py bases.txt lines.txt. No external modules or files.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys


def require(ok, why):
    if not ok:
        raise ValueError(why)


def triples(s):
    """Orbit of a seed row under translation within the fibres (can have size 1)."""
    words = []
    for d in range(3):
        row = tuple(sorted(3*i + (u+d) % 3 for i, u in map(lambda x: divmod(x, 3), s)))
        if row not in words:
            words.append(row)
    return words


def slot(a, b):
    i, j = sorted((a, b))
    return i//3, j//3, 0 if i//3 == j//3 else (j-i) % 3


def audit(base_file, line_file):
    seeds = [tuple(map(int, z.split())) for z in Path(base_file).read_text(encoding='ascii').splitlines()
             if z and not z.startswith('#')]
    require(len(seeds) == 43, 'seed count')
    for j, t in enumerate(seeds):
        require(tuple(sorted(set(t))) == t and len(t) == (4 if j < 11 else 3)
                and 0 <= t[0] and t[-1] < 33, 'seed format')
    core = range(33)
    # Each unordered pair has orbit length three; count one stamp per orbit.
    expected = Counter(slot(x, y) for x, y in combinations(core, 2))
    require(set(expected.values()) == {3}, 'pair orbit sizes')
    stamps = {}

    def stamp(key, category):
        require(key in expected and key not in stamps, 'bad or repeated slot: '+str(key))
        stamps[key] = category

    rows = []
    for i, t in enumerate(seeds[:11]):
        require(len(triples(t)) == 3, 'neighbourhood orbit')
        rows.extend(triples(t))
        for x in t:
            require(x//3 != i, 'same-fibre neighbour')
            j, r = divmod(x, 3)
            require(3*i+(-r) % 3 in seeds[j], 'asymmetric neighbourhoods')
            if i < j:
                stamp(slot(3*i, x), 'E')
        for a, b in combinations(t, 2):
            stamp(slot(a, b), 'N')
    rows.extend([(37, 38, 39, 40), (33, 34, 35, 36)])
    for t in seeds[11:]:
        # A fixed triple already contains all three pairs of its within-fibre orbit.
        if len(triples(t)) == 1:
            require(t[0]//3 == t[-1]//3, 'unexpected fixed triple')
            stamp(slot(t[0], t[1]), 'T')
        else:
            for a, b in combinations(t, 2):
                stamp(slot(a, b), 'T')
    require(stamps.keys() == expected.keys(), 'uncovered orbit')
    classes = []
    for start in (11, 16):
        classes.append([z for t in seeds[start:start+5] for z in triples(t)])
    for start in (21, 32):
        batch = [triples(t) for t in seeds[start:start+11]]
        require(all(len(word) == 3 for word in batch), 'fixed triple in a moving class')
        classes.extend(zip(*batch))
    for h, cl in enumerate(classes, 33):
        require(sorted(x for t in cl for x in t) == list(core), 'not a partition')
        rows.extend(t+(h,) for t in cl)
    require(len(rows) == 123 and len(classes) == 8, 'class count')
    require(Path(line_file).read_bytes() == ''.join(' '.join(map(str, row))+'\n' for row in rows).encode(),
            'does not reproduce the exact incidence list')
    print('i/j', ' '.join('%3d' % i for i in range(11)))
    for i in range(11):
        print('%3d' % i, ' '.join('   ' if i > j else ('  '+stamps[i,i,0]) if i == j else
                               ''.join(stamps[i,j,d] for d in range(3)) for j in range(11)))
    for label, n in sorted(Counter(stamps.values()).items()):
        print(label, 'orbits', n, 'pairs', 3*n)
    print('orbits', len(stamps), 'core pairs', sum(expected.values()), 'partitions', len(classes), 'lines', len(rows))
    print('PASS')


if __name__ == '__main__':
    audit(*sys.argv[1:])
