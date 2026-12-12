"""VarBench Heisenberg lattices, rebuilt from the published reference codes.

tri_edges(Nx, Ny): ITensor C++ triangularLattice(Nx, Ny, YPeriodic=false), the generator used by the
  VarBench DMRG row of Heisenberg/triangular_144_O (dmrg_triangular_heisenberg_12x12.cc). Sites n = 1..N,
  x = (n-1)//Ny + 1, y = (n-1)%Ny + 1; bonds (n, n+Ny) if x < Nx; (n, n+1) if y < Ny; (n, n+Ny+1) if x < Nx and y < Ny.
  This is the same graph as varbench/methods heisenberg_2d.jl with --J2 1 (diagonal (i,j)-(i+1,j+1)), up to site labels.
sq_edges(Lx, Ly): open square lattice (square_36_O calibration).
Returned 0-based, in MPS order n-1 (column-major, columns of length Ny).
"""

def tri_edges(Nx, Ny):
    N = Nx * Ny
    e = []
    for n in range(1, N + 1):
        x = (n - 1) // Ny + 1
        y = (n - 1) % Ny + 1
        if x < Nx:
            e.append((n - 1, n + Ny - 1))
        if Ny > 1:
            if n + 1 <= N and y < Ny:
                e.append((n - 1, n))
            if x < Nx and y < Ny:
                e.append((n - 1, n + Ny))
    return e


def sq_edges(Lx, Ly):
    e = []
    for x in range(Lx):
        for y in range(Ly):
            n = x * Ly + y
            if x < Lx - 1:
                e.append((n, n + Ly))
            if y < Ly - 1:
                e.append((n, n + 1))
    return e


if __name__ == "__main__":
    e = tri_edges(12, 12)
    print("tri 12x12 bonds", len(e), "expected", 11 * 12 + 12 * 11 + 11 * 11)
    assert len(e) == 385 and len(set(map(tuple, map(sorted, e)))) == 385
    print("sq 6x6 bonds", len(sq_edges(6, 6)))
