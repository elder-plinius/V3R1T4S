"""Integer rows for b binary coordinates and n q-ary coordinates. Binary is n=0.
Variables count ONE orientation per orbit under simultaneous permutations of x,y,z.
"""

from collections import defaultdict
from itertools import product
from math import comb
from functools import cache
from pathlib import Path
import re, sys


from triples import kernel
from dual import rows, distances


def decode(t):
    a, n, d = map(int, re.findall(r"\d+", t))
    if t.startswith("N"):
        return a, n, 3, d
    if a == 2:
        return n, 0, 3, d
    return 0, n, a, d


@cache
def patterns(n, q):
    # x differs alone at p, y at b, z at c. There are f rainbow positions.
    return [
        (p, b, c, f)
        for p in range(n + 1)
        for b in range(n - p + 1)
        for c in range(n - p - b + 1)
        for f in range(n - p - b - c + 1 if q != 2 else 1)
    ]


def side(u):
    p, b, c, f = u
    return p + b + f, p + c + f, b + c + f


def orbit(a, b):
    return (*sorted(zip(a[:3], b[:3])), b[3])


def count(n, q, u):
    p, b, c, f = u
    return comb(n - b - c - f, p) * (q - 1) ** p * comb(b + c + f, f) * comb(b + c, b) * (q - 2) ** f


# For each part of a composition, (number of slots, placements per candidate).
def slots(n, q, u):
    p, b, c, f = u
    a = b + c + f
    return [(n - a, n - a - p), ((n - a) * (q - 1), p), (a, b), (a, c), (a * (q - 2), f)]


def energy(m, v):
    if not m:
        return 0
    t, r = divmod(v, m)
    return t * t * m + (2 * t + 1) * r


@cache
def cap(parts, length, d, size):
    # Stop at any size ruled out by the distance sum. An unrestricted larger
    # fiber would contain that many words. size is the whole ambient fiber.
    for w in range(2, min(120, size) + 1):
        if sum(energy(m, v * w) for m, v in parts) > length * w * w - d * w * (w - 1):
            return w - 1
    return size


class Model:
    def __init__(self, t, M):
        self.t = t
        b, n, q, d = self.spec = decode(t)
        self.M = M
        self.D = [k for k in distances(*self.spec) if n or k[0] % 2 == 0]
        self.ids = {k: h for h, k in enumerate(self.D)}
        self.T = {}
        self.pair = {}
        for i, j in self.D:
            r = orbit((i, 0, 0, 0), (j, 0, 0, 0))
            self.pair[i, j] = self.T.setdefault(r, len(self.T))
        self.items = []
        self.eqs = {k: defaultdict(int, {r: -M}) for k, r in self.pair.items()}
        self.bounds = {}
        self.scale = [
            max(1, M * comb(b, i) * comb(n, j) * (q - 1) ** j / (2**b * q**n)) if i + j else 1
            for i, j in self.D
        ]
        for a, h in product(patterns(b, 2), patterns(n, q)):
            i, j, k = zip(side(a), side(h))
            if k not in self.ids or i not in self.ids or j not in self.ids:
                continue
            typ = orbit(a, h)
            r = self.T.setdefault(typ, len(self.T))
            self.items.append((r, a, h, self.ids[i], self.ids[j], self.ids[k]))
            self.eqs[k][r] += 1
            num = count(b, 2, a) * count(n, q, h)
            if r >= len(self.scale):
                self.scale.append(max(0.005, self.scale[self.ids[k]] * num * M / (2**b * q**n)))
            if i != (0, 0) and j != (0, 0):
                U = cap(tuple(slots(b, 2, a) + slots(n, q, h)), b + n, d, num)
                if U < M - (2 if sum(k) else 1):
                    self.bounds[r, self.ids[k]] = U
        self.keys = list(self.T)
        assert self.scale[0] == 1 and self.pair == self.ids

    def linear(self):
        b, n, q, d = self.spec
        M = self.M
        for k, v in self.eqs.items():
            yield ["E", *k], v
        for tag, c, lb in rows(b, n, q, d, M):
            v = {self.ids[k]: M * x for k, x in zip(distances(*self.spec), c) if k in self.ids}
            v[0] -= lb
            yield list(tag), v
        for (r, k), U in self.bounds.items():
            # type key is in (binary,q)-singleton coordinates, plus rainbow count
            typ = self.keys[r]
            yield ["B", *self.D[k], *map(list, typ[:3]), typ[3], U], {k: U, r: -1}
        for a, t in product(range(b + 1), range(n + 1)):
            if not 0 < a + t <= b + n - d:
                continue
            base = 2**a * q**t
            if base > 2 * M:
                continue
            cap0 = 2 ** min(b - a, b + n - d + 1 - a - t) * q ** max(0, n - t - d + 1)
            cub = defaultdict(int)
            for r, x, h, i, j, k in self.items:
                cub[r] += comb(b - sum(x), a) * comb(n - sum(h), t)
            for z in [M // base]:
                for side in [0, 1]:
                    sign = 1 - 2 * side
                    U = side * cap0
                    v = defaultdict(int, {r: sign * M * h for r, h in cub.items() if h})
                    for (i, j), r in self.pair.items():
                        v[r] += M * (U - sign * (2 * z + 1)) * comb(b - i, a) * comb(n - j, t)
                    v[0] += (
                        comb(b, a)
                        * comb(n, t)
                        * ((sign * z * (z + 1) - U * (2 * z + 1)) * M + U * z * (z + 1) * base)
                    )
                    yield ["F", a, t, z, side], v

    def block(self, l, s, h):
        b, n, q, d = self.spec
        for r, x, y, i, j, k in self.items:
            f = kernel(2, 0, l, b - sum(x), *x) * kernel(q, s, h, n - sum(y), *y)
            if f:
                yield r, i, j, f
