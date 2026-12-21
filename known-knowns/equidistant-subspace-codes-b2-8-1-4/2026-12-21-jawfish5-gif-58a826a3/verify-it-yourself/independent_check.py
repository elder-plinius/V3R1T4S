#!/usr/bin/env python3
"""
Second completely independent verifier for equidistant subspace codes over GF(2).
Uses explicit 2D 0/1 matrix Gaussian elimination (no bit-packing) AND explicit vector-set intersection.
"""
import hashlib, json, sys

def mat_rank_gf2(mat):
    """Gaussian elimination on list of lists of 0/1."""
    A = [row[:] for row in mat]
    nrows = len(A)
    ncols = len(A[0])
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if A[i][c] == 1:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(nrows):
            if i != r and A[i][c] == 1:
                row_i = A[i]
                row_r = A[r]
                for j in range(c, ncols):
                    row_i[j] ^= row_r[j]
        r += 1
        if r == nrows:
            break
    return r, [tuple(row) for row in A[:r]]

def vec_span(mat):
    ncols = len(mat[0])
    vecs = [tuple([0] * ncols)]
    for row in mat:
        r = tuple(row)
        vecs += [tuple(a ^ b for a, b in zip(v, r)) for v in vecs]
    return frozenset(vecs)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def check_file(path, expected_n, expected_k, expected_t, expected_size):
    with open(path) as f:
        data = json.load(f)
    cws = data["codewords"]
    assert len(cws) == expected_size, f"Expected {expected_size}, got {len(cws)}"
    rrefs = set()
    spans = []
    for idx, cw in enumerate(cws):
        assert len(cw) == expected_k, f"cw {idx} rows != {expected_k}"
        for row in cw:
            assert len(row) == expected_n, f"cw {idx} cols != {expected_n}"
            assert all(x in (0, 1) for x in row), f"cw {idx} non-binary"
        rk, rr = mat_rank_gf2(cw)
        assert rk == expected_k, f"cw {idx} rank {rk} != {expected_k}"
        rr_t = tuple(rr)
        assert rr_t not in rrefs, f"duplicate RREF at {idx}"
        rrefs.add(rr_t)
        sp = vec_span(cw)
        assert len(sp) == (1 << expected_k), f"span size mismatch at {idx}"
        spans.append(sp)
    assert len(set(spans)) == expected_size, "duplicate spans"

    expected_union_rk = 2 * expected_k - expected_t
    expected_inter_sz = 1 << expected_t
    pairs = 0
    for i in range(expected_size):
        for j in range(i + 1, expected_size):
            rk, _ = mat_rank_gf2(cws[i] + cws[j])
            assert rk == expected_union_rk, f"pair ({i},{j}) union rank {rk} != {expected_union_rk}"
            inter_sz = len(spans[i] & spans[j])
            assert inter_sz == expected_inter_sz, f"pair ({i},{j}) inter size {inter_sz} != {expected_inter_sz}"
            pairs += 1

    # Non-sunflower check
    common = set.intersection(*[set(sp) for sp in spans])
    assert len(common) == 1, f"Sunflower! Common vectors: {len(common)}"
    digest = sha256_file(path)
    print(f"INDEPENDENT PASS [{path}]: n={expected_n}, k={expected_k}, t={expected_t}, M={expected_size}, pairs={pairs}, non-sunflower=True, sha256={digest}")

EXPECTED_SHA256 = {
    "object/best_record_57.json": "58a826a34d5232ecd154fecc41afc519c755fd69751a09474e4395b1281f9332",
}

if __name__ == "__main__":
    # Run from the package folder. Paths are relative to the current directory.
    for path, n, k, t, m in (("object/best_record_57.json", 8, 4, 1, 57),
                            ("how-we-built-it/controls/best_code_40.json", 8, 4, 1, 40),
                            ("how-we-built-it/controls/kurz_lifted_32.json", 8, 4, 1, 32)):
        check_file(path, n, k, t, m)
        if path in EXPECTED_SHA256:
            assert sha256_file(path) == EXPECTED_SHA256[path], f"sha256 mismatch for {path}"
    print("INDEPENDENT CHECK PASS")
