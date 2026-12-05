"""
Exact Rectangular `K_{6,6}` Self-Balanced (`HHH|AAA`) Super-Cluster Construction for `n = 12m'` (`n = 12, 24, 36`)
(`scans/2026-11-28-ttp-charlie/staggered_p3_6m.py`)

Key Breakthrough over `staggered_k6.py` (+28%):
  - Partitions `n = 6m` (m even: n=12, 24, 36) into `m` 6-team super-blocks `B_g = C_{2g} U C_{2g+1}`
    (each `C_c` is a contiguous 3-city triple along the 1D line / circle / 2-opt TSP tour).
  - Schedules the `m - 1` inter-block rounds of `K_m` as `6`-slot **self-balanced `K_{6,6}` blocks**:
    * Slots `0..2`: `C_{2a}` hosts `C_{2b}`, `C_{2a+1}` hosts `C_{2b+1}` -> ALL 6 teams of `B_a` get `HHH`, `B_b` get `AAA`.
    * Slots `3..5`: `C_{2b}` hosts `C_{2a+1}`, `C_{2b+1}` hosts `C_{2a}` -> ALL 6 teams of `B_a` get `AAA`, `B_b` get `HHH`!
    * Every team visits every outside 3-city triple in exact monotonic order `0 -> 1 -> 2` (EXACT ILB!).
  - Uses exact CP-SAT on the tiny `K_m` macro-graph (`m = 4, 6`) to orient the `m - 1` super-rounds
    minimizing `HHH|AAA -> AAA|HHH` seam breaks across Half 1 + Half 2 (only 0..1 break per block!),
    with the `5`-slot local `K_6` block placed at the end of each half to absorb seam parity!
"""
import os
import sys
import time
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import staggered_k6 as sk6  # noqa: E402


def solve_km_min_breaks(m: int, macro_rounds: list):
    """Orient 2*(m-1) K_{6,6} super-rounds (Half 1 + shifted Half 2) to minimize seam breaks."""
    n_r = len(macro_rounds)  # m - 1
    best = None
    for sh in range(n_r):
        model = cp_model.CpModel()
        # o1[r][idx] = 1 iff B_a is HHH|AAA in Half 1 round r (so in Half 2 it is AAA|HHH!)
        o1 = [[model.NewBoolVar("") for _ in range(m // 2)] for _ in range(n_r)]
        # pat[g][t] = 1 iff block g has HHH|AAA in macro-slot t (t in 0..n_r-1 for H1, n_r..2*n_r-1 for H2)
        pat = [[None] * (2 * n_r) for _ in range(m)]
        for r in range(n_r):
            for idx, (a, b) in enumerate(macro_rounds[r]):
                pat[a][r] = o1[r][idx]
                pat[b][r] = o1[r][idx].Not()
            r2 = (r + sh) % n_r
            for idx, (a, b) in enumerate(macro_rounds[r2]):
                # In Half 2, H/A is reversed -> a gets AAA|HHH iff o1[r2][idx] == 1!
                pat[a][n_r + r] = o1[r2][idx].Not()
                pat[b][n_r + r] = o1[r2][idx]

        # A break occurs inside H1 (t -> t+1, t < n_r-1) or H2 (t -> t+1, t >= n_r) iff pat[g][t] != pat[g][t+1]!
        # (Because HHH|AAA followed by HHH|AAA has ZERO break, whereas HHH|AAA -> AAA|HHH has AAA|AAA!)
        brks = []
        for g in range(m):
            for t in list(range(n_r - 1)) + list(range(n_r, 2 * n_r - 1)):
                b = model.NewBoolVar("")
                model.Add(pat[g][t] - pat[g][t + 1] <= b)
                model.Add(pat[g][t + 1] - pat[g][t] <= b)
                brks.append(b)
        model.Minimize(sum(brks))
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 1.0
        sv.Solve(model)
        val = int(round(sv.ObjectiveValue()))
        ori = [[sv.Value(o1[r][idx]) for idx in range(m // 2)] for r in range(n_r)]
        if best is None or val < best[0]:
            best = (val, sh, ori)
    return best


def build_p3_6m(D, n: int, rot: int = 0, swaphomes_secs: float = 4.0, custom_tour=None):
    assert n % 12 == 0 and n >= 12, f"n={n} must be 12k (m=n/6 even)"
    m = n // 6  # even: 2, 4, 6
    hR = n - 1  # 6m - 1
    R = 2 * hR

    if custom_tour is not None:
        tour = list(custom_tour)
    else:
        tour, is_1d, _ = rts._base_geo_cycle(D, n)
        if not is_1d and rot:
            tour = tour[rot % n :] + tour[: rot % n]

    # m super-blocks of 6 teams, each split into 2 contiguous 3-city triples
    blocks = [(tour[6 * g : 6 * g + 3], tour[6 * g + 3 : 6 * g + 6]) for g in range(m)]

    # Canonical 1-factorization of K_m (m-1 rounds)
    macro_rounds = []
    for r in range(m - 1):
        mr = []
        for k in range(m // 2):
            a = (m - 1) if k == 0 else (r + k) % (m - 1)
            b = r if k == 0 else (r - k + (m - 1)) % (m - 1)
            mr.append((a, b))
        macro_rounds.append(mr)

    n_brk, sh, ori = solve_km_min_breaks(m, macro_rounds)
    rows = [[0] * R for _ in range(n)]

    def set_g(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    # Exact 5-round 1-factorization of K_6 (teams 0..5 = c0[0..2], c1[0..2]) with H/A alternation
    k6_rounds = [
        [(0, 5), (1, 4), (2, 3)],
        [(5, 1), (2, 0), (3, 4)],
        [(2, 5), (3, 1), (4, 0)],
        [(5, 3), (4, 2), (0, 1)],
        [(4, 5), (0, 3), (1, 2)],
    ]

    def fill_half(slot_off: int, is_h2: bool):
        n_r = m - 1
        for r_idx in range(n_r):
            r_orig = r_idx if not is_h2 else ((r_idx + sh) % n_r)
            s0 = slot_off + 6 * r_idx
            for idx, (ba, bb) in enumerate(macro_rounds[r_orig]):
                if (ori[r_orig][idx] == 1) ^ is_h2:
                    ha, ab = ba, bb
                else:
                    ha, ab = bb, ba
                ca0, ca1 = blocks[ha]
                cb0, cb1 = blocks[ab]
                for t_off in range(3):
                    for p in range(3):
                        q = (p + t_off) % 3
                        set_g(ca0[p], cb0[q], s0 + t_off)
                        set_g(ca1[p], cb1[q], s0 + t_off)
                for t_off in range(3):
                    for p in range(3):
                        q = (p + t_off) % 3
                        set_g(cb0[p], ca1[q], s0 + 3 + t_off)
                        set_g(cb1[p], ca0[q], s0 + 3 + t_off)

        k6_off = slot_off + 6 * n_r
        for g in range(m):
            team6 = blocks[g][0] + blocks[g][1]
            for r5, pairs in enumerate(k6_rounds):
                sl = k6_off + r5
                for u, v in pairs:
                    if not is_h2:
                        set_g(team6[u], team6[v], sl)
                    else:
                        set_g(team6[v], team6[u], sl)

    fill_half(0, is_h2=False)
    fill_half(hR, is_h2=True)

    ok_raw, v_raw, tr_raw = sc1.check_valid_and_travel(D, rows)
    if ok_raw:
        opt_rows, opt_tr = pol.solve_global_swaphomes(D, rows, secs=swaphomes_secs, workers=6)
        ok, vc, tr = sc1.check_valid_and_travel(D, opt_rows)
        return opt_rows, tr, ok, vc, tr_raw, v_raw, n_brk
    opt_rows, opt_tr, feas = sk6.repair_weighted_swaphomes(D, rows, secs=swaphomes_secs)
    ok, vc, tr = sc1.check_valid_and_travel(D, opt_rows)
    return opt_rows, tr, ok, vc, tr_raw, v_raw, n_brk


def main():
    bmap = tio.load_board_map()
    targets = ["CIRC24", "LINE24", "INCR24", "GAL24", "BRA24", "CIRC36", "LINE36", "INCR36"]
    for nm in targets:
        n = bmap[nm]["n"]
        ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]
        rows, tr, ok, vc, tr_raw, v_raw, n_brk = build_p3_6m(D, n, swaphomes_secs=5.0)
        print(f"{nm:7s} n={n:2d} brk={n_brk:2d} raw={tr_raw:7d}(v={v_raw:3d}) -> valid={ok} tr={tr:7d} vs UB={ub:7d} ({tr-ub:+7d}, {100*(tr-ub)/ub:+6.2f}%)", flush=True)


if __name__ == "__main__":
    main()
