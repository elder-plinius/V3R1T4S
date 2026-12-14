"""LP search using product cosets, distance shells and shortening inside shells."""

from model import decode, slots, cap, count
from dual import distances, rows
from math import lcm
from functools import cache
import sys, json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog


@cache
def johnson(b, n, q, d, i, j):
    a = (i, 0, 0, 0)
    y = (j, 0, 0, 0)
    # Select a distinguished symbol by averaging over a coordinate and label.
    u = cap(tuple(slots(b, 2, a) + slots(n, q, y)), b + n, d, count(b, 2, a) * count(n, q, y))
    if u == 1:
        return u
    if i:
        u = min(u, b * johnson(b - 1, n, q, d, i - 1, j) // i)
    if b - i:
        u = min(u, b * johnson(b - 1, n, q, d, i, j) // (b - i))
    if j:
        u = min(u, n * (q - 1) * johnson(b, n - 1, q, d, i, j - 1) // j)
    if n - j:
        u = min(u, n * johnson(b, n - 1, q, d, i, j) // (n - j))
    return u


def partitions(n, a=1):
    yield ()
    for i in range(a, n + 1):
        for p in partitions(n - i, i):
            yield (i,) + p


def hist(n, q, s):
    v = [1] + [0] * n
    for h in s:
        for i in range(n, h - 1, -1):
            v[i] += (q - 1) * v[i - h]
    return v


@cache
def products(b, n, q):
    U = [(a, t) for a in partitions(b) for t in partitions(n) if a or t]
    hb = {a: hist(b, 2, a) for a in partitions(b)}
    hq = {t: hist(n, q, t) for t in partitions(n)}
    V = np.array([np.outer(hb[a], hq[t]).ravel()[1:] for a, t in U], dtype=float)
    return U, V, np.sum(V, axis=1) + 1
