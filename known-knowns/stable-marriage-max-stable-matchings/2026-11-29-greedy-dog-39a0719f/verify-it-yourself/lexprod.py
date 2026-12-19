#!/usr/bin/env python3
"""Lexicographic product H1[H2] of two stable marriage instances, written from the definition.

  lexprod.py H1.prefs H2.prefs > PRODUCT.prefs

Person x of H1 (order a) and person i of H2 (order b) give person (x, i), numbered (x-1)*b + i. Man (m, i)
ranks woman (w, j) before (w2, j2) if m prefers w to w2 in H1, or w = w2 and i prefers j to j2 in H2. The
women's lists are built the same way. With H2 the order-2 instance (man 1: 1 2; man 2: 2 1; woman 1: 2 1;
woman 2: 1 2) this is the doubling of H1 (Irving and Leather 1986; Thurber 2002).

Also: lexprod.py --sum H1.prefs H2.prefs  writes the direct sum (the people of H2 are appended after those of
H1; everybody ranks the own part first, in its own order, then the other part in ascending order).
"""
import sys


def read(path):
    rows = [[int(x) for x in ln.split()] for ln in open(path, encoding="utf-8")
            if ln.strip() and not ln.lstrip().startswith("#")]
    if len(rows[0]) == 1 and len(rows) % 2 == 1:
        rows = rows[1:]
    n = len(rows) // 2
    assert all(sorted(r) == list(range(1, n + 1)) for r in rows), "not an instance: " + path
    return n, rows[:n], rows[n:]


def product(h1, h2):
    a, m1, w1 = h1
    b, m2, w2 = h2
    out = []
    for outer, inner in ((m1, m2), (w1, w2)):
        for x in range(a):
            for i in range(b):
                out.append([(y - 1) * b + j for y in outer[x] for j in inner[i]])
    return out


def direct_sum(h1, h2):
    a, m1, w1 = h1
    b, m2, w2 = h2
    out = []
    for first, second in ((m1, m2), (w1, w2)):
        for row in first:
            out.append(list(row) + list(range(a + 1, a + b + 1)))
        for row in second:
            out.append([a + y for y in row] + list(range(1, a + 1)))
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    make = product
    if args[0] == "--sum":
        make = direct_sum
        args = args[1:]
    rows = make(read(args[0]), read(args[1]))
    for r in rows:
        print(" ".join(str(v) for v in r))
