"""Exact diagonalisation of H = sum_<ij> sigma_i . sigma_j (Pauli, VarBench convention) in the Sz = 0 sector."""
import sys, itertools
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from lattice import tri_edges, sq_edges


def ed(L, edges, k=4):
    states = [sum(1 << p for p in c) for c in itertools.combinations(range(L), L // 2)]
    idx = {s: a for a, s in enumerate(states)}
    r, c, v = [], [], []
    for a, s in enumerate(states):
        diag = 0.0
        for i, j in edges:
            bi, bj = (s >> i) & 1, (s >> j) & 1
            if bi == bj:
                diag += 1.0
            else:
                diag -= 1.0
                t = s ^ (1 << i) ^ (1 << j)
                r.append(idx[t]); c.append(a); v.append(2.0)  # sx sx + sy sy = 2 (s+s- + s-s+)
        r.append(a); c.append(a); v.append(diag)
    n = len(states)
    H = coo_matrix((v, (r, c)), shape=(n, n)).tocsr()
    return sorted(eigsh(H, k=k, which="SA", return_eigenvectors=False))


if __name__ == "__main__":
    kind, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    e = tri_edges(a, b) if kind == "tri" else sq_edges(a, b)
    print(kind, a, b, "bonds", len(e), "ED lowest (Pauli):", [repr(x) for x in ed(a * b, e)])
