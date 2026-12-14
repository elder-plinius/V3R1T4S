"""Johnson recursion for products of constant-composition spaces."""

from functools import cache
from math import factorial, prod
from model import cap


def blocks(b, n, q, x, y):
    parts = []
    for L, Q, (p, u, v, f) in ((b, 2, x), (n, q, y)):
        parts.append(((L - p - u - v - f, 1), (p, Q - 1)))
        parts.append(((u, 1), (v, 1), (f, Q - 2)))
    return canon(parts)


def canon(parts):
    return tuple(
        sorted(tuple(sorted((i, r) for i, r in p if i)) for p in parts if any(i for i, r in p))
    )


@cache
def rec(parts, d):
    L = 0
    W = []
    h = 1
    for p in parts:
        m = sum(i for i, r in p)
        L += m
        h *= factorial(m) * prod(r**i for i, r in p) // prod(factorial(i) for i, r in p)
        W.extend((m * r, i) for i, r in p)
    u = cap(tuple(W), L, d, h)
    if u <= 1 or L < d:
        return 1
    for a, p in enumerate(parts):
        m = sum(i for i, r in p)
        for j, (i, r) in enumerate(p):
            if i == m and r == 1:
                continue
            child = parts[:a] + (p[:j] + ((i - 1, r),) + p[j + 1 :],) + parts[a + 1 :]
            u = min(u, m * r * rec(canon(child), d) // i)
            if u == 1:
                return 1
    return u
