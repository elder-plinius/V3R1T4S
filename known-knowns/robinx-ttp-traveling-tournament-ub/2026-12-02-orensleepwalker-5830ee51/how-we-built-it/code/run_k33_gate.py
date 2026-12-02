"""
Fast Step-0 Gate: `K_{3,3} + K_6 + K_{3,3}` (`p3_6m_k33.py`) + Optimal `K_6` Orientation + `ttsa_v4` Gate!
Tests `LINE12`, `LINE18`, `CIRC24`, `LINE24`, `INCR24`, `GAL24`, `BRA24`.
"""
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import p3_6m_k33 as p3k  # noqa: E402


def orient_k6_min_v(rows, n: int, k_pre: int, k_post: int, tour):
    """Use CP-SAT to orient all K_6 games (and optionally flip pre/post global H/A) minimizing CA3+SE1 violations."""
    Q = n // 3
    m = Q // 2
    hR = n - 1
    R = 2 * hR
    clusters = [tour[3 * c : 3 * c + 3] for c in range(Q)]

    # Extract fixed H/A outside K_6 slots:
    # Half 1 K_6 is at slots [3*k_pre .. 3*k_pre + 4]
    # Half 2 K_6 is at slots [hR + h2_pre*3 .. hR + h2_pre*3 + 4]
    k6_s1 = 3 * k_pre
    h2_pre = k_post if (k_post % 2 == 1) else k_pre
    k6_s2 = hR + 3 * h2_pre

    model = cp_model.CpModel()
    k6_o = {}
    for g in range(m):
        for r5 in range(5):
            for p_i in range(3):
                k6_o[g, r5, p_i] = model.NewBoolVar("")

    viols = []
    for g in range(m):
        t6 = clusters[2 * g] + clusters[2 * g + 1]
        for u_idx, team in enumerate(t6):
            row_h = [None] * R
            for s in range(R):
                if k6_s1 <= s < k6_s1 + 5:
                    r5 = s - k6_s1
                    for p_i, (a, b) in enumerate(p3k.K6_BIP_ROUNDS[r5]):
                        if a == u_idx:
                            row_h[s] = k6_o[g, r5, p_i]
                        elif b == u_idx:
                            row_h[s] = k6_o[g, r5, p_i].Not()
                elif k6_s2 <= s < k6_s2 + 5:
                    r5 = s - k6_s2
                    for p_i, (a, b) in enumerate(p3k.K6_BIP_ROUNDS[r5]):
                        if a == u_idx:
                            row_h[s] = k6_o[g, r5, p_i].Not()
                        elif b == u_idx:
                            row_h[s] = k6_o[g, r5, p_i]
                else:
                    row_h[s] = 1 if rows[team][s] > 0 else 0

            # Soft CA3 penalty on windows touching K_6 or seam
            for s0 in range(R - 3):
                w = row_h[s0 : s0 + 4]
                if all(isinstance(x, int) for x in w):
                    continue
                v_hi = model.NewBoolVar("")
                v_lo = model.NewBoolVar("")
                model.Add(sum(w) <= 3 + v_hi)
                model.Add(sum(w) >= 1 - v_lo)
                viols.extend([v_hi, v_lo])

    model.Minimize(sum(viols))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = 3.0
    st = sv.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE)

    new_rows = [list(r) for r in rows]
    for g in range(m):
        t6 = clusters[2 * g] + clusters[2 * g + 1]
        for r5 in range(5):
            for p_i, (a, b) in enumerate(p3k.K6_BIP_ROUNDS[r5]):
                ov = sv.Value(k6_o[g, r5, p_i])
                ta, tb = t6[a], t6[b]
                if ov == 1:
                    new_rows[ta][k6_s1 + r5] = tb + 1
                    new_rows[tb][k6_s1 + r5] = -(ta + 1)
                    new_rows[tb][k6_s2 + r5] = ta + 1
                    new_rows[ta][k6_s2 + r5] = -(tb + 1)
                else:
                    new_rows[tb][k6_s1 + r5] = ta + 1
                    new_rows[ta][k6_s1 + r5] = -(tb + 1)
                    new_rows[ta][k6_s2 + r5] = tb + 1
                    new_rows[tb][k6_s2 + r5] = -(ta + 1)
    return new_rows


def _run_one(args):
    nm, n, ub, secs, seed = args
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    tour, _, _ = rts._base_geo_cycle(D, n)
    rows, _, _, _, _, kp, kq = p3k.build_raw_k33_k6(D, n)
    rows = orient_k6_min_v(rows, n, kp, kq, tour)
    ok0, v0, tr0 = sc1.check_valid_and_travel(D, rows)

    wdir = os.path.join(CHARLIE_DIR, "work", f"gate_k33_{nm}")
    os.makedirs(wdir, exist_ok=True)
    inp = os.path.join(wdir, f"seed_{seed}.sched")
    out = os.path.join(wdir, f"out_{seed}.sched")
    tio.write_sched_file(rows, inp)
    # Run ttsa_v4!
    tio.run_ttsa_v4(nm, inp, out, secs=secs, seed=seed, sh=3, sw=-1) if hasattr(tio, "run_ttsa_v4") else None
    return nm, n, ub, ok0, v0, tr0, inp, out


def main():
    import subprocess
    bmap = tio.load_board_map()
    targets = ["LINE12", "LINE18", "CIRC24", "LINE24", "INCR24", "GAL24", "BRA24"]
    wdir = os.path.join(CHARLIE_DIR, "work", "gate_k33")
    os.makedirs(wdir, exist_ok=True)
    bin_v4 = os.path.join(CHARLIE_DIR, "ttsa_v4")

    print("=== Step 0a: Oriented K_{3,3}+K_6 Seed Quality ===", flush=True)
    seeds = {}
    for nm in targets:
        n = bmap[nm]["n"]
        ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]
        tour, _, _ = rts._base_geo_cycle(D, n)
        rows, _, _, _, _, kp, kq = p3k.build_raw_k33_k6(D, n)
        rows = orient_k6_min_v(rows, n, kp, kq, tour)
        ok0, v0, tr0 = sc1.check_valid_and_travel(D, rows)
        sp = os.path.join(wdir, f"{nm}_seed.sched")
        tio.write_sched_file(rows, sp)
        seeds[nm] = (sp, D, n, ub, v0, tr0)
        print(f"  {nm:7s} n={n:2d} oriented raw={tr0:7d} (v={v0:2d}, ok={str(ok0):5s}) vs UB={ub:7d} ({100*(tr0-ub)/ub:+6.2f}%)", flush=True)

    print("\n=== Step 0b: 30s ttsa_v4 Gate (6-core parallel) ===", flush=True)
    procs = []
    for i, nm in enumerate(["LINE18", "CIRC24", "LINE24", "INCR24", "GAL24", "BRA24"]):
        sp, D, n, ub, v0, tr0 = seeds[nm]
        op = os.path.join(wdir, f"{nm}_out.sched")
        jp = os.path.join(wdir, f"{nm}_out.json")
        dp = os.path.join(wdir, f"{nm}_dist.txt")
        tio.write_dist_file(nm, dp)
        cmd = [bin_v4, dp, "30", str(1001 + i), "10", op, jp, sp]
        procs.append((nm, op, subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))

    for nm, op, p in procs:
        out_txt, _ = p.communicate()
        sp, D, n, ub, v0, tr0 = seeds[nm]
        if os.path.exists(op):
            rows_f = tio.read_sched_file(op)
            ok, vc, tr = sc1.check_valid_and_travel(D, rows_f)
            print(f"  {nm:7s} 30s v4: valid={str(ok):5s} v={vc:2d} tr={tr:7d} vs UB={ub:7d} ({tr-ub:+7d}, {100*(tr-ub)/ub:+6.2f}%)", flush=True)
        else:
            print(f"  {nm:7s} 30s v4: NO OUTPUT ({out_txt.strip()[:120]})", flush=True)


if __name__ == "__main__":
    main()
