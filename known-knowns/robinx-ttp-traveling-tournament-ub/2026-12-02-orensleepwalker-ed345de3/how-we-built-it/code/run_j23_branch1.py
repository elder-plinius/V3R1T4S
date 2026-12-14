"""
Junction-23 Branch 1 Strike: Exact Min-Cost `3`-Partition Constellation `P_3` + Multi-Stage `ttsa_v4`
Targets: `GAL28` (Tier 2, UB 74,985), `NFL28` (Tier 2, UB 592,321), `GAL22` (Tier 2, UB 33,754).

Each target:
  - Generates top-6 exact CP-SAT min-cost 3-city constellation P_3 seeds (v == 0, SwapHomes polished)
  - Stage 1 (6 parallel diverse constellation seeds)
  - Stage 2 (6 parallel continuations from best Stage 1 checkpoint)
  - Stage 3 (6 parallel continuations if within +1.5% of UB and not yet won)
Auto dual-verifies any WR with `tio.verify_solution_xml` (ttp_check + RobinX + novelty check).
"""
import os
import sys
import time
import shutil
import subprocess

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import constellation_p3 as cp3  # noqa: E402

BIN_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
WINS_DIR = os.path.join(CHARLIE_DIR, "wins")
SAVED_DIR = os.path.join(CHARLIE_DIR, "work", "saved_j23_b1")
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j23_b1_run")


def dual_verify_and_bank(nm: str, rows, tr: int, ub: int):
    os.makedirs(WINS_DIR, exist_ok=True)
    xml_out = os.path.join(WINS_DIR, f"WIN_{nm}_{tr}.xml")
    tio.sched_to_robinx_xml(nm, rows, xml_out, contributor="Charlie-J23-B1-ConstP3")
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

    top6, dt = cp3.find_best_constellations(D, n, top_n=6, polish=True)
    print(f"  [{nm} t=0s] top-6 constellation seeds ({dt:.1f}s): {[x[0] for x in top6]} (best={100*(top6[0][0]-ub)/ub:+.2f}%)", flush=True)

    seed_paths = []
    for idx, (tr0, ok0, vc0, ap, cl, rows) in enumerate(top6):
        sp = os.path.join(WORK_DIR, f"{nm}_init_{idx}.sched")
        tio.write_sched_file(rows, sp)
        seed_paths.append(sp)

    # Stage 1
    b_tr, b_rows, b_path, res1 = run_parallel_v4(nm, D, seed_paths, s1_secs, 41000, "s1")
    gap1 = 100.0 * (b_tr - ub) / ub
    print(f"  [{nm} S1 {s1_secs}s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {gap1:+.2f}%) | all={[x[3] for x in res1 if x[1]]}", flush=True)
    if b_rows is not None and b_tr < ub:
        dual_verify_and_bank(nm, b_rows, b_tr, ub)

    # Stage 2
    if b_path is not None:
        cont_paths = [b_path] * 6
        b2_tr, b2_rows, b2_path, res2 = run_parallel_v4(nm, D, cont_paths, s2_secs, 42000, "s2")
        if b2_rows is not None and b2_tr < b_tr:
            b_tr, b_rows, b_path = b2_tr, b2_rows, b2_path
        gap2 = 100.0 * (b_tr - ub) / ub
        print(f"  [{nm} S2 {s2_secs}s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {gap2:+.2f}%) | all={[x[3] for x in res2 if x[1]]}", flush=True)
        if b_rows is not None and b_tr < ub:
            dual_verify_and_bank(nm, b_rows, b_tr, ub)

    # Stage 3 (if close and not yet won)
    gap_now = 100.0 * (b_tr - ub) / ub
    if b_path is not None and b_tr >= ub and gap_now <= s3_thresh:
        cont_paths = [b_path] * 6
        b3_tr, b3_rows, b3_path, res3 = run_parallel_v4(nm, D, cont_paths, s3_secs, 43000, "s3")
        if b3_rows is not None and b3_tr < b_tr:
            b_tr, b_rows, b_path = b3_tr, b3_rows, b3_path
        gap3 = 100.0 * (b_tr - ub) / ub
        print(f"  [{nm} S3 {s3_secs}s] best={b_tr} vs UB={ub} ({b_tr-ub:+d}, {gap3:+.2f}%) | all={[x[3] for x in res3 if x[1]]}", flush=True)
        if b_rows is not None and b_tr < ub:
            dual_verify_and_bank(nm, b_rows, b_tr, ub)

    if b_rows is not None:
        os.makedirs(SAVED_DIR, exist_ok=True)
        ckpt = os.path.join(SAVED_DIR, f"{nm}_{b_tr}.sched")
        tio.write_sched_file(b_rows, ckpt)
        print(f"  [{nm}] DONE in {(time.time()-t0)/60:.1f}m | final={b_tr} ({100*(b_tr-ub)/ub:+.2f}%) | saved={ckpt}", flush=True)
    return b_tr


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    bmap = tio.load_board_map()
    run_target("GAL28", bmap, s1_secs=360, s2_secs=480, s3_secs=600, s3_thresh=1.5)
    run_target("NFL28", bmap, s1_secs=360, s2_secs=480, s3_secs=600, s3_thresh=1.5)
    run_target("GAL22", bmap, s1_secs=300, s2_secs=420, s3_secs=480, s3_thresh=1.5)
    shutil.rmtree(WORK_DIR, ignore_errors=True)
    print("\n=== J23 BRANCH 1 STRIKE COMPLETE ===", flush=True)


if __name__ == "__main__":
    main()
