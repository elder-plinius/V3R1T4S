"""Stronger conic screen of the smaller models. Adds Johnson recursion inside fibers."""

from solve import Search, np, Path, json, sys
from conic import conic
from model import Model, rows, distances
from shell import products
from math import lcm
from functools import cache

from fiber import blocks, rec


class Enhanced(Model):
    def __init__(self, t, M):
        super().__init__(t, M)
        self.extra = []
        self.usedC = set()

    @cache
    def stronger(self):
        b, n, q, d = self.spec
        u = {}
        for r, x, y, i, j, k in self.items:
            if not i or not j or (r, k) in u:
                continue
            u[r, k] = rec(blocks(b, n, q, x, y), d)
        cuts = []
        for (r, k), h in u.items():
            if h < self.bounds.get((r, k), self.M):
                typ = self.keys[r]
                cuts.append((["R", *self.D[k], *map(list, typ[:3]), typ[3], h], {k: h, r: -1}))
        return cuts

    def linear(self):
        yield from super().linear()
        yield from self.stronger()
        yield from self.extra

    @cache
    def data(self):
        b, n, q, d = self.spec
        C = [v for r, v, h in rows(*self.spec, self.M) if r[0] == "K"]
        G = [[v for k, v in zip(distances(*self.spec), c) if k in self.ids] for c in C]
        H = np.array(G, dtype=float)
        return G, H / H[:, 0, None], products(b, n, q)

    def cosets(self, x):
        G, H, (U, V, T) = self.data()
        M = self.M
        rhs = M % T * (T - M % T)
        gap = (rhs - V @ (H @ x[: len(self.D)] * M)) / T
        added = []
        for j in np.argsort(-gap):
            if gap[j] < 1.0e-5 or len(added) >= 12:
                break
            a, t = U[j]
            key = ["C", list(a), list(t)]
            if str(key) in self.usedC:
                continue
            self.usedC.add(str(key))
            den = lcm(*(G[i][0] for i in np.flatnonzero(V[j])))
            out = {k: 0 for k in range(len(self.D))}
            for i in np.flatnonzero(V[j]):
                v = int(V[j, i]) * (den // G[i][0]) * M
                for k, h in enumerate(G[i]):
                    out[k] += v * h
            out[0] -= den * int(rhs[j])
            added.append((key, out))
        self.extra.extend(added)
        return added


class ExtraSearch(Search):
    model = Enhanced

    def integer(self, H, B):
        super().integer(H, B)
        for tag, v in self.m.cosets(H[0]):
            self.add(tag, v)
