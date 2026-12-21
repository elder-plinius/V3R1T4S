#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Standalone verifier for binary constant-dimension subspace code A_2(8,4;3).

Python 3.8+, standard library only.
Checks every line of the input file against the mathematical definition:
  - exact format: three 8-bit binary generator rows per line (MSB first)
  - every 3x8 generator matrix has rank 3 over GF(2) (computed via RREF)
  - all subspaces are pairwise distinct
  - all 7*M two-dimensional subspaces (lines) are distinct
  - every unordered pair (U, W) satisfies dim(U cap W) <= 1, i.e. d_S(U, W) >= 4
    (checked exhaustively over all M*(M-1)/2 pairs, no sampling)
  - optionally checks exact expected size M (default 1353)
"""
import re
import sys

LINE_RE = re.compile(r"^[01]{8} [01]{8} [01]{8}$")


def rref_gf2(rows):
    """Reduce a list of 8-bit integer rows to reduced row echelon form over GF(2)."""
    mat = list(rows)
    r = 0
    for bit in range(7, -1, -1):
        mask = 1 << bit
        piv = None
        for i in range(r, len(mat)):
            if mat[i] & mask:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        for i in range(len(mat)):
            if i != r and (mat[i] & mask):
                mat[i] ^= mat[r]
        r += 1
        if r == len(mat):
            break
    return tuple(row for row in mat if row)


def gf2_rank(rows):
    """Compute rank of a list of 8-bit integer rows over GF(2)."""
    basis = []
    for v in rows:
        for b in basis:
            if (v ^ b) < v:
                v ^= b
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def verify(path, expected=1353):
    with open(path, "r", encoding="ascii") as f:
        raw_lines = f.read().splitlines()

    if not raw_lines:
        raise ValueError("empty input file")

    rrefs = []
    seen_planes = set()
    seen_lines = set()
    point_masks = []

    for idx, line in enumerate(raw_lines, 1):
        if not LINE_RE.match(line):
            raise ValueError(f"line {idx}: invalid format")
        a, b, c = (int(tok, 2) for tok in line.split(" "))
        echelon = rref_gf2((a, b, c))
        if len(echelon) != 3:
            raise ValueError(f"line {idx}: rank {len(echelon)} != 3")
        if echelon in seen_planes:
            raise ValueError(f"line {idx}: duplicate plane")
        seen_planes.add(echelon)
        rrefs.append(echelon)

        # Enumerate the 7 nonzero vectors of the 3-space
        r0, r1, r2 = echelon
        pts = (r0, r1, r2, r0 ^ r1, r0 ^ r2, r1 ^ r2, r0 ^ r1 ^ r2)
        if len(set(pts)) != 7 or 0 in pts:
            raise ValueError(f"line {idx}: invalid span")

        # Every 3-space over GF(2) contains 7 two-spaces (lines), each a sorted triple {u, v, u^v}
        plane_lines = set()
        for i in range(7):
            u = pts[i]
            for j in range(i + 1, 7):
                v = pts[j]
                w = u ^ v
                triple = tuple(sorted((u, v, w)))
                plane_lines.add(triple)
        if len(plane_lines) != 7:
            raise ValueError(f"line {idx}: expected 7 lines, got {len(plane_lines)}")
        for ln in plane_lines:
            if ln in seen_lines:
                raise ValueError(f"line {idx}: shared 2-dimensional subspace {ln}")
            seen_lines.add(ln)

        mask = 0
        for p in pts:
            mask |= 1 << p
        point_masks.append(mask)

    m = len(rrefs)
    if expected is not None and m != expected:
        raise ValueError(f"expected {expected} planes, got {m}")

    # Exhaustive all-pairs check over all M*(M-1)/2 unordered pairs
    d0 = 0
    d1 = 0
    for i in range(m):
        mi = point_masks[i]
        for j in range(i + 1, m):
            inter = mi & point_masks[j]
            if inter == 0:
                d0 += 1
            elif (inter & (inter - 1)) == 0:
                d1 += 1
            else:
                rk = gf2_rank(rrefs[i] + rrefs[j])
                dim_cap = 6 - rk
                raise ValueError(f"pair ({i + 1}, {j + 1}): dim(U cap W) = {dim_cap} > 1")

    pairs = m * (m - 1) // 2
    if d0 + d1 != pairs:
        raise ValueError("pair count mismatch")

    print(f"planes {m} rank 3 distinct_lines {len(seen_lines)}")
    print(f"pairs {pairs} dim_cap_0 {d0} dim_cap_1 {d1} min_distance 4")


def main():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("usage: verify_a2_843.py <codewords.txt> [expected_count]", file=sys.stderr)
        sys.exit(2)
    path = sys.argv[1]
    expected = int(sys.argv[2]) if len(sys.argv) == 3 else 1353
    verify(path, expected)


if __name__ == "__main__":
    main()
