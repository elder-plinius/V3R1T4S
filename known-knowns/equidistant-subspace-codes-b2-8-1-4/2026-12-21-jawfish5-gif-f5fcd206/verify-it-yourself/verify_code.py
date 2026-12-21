#!/usr/bin/env python3
"""
Exact independent verifier for t-intersecting equidistant k-subspace codes in F_2^n.
Checks:
  1. Every codeword is a k x n binary matrix of exact rank k over GF(2).
  2. All codewords are distinct subspaces (unique RREF).
  3. Every unordered pair (U, V) has dim(U ∩ V) == t, checked BOTH via:
     (a) rank([U; V]) == 2*k - t (Gaussian elimination over GF(2)), AND
     (b) explicit bitmask vector-space intersection size == 2^t (for n <= 16).
"""
import sys, json

def rref_gf2(rows, n):
    """Return (rank, rref_rows) where rows are ints of n bits (MSB = col 0)."""
    basis = list(rows)
    r = 0
    for col in range(n - 1, -1, -1):
        mask = 1 << col
        pivot = -1
        for i in range(r, len(basis)):
            if basis[i] & mask:
                pivot = i
                break
        if pivot == -1:
            continue
        basis[r], basis[pivot] = basis[pivot], basis[r]
        for i in range(len(basis)):
            if i != r and (basis[i] & mask):
                basis[i] ^= basis[r]
        r += 1
    return r, tuple(basis[:r])

def rank_gf2(rows):
    """Fast Gaussian elimination rank over GF(2) on list of ints."""
    pivots = {}
    for x in rows:
        while x:
            msb = x.bit_length() - 1
            p = pivots.get(msb)
            if p is None:
                pivots[msb] = x
                break
            x ^= p
    return len(pivots)

def span_set(rows):
    """Return set of all 2^k vectors in the span of rows."""
    s = [0]
    for r in rows:
        s += [v ^ r for v in s]
    return set(s)

def verify_code(codewords, n=8, k=4, t=1, check_span=True):
    """
    codewords: list of k x n binary matrices (list of lists of 0/1, or list of k ints).
    Returns (ok, msg, details).
    """
    m = len(codewords)
    int_words = []
    rrefs = set()
    for idx, cw in enumerate(codewords):
        if len(cw) != k:
            return False, f"Codeword {idx} has {len(cw)} rows, expected {k}", {}
        rows = []
        for row in cw:
            if isinstance(row, int):
                val = row
            else:
                if len(row) != n:
                    return False, f"Codeword {idx} row has length {len(row)}, expected {n}", {}
                val = 0
                for b in row:
                    if b not in (0, 1):
                        return False, f"Codeword {idx} has non-binary entry {b}", {}
                    val = (val << 1) | b
            rows.append(val)
        rk, rr = rref_gf2(rows, n)
        if rk != k:
            return False, f"Codeword {idx} has rank {rk}, expected {k}", {}
        if rr in rrefs:
            return False, f"Codeword {idx} is a duplicate subspace", {}
        rrefs.add(rr)
        int_words.append(rr)

    expected_union_rank = 2 * k - t
    pairs_checked = 0
    for i in range(m):
        ui = int_words[i]
        for j in range(i + 1, m):
            rk = rank_gf2(list(ui) + list(int_words[j]))
            if rk != expected_union_rank:
                inter_dim = 2 * k - rk
                return False, f"Pair ({i}, {j}) has dim(U∩V) = {inter_dim}, expected {t}", {}
            pairs_checked += 1

    if check_span and n <= 16:
        spans = [span_set(w) for w in int_words]
        expected_inter_size = 1 << t
        for i in range(m):
            si = spans[i]
            for j in range(i + 1, m):
                if len(si & spans[j]) != expected_inter_size:
                    return False, f"Span check failed on pair ({i}, {j})", {}

    return True, f"PASS: {m} distinct {k}-subspaces in F_2^{n}, all {pairs_checked} pairs have dim(U∩V)={t}", {
        "n": n, "k": k, "t": t, "size": m, "pairs": pairs_checked
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: verify_code.py <code.json> [n k t]")
        sys.exit(2)
    with open(sys.argv[1]) as f:
        data = json.load(f)
    if isinstance(data, dict):
        n = data.get("n", 8)
        k = data.get("k", 4)
        t = data.get("t", 1)
        codewords = data["codewords"]
    else:
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
        k = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        t = int(sys.argv[4]) if len(sys.argv) > 4 else 1
        codewords = data
    ok, msg, details = verify_code(codewords, n=n, k=k, t=t)
    print(msg)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
