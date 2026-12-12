"""MPS orderings of the 12 x 12 triangular lattice. Lattice site index n0 = (x-1)*Ny + (y-1) (ITensor, 0-based).
perm[p] = lattice site at MPS position p. mps_edges maps the 385 lattice bonds to MPS positions (i < j)."""
from lattice import tri_edges


def perm(kind, Nx=12, Ny=12):
    site = lambda x, y: (x - 1) * Ny + (y - 1)
    if kind == "col":
        return list(range(Nx * Ny))
    if kind == "snake":
        return [site(x, y) for x in range(1, Nx + 1) for y in (range(1, Ny + 1) if x % 2 else range(Ny, 0, -1))]
    if kind == "diag":  # lines x - y = c (along the (1,1) bond direction), c ascending, x ascending inside a line
        out = []
        for c in range(-(Ny - 1), Nx):
            out += [site(x, x - c) for x in range(1, Nx + 1) if 1 <= x - c <= Ny]
        return out
    raise ValueError(kind)


def mps_edges(kind, Nx=12, Ny=12):
    p = perm(kind, Nx, Ny)
    pos = {s: k for k, s in enumerate(p)}
    assert sorted(p) == list(range(Nx * Ny))
    return sorted(tuple(sorted((pos[i], pos[j]))) for i, j in tri_edges(Nx, Ny))


if __name__ == "__main__":
    for k in ("col", "snake", "diag"):
        e = mps_edges(k)
        cut = max(sum(1 for i, j in e if i < c <= j) for c in range(1, 144))
        rng = max(j - i for i, j in e)
        print(k, "bonds", len(e), "max bonds across a cut", cut, "max range", rng)
