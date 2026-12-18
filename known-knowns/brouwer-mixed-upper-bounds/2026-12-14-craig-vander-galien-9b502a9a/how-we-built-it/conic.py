"""Optional interior-point direction finder. Final separation uses solve.py."""

from solve import Search, np, sp, json, sys, Path
import clarabel as cl


def conic(s, rounds):
    m = s.m
    print(m.t, m.M, len(m.T), len(s.rows), flush=True)
    if s.size > 2600 and not hasattr(s, "emit"):
        print("large")
        return
    s.blocks()
    k = s.size
    blocks = []
    cones = []
    slices = []
    for mode, G, B in s.psd:
        r = len(G)
        jj, ii = np.tril_indices(r)
        diag = abs(B[np.arange(r) * (r + 1)]) @ s.scale
        t = 1.0 / np.sqrt(np.maximum(1.0, diag))
        val = np.where(ii == jj, 1.0, np.sqrt(2)) * t[ii] * t[jj]
        T = B[ii * r + jj].multiply(val[:, None]).multiply(s.scale).tocsc()
        blocks.append(-T)
        cones.append(cl.PSDTriangleConeT(r))
        slices.append((t, ii, jj, mode, G, B))
    opt = cl.DefaultSettings()
    opt.verbose = False
    opt.max_threads = 1
    opt.max_iter = 60
    for itr in range(rounds):
        R = s.matrix()
        cons = [cl.ZeroConeT(1 + s.e), cl.NonnegativeConeT(k + R.shape[0] - s.e)] + cones
        matrix = sp.vstack([sp.eye(1, k), -R, -sp.eye(k)] + blocks, format="csc")
        rhs = np.zeros(matrix.shape[0])
        rhs[0] = 1
        solver = cl.DefaultSolver(sp.csc_matrix((k, k)), np.zeros(k), matrix, rhs, cons, opt)
        res = solver.solve()
        status = str(res.status)
        print(status, res.iterations, res.solve_time, res.r_prim, res.r_dual, flush=True)
        if "Infeasible" not in status:
            if itr + 1 == rounds and status in ("Solved", "AlmostSolved"):
                return
            x = np.array(res.x) * s.scale
            if status in ("Solved", "AlmostSolved"):
                start = len(s.rows)
                B = s.psd[0][2]
                s.integer((B @ x).reshape(len(m.D), -1), B)
                if start == len(s.rows):
                    return
                continue
        z = np.asarray(res.z)
        if hasattr(s, "emit"):
            return s.emit(z, slices)
        start = 1 + k + R.shape[0]
        for t, ii, jj, mode, G, B in slices:
            Z = np.zeros((len(G), len(G)))
            Z[ii, jj] = z[start : start + len(ii)] * np.where(ii == jj, 1.0, 1 / np.sqrt(2))
            start += len(ii)
            vals, V = np.linalg.eigh(Z, UPLO="U")
            for val, u in zip(vals, V.T):
                if val > max(1.0e-14, vals[-1] * 1.0e-8):
                    s.vector(mode, G, B, t * u)
        return s.solve(5)
