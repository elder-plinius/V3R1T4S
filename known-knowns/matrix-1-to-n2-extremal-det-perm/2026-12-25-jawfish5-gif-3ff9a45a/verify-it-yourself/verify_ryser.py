#!/usr/bin/env python3
"""Independent verifier (pure Python standard library) for the V3R1T4S partial win p1, cell A350858(7).

Cell A350858(7): minimum permanent of a 7 x 7 matrix whose entries are the first 49 primes,
each used once. No bound for A350858(7) is published in the OEIS; partial win p1 asks for an explicit
matrix whose exact permanent is strictly smaller than the p1 reference value, obtained by putting
the first 49 primes into the rank pattern of the A350565 record matrix (the k-th smallest entry
is replaced by the k-th prime).

Usage:  python3 verify_ryser.py <matrix file>
Input:  7 lines of 7 non-negative decimal integers (an optional leading line holding one integer,
        as in some search outputs, is ignored).
Checks: 7 x 7 shape; the 49 entries are exactly the first 49 primes (generated here by trial
        division); the reference matrix is rebuilt here from the embedded A350565 rank pattern;
        the permanent of the input and of the reference are both computed by Ryser's formula
        (Gray-code order) on Python integers; the input permanent must be strictly smaller.
Exit:   0 = accepted, 1 = mathematical rejection (a line starting with "REJECT:"), 2 = usage error.
"""
import sys

N = 7
CELL = "A350858(7)"
DIRECTION = "min"          # "min" or "max"
RANK_SEQ = "A350565"
FORMULA = "Ryser"

# A350565 record matrix (7 x 7, entries 1..49), embedded from the OEIS entry.
RANK_PATTERN = [
    [1, 2, 3, 4, 5, 6, 7],
    [8, 14, 19, 23, 29, 33, 36],
    [9, 15, 21, 26, 32, 37, 41],
    [10, 16, 22, 28, 35, 40, 44],
    [11, 17, 24, 30, 38, 43, 46],
    [12, 18, 25, 31, 39, 45, 48],
    [13, 20, 27, 34, 42, 47, 49],
]


def first_primes(count):
    primes = []
    c = 2
    while len(primes) < count:
        is_p = True
        d = 2
        while d * d <= c:
            if c % d == 0:
                is_p = False
                break
            d += 1
        if is_p:
            primes.append(c)
        c += 1
    return primes


def reject(msg):
    print("REJECT: " + msg)
    sys.exit(1)


def read_matrix(path):
    try:
        with open(path, "r") as f:
            text = f.read()
    except OSError as e:
        print("ERROR: cannot read input file: %s" % e)
        sys.exit(2)
    lines = [ln for ln in text.split("\n") if ln.strip() != ""]
    if len(lines) == N + 1 and len(lines[0].split()) == 1 and lines[0].strip().isdigit():
        lines = lines[1:]
    if len(lines) != N:
        reject("wrong dimensions: expected 7 rows of 7 entries, found %d rows" % len(lines))
    M = []
    for i, ln in enumerate(lines):
        toks = ln.split()
        if len(toks) != N:
            reject("wrong dimensions: row %d has %d entries, expected 7" % (i + 1, len(toks)))
        row = []
        for t in toks:
            if not (t.isascii() and t.isdigit()):
                reject("malformed entry in row %d: '%s' is not a non-negative decimal integer" % (i + 1, t))
            row.append(int(t))
        M.append(row)
    return M


def ryser_permanent(M):
    n = len(M)
    total = 0
    rowsum = [0] * n
    prev = 0
    for k in range(1, 1 << n):
        g = k ^ (k >> 1)
        diff = g ^ prev
        b = diff.bit_length() - 1
        if g & diff:
            for i in range(n):
                rowsum[i] += M[i][b]
        else:
            for i in range(n):
                rowsum[i] -= M[i][b]
        prev = g
        prod = 1
        for x in rowsum:
            prod *= x
        if bin(g).count("1") & 1:
            total -= prod
        else:
            total += prod
    return -total if n & 1 else total


def main():
    if len(sys.argv) != 2:
        print("usage: python3 verify_ryser.py <matrix file>")
        sys.exit(2)
    primes = first_primes(N * N)
    M = read_matrix(sys.argv[1])

    flat = sorted(v for row in M for v in row)
    if flat != primes:
        pset = set(primes)
        for i in range(N):
            for j in range(N):
                if M[i][j] not in pset:
                    reject("entry %d at row %d, column %d is not one of the first 49 primes"
                           % (M[i][j], i + 1, j + 1))
        for p in primes:
            c = flat.count(p)
            if c != 1:
                reject("entries are not exactly the first 49 primes: prime %d occurs %d times" % (p, c))
        reject("entries are not exactly the first 49 primes")

    ref = [[primes[v - 1] for v in row] for row in RANK_PATTERN]
    if sorted(v for row in ref for v in row) != primes or sorted(v for row in RANK_PATTERN for v in row) != list(range(1, 50)):
        reject("internal error: embedded rank pattern is not a permutation of 1..49")

    pw = ryser_permanent(M)
    pr = ryser_permanent(ref)
    if DIRECTION == "min":
        if not pw < pr:
            reject("witness permanent %d is not strictly smaller than the p1 reference permanent %d "
                   "(reference: primes in the rank pattern of the %s(7) record matrix)" % (pw, pr, RANK_SEQ))
        rel = "strictly smaller by %d" % (pr - pw)
    else:
        if not pw > pr:
            reject("witness permanent %d is not strictly larger than the p1 reference permanent %d "
                   "(reference: primes in the rank pattern of the %s(7) record matrix)" % (pw, pr, RANK_SEQ))
        rel = "strictly larger by %d" % (pw - pr)
    print("ACCEPT: p1 %s: 7x7 matrix whose 49 entries are exactly the first 49 primes; %s permanent %d "
          "vs p1 reference permanent %d (%s; reference = primes in the rank pattern of the %s(7) record matrix)"
          % (CELL, FORMULA, pw, pr, rel, RANK_SEQ))
    sys.exit(0)


if __name__ == "__main__":
    main()
