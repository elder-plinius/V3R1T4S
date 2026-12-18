"""Numerical search only. Every saved witness has an exact integer margin."""

import os

os.environ.update(
    OPENBLAS_NUM_THREADS="1",
    OMP_NUM_THREADS="1",
    MKL_NUM_THREADS="1",
    RAYON_NUM_THREADS="1",
    VECLIB_MAXIMUM_THREADS="1",
)
import json, sys
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from model import Model


class Search:
    model = Model

    def __init__(self, t, M):
        m = self.m = self.model(t, M)
        R = len(m.T)
        self.scale = np.array(m.scale)
        self.rows = []
        self.weights = []
        self.tags = []
        self.used = set()
        for tag, row in m.linear():
            if tag[0] == "B" and row[m.ids[tuple(tag[1:3])]] > max(35, M // 8):
                continue
            self.add(tag, row)
        self.e = len(m.D)
        self.psd = []
        self.size = R

    def add(self, tag, row):
        if str(tag) in self.used:
            return
        v = {i: float(h) * self.scale[i] for i, h in row.items() if h}
        if not v or (tag[0] != "E" and min(v.values()) >= 0):
            return
        self.used.add(str(tag))
        a = max(map(abs, v.values()))
        self.weights.append(a)
        self.tags.append(tag)
        self.rows.append({i: f / a for i, f in v.items()})

    def matrix(self):
        r = []
        c = []
        dat = []
        for k, row in enumerate(self.rows):
            for i, f in row.items():
                r.append(k)
                c.append(i)
                dat.append(f)
        return sp.csr_matrix((dat, (r, c)), shape=(len(self.rows), self.size))

    def blocks(self):
        m = self.m
        b, n, q, d = m.spec
        for l in range(b // 2 + 1):
            for s in range(n + 1):
                for h in range((n - s) // 2 + 1):
                    G = [i for i, (a, j) in enumerate(m.D) if l <= a <= b - l and s + h <= j <= n - h]
                    if not G:
                        continue
                    ids = {k: i for i, k in enumerate(G)}
                    k = len(G)
                    dat = []
                    rows = []
                    cols = []
                    for r, i, j, f in m.block(l, s, h):
                        rows.append(ids[i] * k + ids[j])
                        cols.append(r)
                        dat.append(f)
                    if not dat:
                        continue
                    B = sp.csr_matrix(
                        (np.array(dat, dtype=float), (rows, cols)), shape=(k * k, self.size)
                    )
                    self.psd.append(((l, s, h), G, B))

    def vector(self, mode, G, B, u):
        v = np.rint(u / max(abs(u)) * 10**9).astype(np.int64)
        if not np.any(v):
            return
        x = np.zeros(len(self.m.D), dtype=np.int64)
        x[G] = v
        coeff = B.T @ np.outer(v.astype(float), v).ravel()
        self.add(["S", *mode, x.tolist()], {i: coeff[i] for i in np.flatnonzero(coeff)})

    def separate(self, x):
        if not self.psd:
            self.blocks()
        for mode, G, B in self.psd:
            k = len(G)
            H = (B @ x).reshape(k, k)
            norm = 1 / np.sqrt(np.maximum(1, np.diag(H)))
            vals, V = np.linalg.eigh(norm[:, None] * H * norm)
            for val, u in zip(vals, V.T):
                if val < -1e-8:
                    self.vector(mode, G, B, u * norm)
            if mode == (0, 0, 0):
                self.integer(H, B)

    def integer(self, H, B):
        # Counts in shells are integers at each codeword. Include sums/differences.
        k = len(H)
        h = H[0].copy()
        V = H - np.outer(h, h)
        hits = []
        for i in range(1, k):
            for j in range(i + 1):
                for s in [0] if j == 0 else ([-1, 1] if j < i else []):
                    a = h[i] + s * h[j]
                    r = a - np.floor(a)
                    gap = r * (1 - r) - (V[i, i] + s * s * V[j, j] + 2 * s * V[i, j])
                    if gap > 1.0e-6:
                        hits.append((gap, i, j, s, int(np.floor(a))))
        for gap, i, j, s, r in sorted(hits, reverse=True)[:30]:
            v = np.zeros(k)
            v[i] = 1
            v[j] = s
            v[0] = -r
            coeff = B.T @ np.outer(v, v).ravel()
            coeff[:k] -= v
            self.add(["I", v.astype(int).tolist()], {i: coeff[i] for i in np.flatnonzero(coeff)})

    def solve(self, iterations):
        m = self.m
        K = self.size
        f = np.zeros(K + 1)
        f[-1] = -1.0
        print(m.t, m.M, K, len(self.rows), flush=True)
        for r in range(iterations):
            A = self.matrix()
            e = self.e
            c = A.shape[0] - e
            res = linprog(
                f,
                sp.hstack([-A[e:], np.ones((c, 1))]),
                np.zeros(c),
                sp.hstack([A[:e], np.zeros((e, 1))]),
                np.zeros(e),
                bounds=[(1, 1)] + [(0, None)] * (K - 1) + [(None, None)],
                method="highs",
                options=dict(primal_feasibility_tolerance=1.0e-9, dual_feasibility_tolerance=1.0e-9),
            )
            if not res.success:
                print(res.message, flush=True)
                return
            if r % 4 == 0:
                print(r, len(self.rows), res.fun, flush=True)
            if res.fun > 1.0e-9:
                w = np.r_[res.eqlin.marginals, -res.ineqlin.marginals] / self.weights
                for exp in [46, 65]:
                    terms = [
                        [g, t]
                        for t, a in zip(self.tags, w)
                        if (g := round(float(a) * 10**exp)) and (t[0] == "E" or g > 0)
                    ]
                    gap = m.score(terms)
                    if gap > 0:
                        print("certified", m.t, m.M - 1, len(terms), gap, flush=True)
                        return dict(exclude=m.M, margin=gap, terms=terms)
            if r + 1 == iterations:
                return
            old = len(self.rows)
            self.separate(res.x[:-1] * self.scale)
            if old == len(self.rows):
                return
