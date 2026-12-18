"""Deterministic incidence and linear-difference certificate for one lift."""
import base64
from collections import defaultdict
from functools import lru_cache
import hashlib
import json
import lzma
from math import comb
from pathlib import Path
import subprocess
import sys
import tempfile


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def pivots(a, n):
    p = [x & -x for x in a]
    require(all(type(x) is int and 0 < x < (1 << n) for x in a), 'range')
    require(p == sorted(set(p)) and [x & sum(p) for x in a] == p, 'RREF')
    return p


def span(a):
    v = [0]
    for x in a:
        v += [x ^ z for z in v]
    return v


def flats(a):
    points = span(a)
    for f in range(1, len(points)):
        yield frozenset(x for i, x in enumerate(points) if not (i & f).bit_count() % 2)


POLY = [0, 0, 7, 11, 19, 37, 67, 131, 285, 529, 1033, 2053]


@lru_cache(None)
def rank_test(w, h):
    # A nonzero rank-one matrix has precisely one nonzero row value.
    for z in range(1, 1 << w):
        values = [0]
        for j in range(h):
            values += [x ^ z for x in values]
            z <<= 1
            if z >> w:
                z ^= POLY[w]
        require(0 not in values[1:], 'rank-one difference')
    return ((1 << h) - 1) * ((1 << w) - 1)


def check(c, n, size):
    require(c['n'] == n and n in (12,17,18,19), 'ambient dimension')
    m = n - 8
    layers = [0, 0, 0]
    same = 0
    tests = {}
    def block(a, e):
        nonlocal same
        r, s = len(a), len(e)
        require(r+s == 4, 'dimension')
        pivots(a, 8)
        p = pivots(e, m)
        w = m - s
        h = r if m == 4 else 4
        tests[w,h] = rank_test(w,h)
        free = (r-1)*w
        if m > 4:
            require(p == e, 'variable template')
            free += sum(m-x.bit_length()-(s-i-1) for i,x in enumerate(p))
        layers[s] += 1 << free
        same += comb(1 << free, 2)

    covered = set()
    require(len(c['seed']) == 5005, 'seed size')
    for a in c['seed']:
        block(a, [])
        for f in flats(a):
            require(f not in covered, 'repeated seed plane')
            covered.add(f)
    barred = defaultdict(set)
    require(len(c['planes']) == (15 if m == 4 else m), 'group count')
    for i, group in enumerate(c['planes']):
        key = i+1 if m == 4 else 1 << i
        for a in group:
            block(a, [key])
            f = frozenset(span(a))
            require(f not in covered, 'covered or repeated plane')
            covered.add(f)
            for line in flats(a):
                require(line not in barred[key], 'shared line in plane group')
                barred[key].add(line)
    points = defaultdict(set)
    used = set()
    for x, y, a, b in c['lines']:
        block([a,b], [x,y])
        line = frozenset(span([a,b]))
        require(points[x,y].isdisjoint(line-{0}), 'shared front point')
        points[x,y].update(line-{0})
        for tag in ([x,y,x^y] if m == 4 else [x,y]):
            require(line not in barred[tag], 'line-plane containment')
            require((tag,line) not in used, 'reused line at intersecting tails')
            used.add((tag,line))

    data = lzma.decompress(base64.b64decode(c['inner'], validate=True))
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/'inner')
        subprocess.run(['c++','-O3','-std=c++17',str(Path(__file__).with_name('inner.cpp')),'-o',exe],check=True)
        inner = int(subprocess.check_output([exe, str(m)], input=data))
    total = sum(layers) + inner
    require(total == size and len(data) == 8*inner, 'size')
    inside = comb(inner,2)
    between = sum(comb(x,2) for x in layers) - same
    cross = sum(x*y for i,x in enumerate(layers) for y in (layers+[inner])[i+1:])
    require(same + between + cross + inside == comb(size,2), 'pair coverage')
    print('nonzero rank-one errors by (width, active rows)', tests)
    print('layers', layers+[inner], 'inner planes', 15*inner, 'words',total)
    print('same block, different blocks in layer, cross-layer, inner pairs',same,between,cross,inside)
    print('pairs with stacked rank at least 6',comb(size,2))


if __name__ == '__main__':
    raw = Path(sys.argv[1]).read_bytes()
    check(json.loads(raw), int(sys.argv[2]), int(sys.argv[3]))
    require(hashlib.sha256(raw).hexdigest() == sys.argv[4], 'digest')
