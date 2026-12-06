"""
Extend `K_{3,3} + K_6` Super-Cluster `P_3` to `n = 30` (`Q = 10`) and `n = 36` (`Q = 12`)
via 3-piece bipartite decomposition (`pre + K_6 + mid + post`) and run a 30s 6-core Step-0 Gate!
"""
import os
import sys
import subprocess
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import p3_6m_k33 as p3k  # noqa: E402


def get_3piece_bipartite_decomp(Q: int):
    """
    Partition K_Q \\ {(2g, 2g+1)} (Q-2 regular) into 3 bipartite regular graphs:
      - piece 0 (k0 rounds), piece 1 (k1 rounds), piece 2 (k2 rounds) with k0+k1+k2 = Q-2.
    For Q=10 (8 rounds): e.g. 4 + 2 + 2 or 3 + 3 + 2.
    For Q=12 (10 rounds): e.g. 4 + 4 + 2 or 4 + 3 + 3.
    """
    m = Q // 2
    edges = [(i, j) for i in range(Q) for j in range(i + 1, Q) if not (i % 2 == 0 and j == i + 1)]
    n_rounds = Q - 2

    # Try balanced 3-way splits (prefer k0, k1, k2 with k0 >= k1 >= k2)
    splits = [(4, 2, 2), (3, 3, 2)] if Q == 10 else [(4, 4, 2), (4, 3, 3), (5, 3, 2)]
    for k0, k1, k2 in splits:
        assert k0 + k1 + k2 == n_rounds
        ks = [k0, k1, k2]
        model = cp_model.CpModel()
        b = [[model.NewBoolVar("") for _ in range(Q)] for _ in range(3)]
        for p in range(3):
            model.Add(b[p][0] == 0)
            model.Add(sum(b[p]) == m)

        assign = {}
        for i, j in edges:
            vs = [model.NewBoolVar("") for _ in range(3)]
            model.AddExactlyOne(vs)
            assign[i, j] = vs
            for p in range(3):
                model.Add(b[p][i] + b[p][j] == 1).OnlyEnforceIf(vs[p])

        for u in range(Q):
            inc = [assign[min(u, w), max(u, w)] for w in range(Q) if (min(u, w), max(u, w)) in assign]
            for p in range(3):
                model.Add(sum(v[p] for v in inc) == ks[p])

        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 5.0
        sv.parameters.num_workers = 6
        st = sv.Solve(model)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            pieces = []
            for p in range(3):
                edg = [(i, j) for (i, j), vs in assign.items() if sv.Value(vs[p]) == 1]
                bip = [sv.Value(b[p][v]) for v in range(Q)]
                # Edge-color bipartite ks[p]-regular graph
                cm = cp_model.CpModel()
                x = {}
                for idx, (i, j) in enumerate(edg):
                    vs = [cm.NewBoolVar("") for _ in range(ks[p])]
                    cm.AddExactlyOne(vs)
                    x[idx] = vs
                for u in range(Q):
                    inc = [idx for idx, (i, j) in enumerate(edg) if i == u or j == u]
                    for c in range(ks[p]):
                        cm.Add(sum(x[idx][c] for idx in inc) == 1)
                cs = cp_model.CpSolver()
                cs.parameters.max_time_in_seconds = 3.0
                assert cs.Solve(cm) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
                rnds = []
                for c in range(ks[p]):
                    rnd = []
                    for idx, (i, j) in enumerate(edg):
                        if cs.Value(x[idx][c]):
                            if (bip[i] == 0) ^ (c % 2 == 1):
                                rnd.append((i, j))
                            else:
                                rnd.append((j, i))
                    rnds.append(rnd)
                pieces.append(rnds)
            return pieces
    raise RuntimeError(f"No 3-piece bipartite decomp for Q={Q}")


def build_k33_3piece(D, n: int, rot_tour: int = 0):
    Q = n // 3
    m = Q // 2
    hR = n - 1
    R = 2 * hR
    p0, p1, p2 = get_3piece_bipartite_decomp(Q)
    tour, is_1d, _ = rts._base_geo_cycle(D, n)
    if not is_1d and rot_tour:
        tour = tour[rot_tour % n :] + tour[: rot_tour % n]
    clusters = [tour[3 * c : 3 * c + 3] for c in range(Q)]
    rows = [[0] * R for _ in range(n)]

    def set_g(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    def place_k33(rnd, s0, rev=False):
        for ca, cb in rnd:
            hc, ac = (clusters[cb], clusters[ca]) if rev else (clusters[ca], clusters[cb])
            for t in range(3):
                for p in range(3):
                    q = (p + t) % 3
                    set_g(hc[p], ac[q], s0 + t)

    def place_k6(s0, rev=False):
        for g in range(m):
            t6 = clusters[2 * g] + clusters[2 * g + 1]
            for r5, pairs in enumerate(p3k.K6_BIP_ROUNDS):
                for a, b in pairs:
                    if rev:
                        set_g(t6[b], t6[a], s0 + r5)
                    else:
                        set_g(t6[a], t6[b], s0 + r5)

    # Half 1: p0 -> K_6 -> p1 -> p2
    sl = 0
    for rnd in p0:
        place_k33(rnd, sl, rev=False); sl += 3
    k6_s1 = sl
    place_k6(sl, rev=False); sl += 5
    for rnd in p1:
        place_k33(rnd, sl, rev=False); sl += 3
    for rnd in p2:
        place_k33(rnd, sl, rev=False); sl += 3
    assert sl == hR

    # Half 2: p0 (rev) -> K_6 (rev) -> p1 (rev) -> p2 (rev)
    for rnd in p0:
        place_k33(rnd, sl, rev=True); sl += 3
    k6_s2 = sl
    place_k6(sl, rev=True); sl += 5
    for rnd in p1:
        place_k33(rnd, sl, rev=True); sl += 3
    for rnd in p2:
        place_k33(rnd, sl, rev=True); sl += 3
    assert sl == R

    # Orient K_6 to minimize violations
    model = cp_model.CpModel()
    k6_o = {(g, r5, pi): model.NewBoolVar("") for g in range(m) for r5 in range(5) for pi in range(3)}
    viols = []
    for g in range(m):
        t6 = clusters[2 * g] + clusters[2 * g + 1]
        for u_idx, team in enumerate(t6):
            row_h = [None] * R
            for s in range(R):
                if k6_s1 <= s < k6_s1 + 5:
                    r5 = s - k6_s1
                    for pi, (a, b) in enumerate(p3k.K6_BIP_ROUNDS[r5]):
                        if a == u_idx: row_h[s] = k6_o[g, r5, pi]
                        elif b == u_idx: row_h[s] = k6_o[g, r5, pi].Not()
                elif k6_s2 <= s < k6_s2 + 5:
                    r5 = s - k6_s2
                    for pi, (a, b) in enumerate(p3k.K6_BIP_ROUNDS[r5]):
                        if a == u_idx: row_h[s] = k6_o[g, r5, pi].Not()
                        elif b == u_idx: row_h[s] = k6_o[g, r5, pi]
                else:
                    row_h[s] = 1 if rows[team][s] > 0 else 0
            for s0 in range(R - 3):
                w = row_h[s0 : s0 + 4]
                if all(isinstance(x, int) for x in w): continue
                vh = model.NewBoolVar(""); vl = model.NewBoolVar("")
                model.Add(sum(w) <= 3 + vh); model.Add(sum(w) >= 1 - vl)
                viols.extend([vh, vl])
    model.Minimize(sum(viols))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 3.0
    sv.Solve(model)
    for g in range(m):
        t6 = clusters[2 * g] + clusters[2 * g + 1]
        for r5, pairs in enumerate(p3k.K6_BIP_ROUNDS):
            for pi, (a, b) in enumerate(pairs):
                ov = sv.Value(k6_o[g, r5, pi])
                ta, tb = t6[a], t6[b]
                if ov == 1:
                    set_g(ta, tb, k6_s1 + r5); set_g(tb, ta, k6_s2 + r5)
                else:
                    set_g(tb, ta, k6_s1 + r5); set_g(ta, tb, k6_s2 + r5)
    return rows


def main():
    bmap = tio.load_board_map()
    targets = ["CIRC30", "LINE30", "INCR30", "CIRC36", "LINE36", "INCR36"]
    wdir = os.path.join(CHARLIE_DIR, "work", "gate_k33_30_36")
    os.makedirs(wdir, exist_ok=True)
    bin_v4 = os.path.join(CHARLIE_DIR, "ttsa_v4")

    seeds = {}
    for nm in targets:
        n = bmap[nm]["n"]; ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]
        rows = build_k33_3piece(D, n)
        ok0, v0, tr0 = sc1.check_valid_and_travel(D, rows)
        sp = os.path.join(wdir, f"{nm}_seed.sched")
        tio.write_sched_file(rows, sp)
        seeds[nm] = (sp, D, n, ub, v0, tr0)
        print(f"  {nm:7s} n={n:2d} oriented raw={tr0:7d} (v={v0:3d}) vs UB={ub:7d} ({100*(tr0-ub)/ub:+6.2f}%)", flush=True)

    print("\n=== 30s ttsa_v4 Gate on n=30/36 (6-core parallel) ===", flush=True)
    procs = []
    for i, nm in enumerate(targets):
        sp, D, n, ub, v0, tr0 = seeds[nm]
        op = os.path.join(wdir, f"{nm}_out.sched")
        jp = os.path.join(wdir, f"{nm}_out.json")
        dp = os.path.join(wdir, f"{nm}_dist.txt")
        tio.write_dist_file(nm, dp)
        cmd = [bin_v4, dp, "30", str(2001 + i), "10", op, jp, sp]
        procs.append((nm, op, subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))

    for nm, op, p in procs:
        p.communicate()
        sp, D, n, ub, v0, tr0 = seeds[nm]
        rows_f = tio.read_sched_file(op)
        ok, vc, tr = sc1.check_valid_and_travel(D, rows_f)
        print(f"  {nm:7s} 30s v4: valid={str(ok):5s} v={vc:2d} tr={tr:7d} vs UB={ub:7d} ({tr-ub:+7d}, {100*(tr-ub)/ub:+6.2f}%)", flush=True)


if __name__ == "__main__":
    main()
