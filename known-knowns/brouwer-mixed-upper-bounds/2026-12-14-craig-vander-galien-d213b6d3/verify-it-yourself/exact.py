"""Exact row reconstruction, including a Gram sum for each tensor block. No optimizer."""



from model import Model, decode, rows, distances
from fiber import rec, blocks
from math import lcm
from collections import defaultdict


def ints(v):
    if type(v) == list:
        for z in v:
            ints(z)
    else:
        assert type(v) == int


def hist(parts, q):
    out = {0: 1}
    for width in parts:
        assert width > 0
        v = out.copy()
        for i, f in out.items():
            v[i + width] = v.get(i + width, 0) + (q - 1) * f
        out = v
    return out


def subspace(spec, M, a, t):
    b, n, q, d = spec
    assert sum(a) <= b and sum(t) <= n and (a or t)
    h = {(i, j): x * y for i, x in hist(a, 2).items() for j, y in hist(t, q).items() if i + j}
    D = distances(*spec)
    pol = {(i, j): v for (k, i, j), v, _ in rows(*spec, M) if k == "K" and (i, j) in h}
    den = lcm(*(c[0] for c in pol.values()))
    out = [sum(M * h[k] * (den // c[0]) * c[j] for k, c in pol.items()) for j in range(len(D))]
    T = 2 ** len(a) * q ** len(t)
    out[0] -= den * (M % T) * (T - M % T)
    return out


def check(t, c):
    M = c["exclude"]
    b, n, q, d = spec = decode(t)
    ints([M, c["margin"]])
    assert b >= 0 and n > 0 and 2 <= d <= n + b and M >= 2
    D = distances(*spec)
    triple = any(z[0] in ("S", "I", "F", "R", "B") for _, z in c["terms"])
    if triple:
        m = Model(t, M)
        linear = {str(r): a for r, a in m.linear()}
        oriented = {(r, k): (x, y) for r, x, y, i, j, k in m.items}
        total = [0] * len(m.T)
    else:
        total = [0] * len(D)
        linear = {str(["E", 0, 0]): {i: (1 - M if i == 0 else 1) for i in range(len(D))}}
        for tag, v, h in rows(*spec, M):
            linear[str(list(tag))] = {i: (M * f if i else M * f - h) for i, f in enumerate(v)}
    gram = {}

    def shell(i, j):
        assert (i, j) in D[1:]
        return rec(blocks(b, n, q, (i, 0, 0, 0), (j, 0, 0, 0)), d)

    for w, key in c["terms"]:
        op, *args = key
        ints([w, *args])
        assert w > 0 or op == "E"
        if op == "S":
            l, s, h, V = args
            assert min(l, s, h) >= 0 and 2 * l <= b and s + 2 * h <= n and len(V) == len(D)
            A = gram.setdefault((l, s, h), defaultdict(int))
            for i, x in enumerate(V):
                if x:
                    for j, y in enumerate(V):
                        if y:
                            A[i, j] += w * x * y
        elif op == "I":
            (V,) = args
            assert len(V) == len(D)
            for i, x in enumerate(V):
                total[i] -= w * x
            for r, x, y, i, j, k in m.items:
                total[r] += w * V[i] * V[j]
        elif op == "R":
            i, j, u, v, z, f, U = args
            k = m.ids[i, j]
            r = m.T[tuple(map(tuple, (u, v, z))) + (f,)]
            x, y = oriented[r, k]
            assert rec(blocks(b, n, q, x, y), d) == U
            total[k] += w * U
            total[r] -= w
        elif op == "C":
            for i, x in enumerate(subspace(spec, M, *args)):
                total[i] += w * x
        elif op == "J":
            i, j, U = args
            assert shell(i, j) <= U
            total[0] += w * U
            total[D.index((i, j))] -= w
        elif op == "X":
            i, j, a, h, U = args
            assert (i, j) != (a, h) and shell(i, j) == 1 and shell(a, h) <= U
            assert min(i + a, 2 * b - i - a) + min(j + h, n) < d
            total[0] += w * U
            total[D.index((i, j))] -= w * U
            total[D.index((a, h))] -= w
        else:
            for r, v in linear[str(key)].items():
                total[r] += w * v
    for mode, A in gram.items():
        for r, i, j, f in m.block(*mode):
            total[r] += A.get((i, j), 0) * f
    gap = -total[0] - (M * M - 1) * max(0, *total[1:])
    assert gap == c["margin"] > 0, (t, gap, c["margin"])
    return M - 1
