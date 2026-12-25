#!/usr/bin/env python3
"""Standalone verifier for partial win p1 of full-flag-codes-binary-a2f-5-2.

usage: python3 verify_p1_py.py SOLUTION_MASKS SOLUTION_BASES

SOLUTION_MASKS: first line = number of flags M; then M lines, each five decimal integers,
  the masks of the subspaces W1..W5 of one full flag of F_2^6.  Vector v of F_2^6 is the
  integer whose bit i (value 2^i) is coordinate i+1; a subspace mask has bit v set iff v
  lies in the subspace.
SOLUTION_BASES: first line = M; then M lines, each five integers b1..b5 (vectors).

Checks, from the definition:
  * both files parse and hold exactly M lines;
  * every W_k is a subspace of dimension k (closed under addition, contains 0);
  * every flag is strictly nested: W1 < W2 < W3 < W4 < W5;
  * the M flags are pairwise distinct;
  * every pair has injection distance sum_{k=1..5} (k - dim(W_k cap W'_k)) >= 6;
  * M >= 225 (strictly above the published lower bound 224);
  * line j of SOLUTION_BASES is an ordered basis with span(b1..bk) = W_k of line j of
    SOLUTION_MASKS, for every k.
Prints one ACCEPT line and exits 0, or REJECT lines and exits 1 (2 = usage/IO error).
Pure Python 3 standard library.
"""
import sys

TARGET = 225
MIND = 6


def popcount(x):
    return bin(x).count("1")


def dim_mask(m):
    return popcount(m).bit_length() - 1


def is_subspace(m):
    if not (m & 1):
        return False
    vs = [v for v in range(64) if (m >> v) & 1]
    for a in vs:
        for b in vs:
            if not ((m >> (a ^ b)) & 1):
                return False
    return True


def span(vs):
    S = {0}
    for v in vs:
        S |= {s ^ v for s in S}
    return S


def mask_of(S):
    m = 0
    for v in S:
        m |= 1 << v
    return m


def read_rows(path, width):
    with open(path) as f:
        lines = [l for l in f.read().split("\n")]
    while lines and lines[-1].strip() == "":
        lines.pop()
    if not lines:
        return None, "empty file"
    try:
        M = int(lines[0].strip())
    except ValueError:
        return None, "first line is not a count"
    rows = []
    for ln in lines[1:]:
        parts = ln.split()
        if len(parts) != width:
            return None, "a line does not hold %d integers" % width
        try:
            rows.append(tuple(int(x) for x in parts))
        except ValueError:
            return None, "non-integer entry"
    if len(rows) != M:
        return None, "count %d but %d data lines" % (M, len(rows))
    return rows, None


def main():
    if len(sys.argv) != 3:
        print("usage: verify_p1_py.py SOLUTION_MASKS SOLUTION_BASES")
        return 2
    try:
        A, errA = read_rows(sys.argv[1], 5)
        B, errB = read_rows(sys.argv[2], 5)
    except OSError as e:
        print("cannot read input: %s" % e)
        return 2
    rejects = []
    if errA:
        rejects.append("REJECT: masks file format: %s" % errA)
    if errB:
        rejects.append("REJECT: bases file format: %s" % errB)
    if rejects:
        print("\n".join(rejects))
        return 1

    M = len(A)
    for i, F in enumerate(A):
        for k in range(5):
            m = F[k]
            if m < 0 or m >= (1 << 64) or not is_subspace(m) or dim_mask(m) != k + 1:
                rejects.append("REJECT: flag %d position %d is not a %d-dimensional subspace" % (i + 1, k + 1, k + 1))
        for k in range(4):
            if (F[k] & F[k + 1]) != F[k] or F[k] == F[k + 1]:
                rejects.append("REJECT: flag %d is not nested: W%d is not contained in W%d" % (i + 1, k + 1, k + 2))
    seen = {}
    for i, F in enumerate(A):
        if F in seen:
            rejects.append("REJECT: duplicate flag: lines %d and %d are identical" % (seen[F] + 1, i + 1))
        else:
            seen[F] = i

    mind = None
    below = 0
    first_bad = None
    for i in range(M):
        Fi = A[i]
        for j in range(i + 1, M):
            Fj = A[j]
            if Fi == Fj:
                continue
            d = 0
            for k in range(5):
                d += (k + 1) - dim_mask(Fi[k] & Fj[k])
            if mind is None or d < mind:
                mind = d
            if d < MIND:
                below += 1
                if first_bad is None:
                    first_bad = (i + 1, j + 1, d)
    if below:
        rejects.append("REJECT: injection distance below 6: lines %d and %d are at distance %d (%d pairs below 6)"
                       % (first_bad[0], first_bad[1], first_bad[2], below))
    if M < TARGET:
        rejects.append("REJECT: only %d flags, fewer than %d" % (M, TARGET))

    if len(B) != M:
        rejects.append("REJECT: bases file lists %d flags but masks file lists %d" % (len(B), M))
    else:
        for i, (F, b) in enumerate(zip(A, B)):
            if any(x < 0 or x >= 64 for x in b):
                rejects.append("REJECT: bases line %d has a vector outside F_2^6" % (i + 1))
                continue
            gen = tuple(mask_of(span(b[:k])) for k in range(1, 6))
            if gen != tuple(F):
                rejects.append("REJECT: bases line %d does not generate the subspaces of masks line %d" % (i + 1, i + 1))

    if rejects:
        for r in rejects[:20]:
            print(r)
        if len(rejects) > 20:
            print("(%d rejection messages in total)" % len(rejects))
        return 1
    print("ACCEPT: %d distinct full flags of F_2^6, minimum injection distance %d >= 6, %d >= %d, bases reproduce all flags"
          % (M, mind, M, TARGET))
    return 0


if __name__ == "__main__":
    sys.exit(main())
