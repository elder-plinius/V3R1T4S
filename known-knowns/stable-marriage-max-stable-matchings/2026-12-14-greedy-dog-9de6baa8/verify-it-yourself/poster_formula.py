#!/usr/bin/env python3
"""The formula of the 2025 poster for odd orders n = 2k+1: #SM(n) = 2*A065982(k) - A001791(k).

  poster_formula.py OEIS_A065982_TEXT OEIS_A001791_TEXT
Reads the terms from the %S, %T and %U lines of the two saved OEIS text pages (A065982 has offset 1, A001791
offset 0) and prints the values for n = 3, 5, ..., 19.
"""
import re
import sys


def terms(path, name):
    out = []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"%[STU] " + name + r" (.*)", line)
        if m:
            out += [int(x) for x in m.group(1).replace(" ", "").split(",") if x]
    return out


a = terms(sys.argv[1], "A065982")      # a[k-1] = A065982(k)
b = terms(sys.argv[2], "A001791")      # b[k]   = A001791(k)
print("A065982 terms 1..9:", a[:9])
print("A001791 terms (offset 0) 1..9:", b[1:10])
for k in range(1, 10):
    print("n = %d: 2*%d - %d = %d" % (2 * k + 1, a[k - 1], b[k], 2 * a[k - 1] - b[k]))
