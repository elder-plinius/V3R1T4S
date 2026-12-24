"""
Junction-23 Branch 1 — Tier 1A `16/16` Finisher (`scans/2026-11-28-ttp-charlie/run_j23_branch1_t1a.py`)
Targets the ONLY 2 remaining Tier 1A rows:
  1. `LINE18` (n=18, R=34, UB=1,666, start=1,688 +22 pts):
       2 iterated cycles of Half-Season `Beam-LNS` (W=75,000, fwd/rev s_cut in {20, 18, 17})
       -> 240s 6x ttsa_v4 on top-6 distinct LNS leaves -> 120s Heavy k=7..8 CP-SAT.
  2. `LINE24` (n=24, R=46, UB=3,760, prev=3,862 +102 pts):
       6 genuinely diverse `3 + K_6 + 3` seeds (shuffled pre/post round orders, flipped H/A,
       diverse K_6 orientations) -> Stage 1 (360s x6) -> Stage 2 (480s x6) -> Stage 3 (600s x6 if <=+2.0%).
Auto dual-verifies any WR via `tio.verify_solution_xml` (ttp_check + RobinX + novelty diff).
"""
import datetime
import glob
import json
import os
import random
import shutil
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import run_strike5 as rs5  # noqa: E402
import run_j21_branch1 as rj21  # noqa: E402
import p3_6m_k33 as p3k  # noqa: E402
import run_k33_gate as rk33  # noqa: E402
import run_ttp_stage as rts  # noqa: E402

BEAM_LNS = os.path.join(CHARLIE_DIR, "beam_1d_lns")
BIN_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_DIR = os.path.join(CHARLIE_DIR, "work", "saved_j23_t1a")
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j23_t1a_run")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rev_sched(rows):
    return [list(reversed(r)) for r in rows]


def dual_verify_and_bank(nm: str, rows, tr: int, ub: int, tag: str):
    os.makedirs(tio.WINS_DIR, exist_ok=True)
    xml_out = os.path.join(tio.WINS_DIR, f"WIN_{nm}_{tr}.xml")
    tio.sched_to_robinx_xml(nm, rows, xml_out, contributor=tag)
    try:
        res = tio.verify_solution_xml(nm, xml_out)
        print(
            f"  *** NEW WORLD RECORD BANKED: {xml_out} ({tr} vs UB {ub}, {tr - ub:+d}) "
            f"| {res['ttp_check']} | {res['robinx']} | diff={res['diff_pct']}% ***",
            flush=True,
        )
        return True
    except Exception as e:
        print(f"  [DUAL-VERIFY FAILED {nm}] {e}", flush=True)
        if os.path.exists(xml_out):
            os.remove(xml_out)
        return False


def run_line18(bmap: dict):
    t0 = time.time()
    nm = "LINE18"
    n = bmap[nm]["n"]
    R = 2 * (n - 1)
    ub = bmap[nm]["target_ub"]
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    dp = os.path.join(WORK_DIR, "LINE18.dist")
    tio.write_dist_file(nm, dp)

    ckpt = os.path.join(CHARLIE_DIR, "work", "saved_branch4c", "LINE18_1688.sched")
    cur_rows = tio.read_sched_file(ckpt)
    cur_tr = pol.eval_sched_travel(D, cur_rows)
    print(f"\n[{now_s()}] === PART 1: LINE18 (n={n} R={R} UB={ub}) starting from {cur_tr} ({cur_tr - ub:+d}) ===", flush=True)

    cycle_specs = [
        [
            ("c1_fwd_20", False, 20, 0.34, 80.0),
            ("c1_rev_20", True,  20, 0.34, 80.0),
            ("c1_fwd_18", False, 18, 0.38, 90.0),
            ("c1_rev_17", True,  17, 0.38, 90.0),
        ],
        [
            ("c2_fwd_21", False, 21, 0.32, 80.0),
            ("c2_rev_21", True,  21, 0.32, 80.0),
            ("c2_fwd_19", False, 19, 0.36, 90.0),
            ("c2_rev_18", True,  18, 0.36, 90.0),
        ],
    ]

    base_seed = 51000
    for ci, passes in enumerate(cycle_specs):
        if cur_tr < ub:
            break
        print(f"[{now_s()}] [LINE18] Beam-LNS Cycle {ci + 1} from {cur_tr} ({cur_tr - ub:+d})", flush=True)
        all_leaves = [(cur_tr, cur_rows)]
        seen_sigs = {tuple(tuple(r) for r in cur_rows)}

        for pi, (lbl, do_rev, s_cut, ns, secs) in enumerate(passes):
            if cur_tr < ub:
                break
            src_rows = rev_sched(cur_rows) if do_rev else cur_rows
            in_p = os.path.join(WORK_DIR, f"l18_c{ci}_in{pi}.sched")
            tio.write_sched_file(src_rows, in_p)
            pref = os.path.join(WORK_DIR, f"l18_c{ci}_p{pi}")
            jp = os.path.join(WORK_DIR, f"l18_c{ci}_p{pi}.json")
            for old_f in glob.glob(f"{pref}_*.sched"):
                os.remove(old_f)

            subprocess.run(
                [BEAM_LNS, dp, "75000", "8", f"{ns:.3f}", str(base_seed + (ci + 1) * 10000 + pi * 1009), f"{secs:.1f}", str(ub), pref, jp, in_p, str(s_cut)],
                check=True,
            )
            j = json.load(open(jp))
            print(
                f"[{now_s()}] [LINE18] {lbl} (cut={s_cut}/{R}): beam_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}",
                flush=True,
            )
            for li in range(j["n_saved"]):
                lp = f"{pref}_{li}.sched"
                lr = tio.read_sched_file(lp)
                if do_rev:
                    lr = rev_sched(lr)
                ltr = pol.eval_sched_travel(D, lr)
                sig = tuple(tuple(row) for row in lr)
                if sig not in seen_sigs:
                    seen_sigs.add(sig)
                    all_leaves.append((ltr, lr))
                if ltr < cur_tr:
                    cur_tr, cur_rows = ltr, lr
                    print(f"[{now_s()}] [LINE18] *** Beam-LNS DIRECT IMPROVEMENT: {cur_tr} ({cur_tr - ub:+d}) ***", flush=True)
                    if cur_tr < ub:
                        dual_verify_and_bank(nm, cur_rows, cur_tr, ub, "Charlie-J23-B1-BeamLNS")
                os.remove(lp)

        if cur_tr >= ub and all_leaves:
            all_leaves.sort(key=lambda z: z[0])
            top6 = all_leaves[:6]
            in_v4 = []
            for wi in range(6):
                ip = os.path.join(WORK_DIR, f"l18_c{ci}_v4in{wi}.sched")
                tio.write_sched_file(top6[wi % len(top6)][1], ip)
                in_v4.append(ip)
            res = rs5.run_v4_batch(dp, nm, f"L18C{ci}", in_v4, [10, 11, 10, 11, 10, 11], secs=240.0, base_seed=base_seed + (ci + 1) * 50000)
            v4_tr = res[0][0]["best"]
            print(f"[{now_s()}] [LINE18] Cycle {ci + 1} -> v4 (240s): best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res]}", flush=True)
            if v4_tr < cur_tr:
                cur_tr, cur_rows = v4_tr, res[0][1]
                if cur_tr < ub:
                    dual_verify_and_bank(nm, cur_rows, cur_tr, ub, "Charlie-J23-B1-BeamLNS-v4")

    if cur_tr >= ub:
        p_r, p_tr = rs5.polish_heavy_1b(D, cur_rows, total_secs=120.0, seed=base_seed + 999)
        print(f"[{now_s()}] [LINE18] Heavy k=7..8 CP-SAT (120s): {cur_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
        if p_tr < cur_tr:
            cur_tr, cur_rows = p_tr, p_r
            if cur_tr < ub:
                dual_verify_and_bank(nm, cur_rows, cur_tr, ub, "Charlie-J23-B1-CPSAT")

    os.makedirs(SAVED_DIR, exist_ok=True)
    out_ckpt = os.path.join(SAVED_DIR, f"LINE18_{cur_tr}.sched")
    tio.write_sched_file(cur_rows, out_ckpt)
    print(f"[{now_s()}] [LINE18] DONE in {(time.time()-t0)/60:.1f}m | final={cur_tr} ({100*(cur_tr-ub)/ub:+.2f}%) | saved={out_ckpt}", flush=True)
    return cur_tr


def build_diverse_line24_seed(D, rng_seed: int, flip_ha: bool, rev_tour: bool):
    """Build genuinely diverse 3+K_6+3 seeds for 1D LINE24 by shuffling macro round order, H/A flip, and tour reversal."""
    n = 24
    Q = 8
    m = 4
    hR = 23
    R = 46
    pre_r, post_r = rj21.get_decomp_for_kpre(Q, 3)
    rng = random.Random(rng_seed)
    pre_r = list(pre_r)
    post_r = list(post_r)
    rng.shuffle(pre_r)
    rng.shuffle(post_r)

    tour, _, _ = rts._base_geo_cycle(D, n)
    if rev_tour:
        tour = list(reversed(tour))
    clusters = [tour[3 * c : 3 * c + 3] for c in range(Q)]
    rows = [[0] * R for _ in range(n)]

    def set_g(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    def place_k33(rnd, s0, rev=False):
        for ca, cb in rnd:
            hc, ac = (clusters[cb], clusters[ca]) if (rev ^ flip_ha) else (clusters[ca], clusters[cb])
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

    sl = 0
    for rnd in pre_r:
        place_k33(rnd, sl, rev=False); sl += 3
    place_k6(sl, rev=False); sl += 5
    for rnd in post_r:
        place_k33(rnd, sl, rev=False); sl += 3
    for rnd in post_r:
        place_k33(rnd, sl, rev=True); sl += 3
    place_k6(sl, rev=True); sl += 5
    for rnd in pre_r:
        place_k33(rnd, sl, rev=True); sl += 3
    assert sl == R
    return rk33.orient_k6_min_v(rows, n, 3, 3, tour)


def run_parallel_v4(nm: str, D, seed_paths: list, secs: int, base_seed: int, tag: str):
    dp = os.path.join(WORK_DIR, f"{nm}_dist.txt")
    tio.write_dist_file(nm, dp)
    procs = []
    for i, sp in enumerate(seed_paths):
        op = os.path.join(WORK_DIR, f"{nm}_{tag}_w{i}.sched")
        jp = os.path.join(WORK_DIR, f"{nm}_{tag}_w{i}.json")
        cmd = [BIN_V4, dp, str(secs), str(base_seed + i), "10", op, jp, sp]
        procs.append((i, op, subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
    best_tr, best_rows, best_path = 10**18, None, None
    results = []
    for i, op, p in procs:
        p.communicate()
        if os.path.exists(op):
            r = tio.read_sched_file(op)
            ok, vc, tr = sc1.check_valid_and_travel(D, r)
            results.append((i, ok, vc, tr))
            if ok and tr < best_tr:
                best_tr, best_rows, best_path = tr, r, op
    return best_tr, best_rows, best_path, results


def run_line24(bmap: dict):
    t0 = time.time()
    nm = "LINE24"
    ub = bmap[nm]["target_ub"]
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    prev_ckpt = os.path.join(CHARLIE_DIR, "work", "saved_j21_b1", "LINE24_3862.sched")
    print(f"\n[{now_s()}] === PART 2: LINE24 (n=24 UB={ub}) Diverse 3+K_6+3 Multi-Stage Strike ===", flush=True)

    # 6 genuinely diverse seeds (5 fresh shuffled 3+K_6+3 + 1 prev best 3862)
    seed_paths = []
    specs = [(101, False, False), (202, True, False), (303, False, True), (404, True, True), (505, False, False)]
    for idx, (rs, fl, rv) in enumerate(specs):
        rows = build_diverse_line24_seed(D, rs, fl, rv)
        sp = os.path.join(WORK_DIR, f"LINE24_init_{idx}.sched")
        tio.write_sched_file(rows, sp)
        seed_paths.append(sp)
    seed_paths.append(prev_ckpt)

    b_tr, b_rows, b_path, res1 = run_parallel_v4(nm, D, seed_paths, 360, 61000, "s1")
    print(f"[{now_s()}] [LINE24 S1 360s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {100*(b_tr-ub)/ub:+.2f}%) | all={[x[3] for x in res1 if x[1]]}", flush=True)
    if b_rows is not None and b_tr < ub:
        dual_verify_and_bank(nm, b_rows, b_tr, ub, "Charlie-J23-B1-K33Div")

    if b_path is not None and b_tr >= ub:
        b2_tr, b2_rows, b2_path, res2 = run_parallel_v4(nm, D, [b_path] * 6, 480, 62000, "s2")
        if b2_rows is not None and b2_tr < b_tr:
            b_tr, b_rows, b_path = b2_tr, b2_rows, b2_path
        print(f"[{now_s()}] [LINE24 S2 480s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {100*(b_tr-ub)/ub:+.2f}%) | all={[x[3] for x in res2 if x[1]]}", flush=True)
        if b_rows is not None and b_tr < ub:
            dual_verify_and_bank(nm, b_rows, b_tr, ub, "Charlie-J23-B1-K33Div")

    if b_path is not None and b_tr >= ub and 100.0 * (b_tr - ub) / ub <= 2.0:
        b3_tr, b3_rows, b3_path, res3 = run_parallel_v4(nm, D, [b_path] * 6, 600, 63000, "s3")
        if b3_rows is not None and b3_tr < b_tr:
            b_tr, b_rows, b_path = b3_tr, b3_rows, b3_path
        print(f"[{now_s()}] [LINE24 S3 600s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {100*(b_tr-ub)/ub:+.2f}%) | all={[x[3] for x in res3 if x[1]]}", flush=True)
        if b_rows is not None and b_tr < ub:
            dual_verify_and_bank(nm, b_rows, b_tr, ub, "Charlie-J23-B1-K33Div")

    if b_rows is not None:
        os.makedirs(SAVED_DIR, exist_ok=True)
        out_ckpt = os.path.join(SAVED_DIR, f"LINE24_{b_tr}.sched")
        tio.write_sched_file(b_rows, out_ckpt)
        print(f"[{now_s()}] [LINE24] DONE in {(time.time()-t0)/60:.1f}m | final={b_tr} ({100*(b_tr-ub)/ub:+.2f}%) | saved={out_ckpt}", flush=True)
    return b_tr


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    bmap = tio.load_board_map()
    run_line18(bmap)
    run_line24(bmap)
    shutil.rmtree(WORK_DIR, ignore_errors=True)
    # Clean up gate files too
    for f in glob.glob(os.path.join(CHARLIE_DIR, "work", "_gate_l18*")):
        os.remove(f)
    print("\n=== J23 BRANCH 1 TIER 1A FINISHER COMPLETE ===", flush=True)


if __name__ == "__main__":
    main()
