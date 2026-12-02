"""
Junction-21 Branch 1 Strike: `K_{3,3} + K_6 + K_{3,3}` Super-Cluster `P_3` + Multi-Stage `ttsa_v4`
Targets: `CIRC24` (Tier 1A, UB 2,958), `LINE24` (Tier 1A, UB 3,760), `INCR24` (Tier 1C, UB 44,884).

Each target runs:
  - Stage 1 (360s, 6 parallel diverse K_{3,3}+K_6 seeds: 3+K6+3 and 4+K6+2, tour rotations / RNG seeds)
  - Stage 2 (480s, 6 parallel continuations from best Stage 1 checkpoint)
  - Stage 3 (600s, 6 parallel continuations if within +1.5% of UB and not yet won)
Auto dual-verifies any WR with both `ttp_check.py` and `RobinX`, saves to `wins/`, and saves best checkpoints.
"""
import os
import sys
import time
import shutil
import subprocess
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import p3_6m_k33 as p3k  # noqa: E402
import run_k33_gate as rk33  # noqa: E402

BIN_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
WINS_DIR = os.path.join(CHARLIE_DIR, "wins")
SAVED_DIR = os.path.join(CHARLIE_DIR, "work", "saved_j21_b1")
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j21_b1_run")
ROBINX_BIN = "WORKSPACE/scans/2026-11-26-robinx-build/src/RobinX"
TTP_CHECK = "WORKSPACE/scans/2026-11-28-ttp-scout/code/ttp_check.py"
PY_BIN = "WORKSPACE/.venv-research/bin/python"


def get_decomp_for_kpre(Q: int, k_pre: int):
    """Exact bipartite decomposition of K_Q \\ {(2g,2g+1)} for a specific k_pre."""
    m = Q // 2
    edges = [(i, j) for i in range(Q) for j in range(i + 1, Q) if not (i % 2 == 0 and j == i + 1)]
    k_post = (Q - 2) - k_pre
    model = cp_model.CpModel()
    b_pre = [model.NewBoolVar("") for _ in range(Q)]
    b_post = [model.NewBoolVar("") for _ in range(Q)]
    model.Add(b_pre[0] == 0)
    model.Add(sum(b_pre) == m)
    model.Add(sum(b_post) == m)
    in_pre = {}
    for i, j in edges:
        v = model.NewBoolVar("")
        in_pre[i, j] = v
        model.Add(b_pre[i] + b_pre[j] == 1).OnlyEnforceIf(v)
        model.Add(b_post[i] + b_post[j] == 1).OnlyEnforceIf(v.Not())
    for u in range(Q):
        inc = [in_pre[min(u, w), max(u, w)] for w in range(Q) if (min(u, w), max(u, w)) in in_pre]
        model.Add(sum(inc) == k_pre)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = 3.0
    st = sv.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    pre_e = [(i, j) for (i, j), v in in_pre.items() if sv.Value(v) == 1]
    post_e = [(i, j) for (i, j), v in in_pre.items() if sv.Value(v) == 0]
    bp = [sv.Value(b_pre[v]) for v in range(Q)]
    bq = [sv.Value(b_post[v]) for v in range(Q)]

    def color_bip(edg_list, k_reg, bip):
        cm = cp_model.CpModel()
        x = {idx: [cm.NewBoolVar("") for _ in range(k_reg)] for idx in range(len(edg_list))}
        for vs in x.values():
            cm.AddExactlyOne(vs)
        for u in range(Q):
            inc = [idx for idx, (i, j) in enumerate(edg_list) if i == u or j == u]
            for c in range(k_reg):
                cm.Add(sum(x[idx][c] for idx in inc) == 1)
        cs = cp_model.CpSolver()
        cs.parameters.max_time_in_seconds = 3.0
        assert cs.Solve(cm) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
        rounds = []
        for c in range(k_reg):
            rnd = []
            for idx, (i, j) in enumerate(edg_list):
                if cs.Value(x[idx][c]):
                    rnd.append((i, j) if ((bip[i] == 0) ^ (c % 2 == 1)) else (j, i))
            rounds.append(rnd)
        return rounds

    return color_bip(pre_e, k_pre, bp), color_bip(post_e, k_post, bq)


def build_seed(D, n: int, k_pre: int, rot_tour: int = 0):
    Q = n // 3
    m = Q // 2
    hR = n - 1
    R = 2 * hR
    pre_r, post_r = get_decomp_for_kpre(Q, k_pre)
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

    sl = 0
    for rnd in pre_r:
        place_k33(rnd, sl, rev=False); sl += 3
    place_k6(sl, rev=False); sl += 5
    for rnd in post_r:
        place_k33(rnd, sl, rev=False); sl += 3
    assert sl == hR

    if len(post_r) % 2 == 1:
        for rnd in post_r:
            place_k33(rnd, sl, rev=True); sl += 3
        place_k6(sl, rev=True); sl += 5
        for rnd in pre_r:
            place_k33(rnd, sl, rev=True); sl += 3
    else:
        for rnd in pre_r:
            place_k33(rnd, sl, rev=True); sl += 3
        place_k6(sl, rev=True); sl += 5
        for rnd in post_r:
            place_k33(rnd, sl, rev=True); sl += 3
    assert sl == R

    return rk33.orient_k6_min_v(rows, n, len(pre_r), len(post_r), tour)


def dual_verify_and_bank(nm: str, rows, tr: int, ub: int):
    os.makedirs(WINS_DIR, exist_ok=True)
    xml_out = os.path.join(WINS_DIR, f"WIN_{nm}_{tr}.xml")
    tio.sched_to_robinx_xml(nm, rows, xml_out, contributor="Charlie-J21-B1-K33")
    try:
        res = tio.verify_solution_xml(nm, xml_out)
        print(f"  *** NEW WORLD RECORD BANKED: {xml_out} ({tr} vs UB {ub}, {tr - ub:+d}) | {res['ttp_check']} | {res['robinx']} | diff={res['diff_pct']}% ***", flush=True)
        return True
    except Exception as e:
        print(f"  [DUAL-VERIFY FAILED {nm}] {e}", flush=True)
        if os.path.exists(xml_out):
            os.remove(xml_out)
        return False


def run_parallel_v4(nm: str, D, seed_paths: list, secs: int, base_seed: int, tag: str):
    dp = os.path.join(WORK_DIR, f"{nm}_dist.txt")
    tio.write_dist_file(nm, dp)
    procs = []
    for i, sp in enumerate(seed_paths):
        op = os.path.join(WORK_DIR, f"{nm}_{tag}_w{i}.sched")
        jp = os.path.join(WORK_DIR, f"{nm}_{tag}_w{i}.json")
        cmd = [BIN_V4, dp, str(secs), str(base_seed + i), "10", op, jp, sp]
        procs.append((i, op, subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))

    best_tr = 10**18
    best_rows = None
    best_path = None
    results = []
    for i, op, p in procs:
        p.communicate()
        if os.path.exists(op):
            r = tio.read_sched_file(op)
            ok, vc, tr = sc1.check_valid_and_travel(D, r)
            results.append((i, ok, vc, tr))
            if ok and tr < best_tr:
                best_tr = tr
                best_rows = r
                best_path = op
    return best_tr, best_rows, best_path, results


def run_target(nm: str, bmap: dict, s1_secs=360, s2_secs=480, s3_secs=600, s3_thresh=1.5):
    t0 = time.time()
    n = bmap[nm]["n"]
    ub = bmap[nm]["target_ub"]
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    print(f"\n============================================================", flush=True)
    print(f"[{nm}] n={n} UB={ub} | Stage1={s1_secs}s(x6) Stage2={s2_secs}s(x6) Stage3={s3_secs}s(x6 if <=+{s3_thresh}%)", flush=True)
    print(f"============================================================", flush=True)

    # Build 6 diverse K_{3,3}+K_6 seeds: ALL using the proven k_pre=3 (3+K6+3) odd-post construction!
    seed_paths = []
    configs = [(3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5)]
    for idx, (kp, rot) in enumerate(configs):
        rows = build_seed(D, n, kp, rot_tour=rot)
        sp = os.path.join(WORK_DIR, f"{nm}_init_{idx}.sched")
        tio.write_sched_file(rows, sp)
        seed_paths.append(sp)

    # Stage 1
    b_tr, b_rows, b_path, res1 = run_parallel_v4(nm, D, seed_paths, s1_secs, 31000, "s1")
    gap1 = 100.0 * (b_tr - ub) / ub
    print(f"  [{nm} S1 {s1_secs}s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {gap1:+.2f}%) | all={[x[3] for x in res1 if x[1]]}", flush=True)
    if b_rows is not None and b_tr < ub:
        dual_verify_and_bank(nm, b_rows, b_tr, ub)

    # Stage 2 (6 continuations from best Stage 1)
    if b_path is not None:
        cont_paths = [b_path] * 6
        b2_tr, b2_rows, b2_path, res2 = run_parallel_v4(nm, D, cont_paths, s2_secs, 32000, "s2")
        if b2_rows is not None and b2_tr < b_tr:
            b_tr, b_rows, b_path = b2_tr, b2_rows, b2_path
        gap2 = 100.0 * (b_tr - ub) / ub
        print(f"  [{nm} S2 {s2_secs}s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {gap2:+.2f}%) | all={[x[3] for x in res2 if x[1]]}", flush=True)
        if b_rows is not None and b_tr < ub:
            dual_verify_and_bank(nm, b_rows, b_tr, ub)

    # Stage 3 (if close and not yet won, or to push deeper!)
    gap_now = 100.0 * (b_tr - ub) / ub
    if b_path is not None and b_tr >= ub and gap_now <= s3_thresh:
        cont_paths = [b_path] * 6
        b3_tr, b3_rows, b3_path, res3 = run_parallel_v4(nm, D, cont_paths, s3_secs, 33000, "s3")
        if b3_rows is not None and b3_tr < b_tr:
            b_tr, b_rows, b_path = b3_tr, b3_rows, b3_path
        gap3 = 100.0 * (b_tr - ub) / ub
        print(f"  [{nm} S3 {s3_secs}s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {gap3:+.2f}%) | all={[x[3] for x in res3 if x[1]]}", flush=True)
        if b_rows is not None and b_tr < ub:
            dual_verify_and_bank(nm, b_rows, b_tr, ub)

    # Save best checkpoint
    if b_rows is not None:
        os.makedirs(SAVED_DIR, exist_ok=True)
        ckpt = os.path.join(SAVED_DIR, f"{nm}_{b_tr}.sched")
        tio.write_sched_file(b_rows, ckpt)
        print(f"  [{nm}] DONE in {(time.time()-t0)/60:.1f}m | final={b_tr} ({100*(b_tr-ub)/ub:+.2f}%) | saved={ckpt}", flush=True)
    return b_tr


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    bmap = tio.load_board_map()
    # CIRC24 already won in Stage 1 (2,936 vs UB 2,958, -22 pts)! Run LINE24 & INCR24 now!
    run_target("LINE24", bmap, s1_secs=360, s2_secs=480, s3_secs=600, s3_thresh=2.0)
    run_target("INCR24", bmap, s1_secs=360, s2_secs=480, s3_secs=600, s3_thresh=2.0)
    # Clean up temp work dir
    shutil.rmtree(WORK_DIR, ignore_errors=True)
    print("\n=== BRANCH 1 STRIKE COMPLETE ===", flush=True)


if __name__ == "__main__":
    main()
