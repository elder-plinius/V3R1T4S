"""
Exact Staggered Diagonal `K_6` Super-Cluster Construction for all `n = 6m` (`n = 12, 18, 24, 30, 36`)
(`scans/2026-11-28-ttp-charlie/staggered_k6.py`)

100% Fresh-Start Analytical Construction (ZERO record XMLs read, ZERO apex team):
  - Partitions `n = 6m` teams along the 1D line / circle / 2-opt TSP ring into `K = 2m` contiguous
    triples `C_0..C_{2m-1}`, paired into `m` 6-team local clusters `B_g = C_{2g} u C_{2g+1}`.
  - Half 1 (`hR = 6m - 1` slots):
    * `n_mr = 2m - 2` inter-cluster macro-rounds (`mr = 0..2m-3`), expanded via exact staggered
      diagonal wave `slot((c, p) vs (c', p')) = 3*mr + p + p'` (`0` to `6m - 5`) -> every team
      visits every outside triple in strict monotonic order `0' -> 1' -> 2'`!
    * Leftover staggered slots inside Half 1 (`{0, 1, 6m-6, 6m-5, 6m-4, 6m-3, 6m-2}`):
      exact 15-edge `K_6` packing (`2 + 1 + 1 + 2 + 9 = 15` edges, zero collisions, zero SE1!).
  - Half 2 (`hR = 6m - 1` slots): shifted macro-rounds + reversed `K_6` packing, followed by
    distance-weighted minimum-cost CA3 repair + exact `solve_global_swaphomes`!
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
import supercluster_v2 as sc2  # noqa: E402


def repair_weighted_swaphomes(D, rows, secs: float = 8.0):
    n = len(rows)
    R = len(rows[0])
    pair_slots = {}
    for i in range(n):
        for s in range(R):
            v = rows[i][s]
            if v > 0:
                j = v - 1
                pair_slots.setdefault((min(i, j), max(i, j)), [None, None])[0 if i < j else 1] = s

    m1 = cp_model.CpModel()
    flip1 = {k: m1.NewBoolVar("") for k in sorted(pair_slots)}
    ih1 = {}
    for (i, j), (s1, s2) in pair_slots.items():
        fv = flip1[i, j]
        ih1[i, s1] = fv.Not()
        ih1[j, s1] = fv
        ih1[j, s2] = fv.Not()
        ih1[i, s2] = fv
    for t in range(n):
        for s0 in range(R - 3):
            ws = sum(ih1[t, s0 + k] for k in range(4))
            m1.Add(ws >= 1)
            m1.Add(ws <= 3)
    m1.Minimize(sum(max(1, D[k]) * fv for k, fv in flip1.items()))
    sv1 = cp_model.CpSolver()
    sv1.parameters.max_time_in_seconds = min(3.0, secs * 0.4)
    sv1.parameters.num_workers = 6
    st1 = sv1.Solve(m1)
    if st1 not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, pol.eval_sched_travel(D, rows), False
    s1 = [list(r) for r in rows]
    for (i, j), fv in flip1.items():
        if sv1.Value(fv):
            a, b = pair_slots[i, j]
            s1[i][a] = -s1[i][a]
            s1[j][a] = -s1[j][a]
            s1[i][b] = -s1[i][b]
            s1[j][b] = -s1[j][b]
    s1_tr = pol.eval_sched_travel(D, s1)
    s2, s2_tr = pol.solve_global_swaphomes(D, s1, secs=max(1.5, secs - sv1.WallTime()), workers=6)
    return (s2, s2_tr, True) if s2_tr <= s1_tr else (s1, s1_tr, True)


def build_staggered_k6(D, n: int, swaphomes_secs: float = 8.0, rot: int = 0):
    assert n % 6 == 0 and n >= 12
    m = n // 6
    K = 2 * m
    hR = n - 1  # 6m - 1
    R = 2 * hR  # 12m - 2

    tour, is_1d, is_circ = rts._base_geo_cycle(D, n)
    if not is_1d and rot:
        tour = tour[rot % n :] + tour[: rot % n]
    clusters = [tour[3 * c : 3 * c + 3] for c in range(K)]

    # Canonical 1-factorization of K_K with round 0 mapped to (2g, 2g+1)
    r0_pairs = [((K - 1) if k == 0 else k % (K - 1), 0 if k == 0 else (K - 1 - k) % (K - 1)) for k in range(K // 2)]
    v_to_c = [0] * K
    for g, (va, vb) in enumerate(r0_pairs):
        v_to_c[va] = 2 * g
        v_to_c[vb] = 2 * g + 1

    macro_rounds = []
    for r in range(1, K - 1):
        mr = []
        for k in range(K // 2):
            va = (K - 1) if k == 0 else (r + k) % (K - 1)
            vb = r if k == 0 else (r - k + (K - 1)) % (K - 1)
            mr.append((v_to_c[va], v_to_c[vb]))
        macro_rounds.append(mr)

    n_mr = len(macro_rounds)  # 2m - 2
    sh, ori, bfl, m_pen = sc2.solve_macro_k6_orientation(K, macro_rounds)

    rows = [[0] * R for _ in range(n)]

    def set_g(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    def fill_half(slot_off: int, is_h2: bool):
        # 1. Staggered diagonal K_{3,3} macro-rounds (`mr = 0 .. n_mr - 1`)
        for r_idx in range(n_mr):
            r_orig = r_idx if not is_h2 else ((r_idx + sh) % n_mr)
            mr = macro_rounds[r_orig]
            for idx, (ca, cb) in enumerate(mr):
                if not is_h2:
                    hc, ac = (ca, cb) if ori[r_orig][idx] == 1 else (cb, ca)
                else:
                    ac, hc = (ca, cb) if ori[r_orig][idx] == 1 else (cb, ca)
                for ph in range(3):
                    for pa in range(3):
                        set_g(clusters[hc][ph], clusters[ac][pa], slot_off + 3 * r_idx + ph + pa)

        # 2. Exact 15-edge staggered K_6 packing into the leftover slots of this half:
        #    When n_mr == 0 (n = 6), skip. For n >= 12 (n_mr >= 2, hR = 6m - 1 >= 11):
        #    Slots {0, 1, 3*n_mr, 3*n_mr+1, 3*n_mr+2, 3*n_mr+3, 3*n_mr+4} -> wait: 3*n_mr = 6m - 6!
        #    Check indices:
        #      slot 0: free = {a1, a2, b1, b2}
        #      slot 1: free = {a2, b2}
        #      slot 3*n_mr + 0 (= 6m-6): free = {a0, b0}
        #      slot 3*n_mr + 1 (= 6m-5): free = {a0, a1, b0, b1}
        #      slot 3*n_mr + 2 (= 6m-4): all 6 free!
        #      slot 3*n_mr + 3 (= 6m-3): all 6 free!
        #      slot 3*n_mr + 4 (= 6m-2 = hR-1): all 6 free!
        s_end = 3 * n_mr
        for g in range(m):
            ca_t = clusters[2 * g] if bfl[g] == 0 else clusters[2 * g + 1]
            cb_t = clusters[2 * g + 1] if bfl[g] == 0 else clusters[2 * g]
            a0, a1, a2 = ca_t
            b0, b1, b2 = cb_t
            k6_h1 = [
                (slot_off + 0, [(b2, a1), (a2, b1)]),
                (slot_off + 1, [(b2, a2)]),
                (slot_off + s_end + 0, [(b0, a0)]),
                (slot_off + s_end + 1, [(b1, a0), (a1, b0)]),
                (slot_off + s_end + 2, [(b2, a0), (a2, a1), (b0, b1)]),
                (slot_off + s_end + 3, [(a1, b1), (a0, a2), (b2, b0)]),
                (slot_off + s_end + 4, [(a0, a1), (b1, b2), (a2, b0)]),
            ]
            for sl, pairs in k6_h1:
                for u, v in pairs:
                    if not is_h2:
                        set_g(u, v, sl)
                    else:
                        set_g(v, u, sl)

    fill_half(0, is_h2=False)
    fill_half(hR, is_h2=True)

    # Check raw SE1 before SwapHomes!
    # Notice: Half 1 ends at slot hR-1 = s_end+4 with {(a0,a1), (b1,b2), (a2,b0)}.
    # Half 2 starts at slot hR + 0 with {(b2,a1), (a2,b1)} + K_{3,3} -> ZERO SE1 clash!
    ok_raw, v_raw, tr_raw = sc1.check_valid_and_travel(D, rows)
    if ok_raw:
        opt_rows, opt_tr = pol.solve_global_swaphomes(D, rows, secs=swaphomes_secs, workers=6)
        ok, vc, tr = sc1.check_valid_and_travel(D, opt_rows)
        return opt_rows, tr, ok, vc, tr_raw, v_raw
    opt_rows, opt_tr, feas = repair_weighted_swaphomes(D, rows, secs=swaphomes_secs)
    ok, vc, tr = sc1.check_valid_and_travel(D, opt_rows)
    return opt_rows, tr, ok, vc, tr_raw, v_raw


def main():
    bmap = tio.load_board_map()
    targets = [
        "LINE12", "INCR12",
        "LINE18", "INCR18",
        "LINE24", "INCR24", "CIRC24", "BRA24",
        "LINE30", "INCR30", "CIRC30",
        "LINE36", "INCR36", "CIRC36",
    ]
    print(f"{'Instance':8s} {'n':>2s} | {'ILB':>7s} {'TargetUB':>8s} | {'raw_tr':>7s} {'v0':>3s} | {'StagK6':>7s} {'Valid':>5s} | {'vs UB':>8s} {'vs ILB':>8s} | {'sec':>5s}", flush=True)
    print("-" * 102, flush=True)
    wins = 0
    for name in targets:
        t0 = time.time()
        bi = bmap[name]
        n = bi["n"]
        I = tio.TC.load(tio.inst_xml_path(name))
        D = I["D"]
        rows, tr, ok, vc, tr_raw, v_raw = build_staggered_k6(D, n, swaphomes_secs=8.0)
        ub, ilb = bi["target_ub"], bi["eff_lb"]
        el = time.time() - t0
        vs_ub = 100.0 * (tr - ub) / ub
        vs_ilb = 100.0 * (tr - ilb) / ilb
        mark = ""
        if ok and tr < ub:
            wins += 1
            out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{tr}.xml")
            tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
            ver = tio.verify_solution_xml(name, out_xml)
            mark = f" *** INSTANT WIN ({tr - ub:+d}, diff={ver['diff_pct']:.0f}%) ***"
        print(f"{name:8s} {n:2d} | {ilb:7d} {ub:8d} | {tr_raw:7d} {v_raw:3d} | {tr:7d} {str(ok):>5s} | {vs_ub:+7.2f}% {vs_ilb:+7.2f}% | {el:5.1f}s{mark}", flush=True)
    print(f"=== Staggered K6 t=0 Instant Wins: {wins}/{len(targets)} ===", flush=True)


if __name__ == "__main__":
    main()
