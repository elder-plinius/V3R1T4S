"""
Junction-23 Branch 4 Strike: `CON32` (ILB=1,344, UB=1,358) & `CON38` (ILB=1,900, UB=1,913)
(`scans/2026-11-28-ttp-charlie/run_j23_branch4_con.py`)

Pipeline per target (100% fresh starts, zero record XMLs read):
  - Stage 1 (420s x 6 cores): 3 fresh polygon sweeps (`cfg=0,1,2`) + 3 fresh random `init_mode=0` starts,
    running an ensemble of 4 `ttsa_con` (0.24->0.022 + 50% excess-trip/boundary targeting) + 2 `ttsa_v4`.
  - Catalyst 1 (45s): Exact Global `SwapHomes` CP-SAT (`all C(n,2) pairs`) + `k = 8` Excess-Team CP-SAT LNS.
  - Stage 2 (480s x 6 cores): 6 parallel continuations (`mode 10` & `mode 11` mix) from best Stage 1/Catalyst checkpoint.
  - Stage 3 (540s x 6 cores): Deep continuation if within +10 trips of UB (or to push a banked WR closer to ILB!).
  - Final Catalyst (45s): Global `SwapHomes` + `k = 8` Excess-Team CP-SAT LNS.
Auto dual-verifies every improving WR (`< UB`) via `tio.verify_solution_xml` (ttp_check + RobinX + novelty diff).
"""
import datetime
import json
import os
import shutil
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import con_cpsat_lns as clns  # noqa: E402

BIN_CON = os.path.join(CHARLIE_DIR, "ttsa_con")
BIN_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_DIR = os.path.join(CHARLIE_DIR, "work", "saved_j23_con")
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j23_con_run")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def dual_verify_and_bank(nm: str, rows, tr: int, ub: int, prev_banked: int):
    if tr >= prev_banked:
        return prev_banked
    os.makedirs(tio.WINS_DIR, exist_ok=True)
    xml_out = os.path.join(tio.WINS_DIR, f"WIN_{nm}_{tr}.xml")
    tio.sched_to_robinx_xml(nm, rows, xml_out, contributor="Charlie-J23-B4-CON")
    try:
        res = tio.verify_solution_xml(nm, xml_out)
        # Remove any worse previous XML for the same instance so only the sharpest WR stays in wins/
        if prev_banked < ub:
            old_xml = os.path.join(tio.WINS_DIR, f"WIN_{nm}_{prev_banked}.xml")
            if os.path.exists(old_xml) and old_xml != xml_out:
                os.remove(old_xml)
        print(
            f"[{now_s()}] *** NEW WORLD RECORD BANKED: {xml_out} ({tr} vs UB {ub}, {tr - ub:+d}) "
            f"| {res['ttp_check']} | {res['robinx']} | diff={res['diff_pct']}% ***",
            flush=True,
        )
        return tr
    except Exception as e:
        print(f"[{now_s()}] [DUAL-VERIFY FAILED {nm}] {e}", flush=True)
        if os.path.exists(xml_out):
            os.remove(xml_out)
        return prev_banked


def run_parallel_stage(nm: str, D, dp: str, specs: list, secs: int, base_seed: int, tag: str):
    """specs: list of (bpath, imode, in_sched_or_None)"""
    procs = []
    for wi, (bpath, imode, sp) in enumerate(specs):
        op = os.path.join(WORK_DIR, f"{nm}_{tag}_w{wi}.sched")
        jp = os.path.join(WORK_DIR, f"{nm}_{tag}_w{wi}.json")
        cmd = [bpath, dp, str(secs), str(base_seed + wi), str(imode), op, jp]
        if sp is not None:
            cmd.append(sp)
        procs.append((wi, op, jp, subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))

    best_tr, best_rows, best_path = 10**18, None, None
    all_trs = []
    for wi, op, jp, p in procs:
        p.communicate()
        if os.path.exists(op):
            r = tio.read_sched_file(op)
            ok, vc, tr = sc1.check_valid_and_travel(D, r)
            if ok:
                all_trs.append(tr)
                if tr < best_tr:
                    best_tr, best_rows, best_path = tr, r, op
    return best_tr, best_rows, best_path, all_trs


def run_cpsat_catalyst(nm: str, D, rows, cur_tr: int, secs: float, seed: int):
    r1, tr1 = clns.solve_con_global_swaphomes(rows, secs=6.0, workers=6)
    r2, tr2 = clns.run_con_lns_cycle(r1, total_secs=max(5.0, secs - 6.0), k_teams=8, win_slots=10, seed=seed)
    ok, vc, tr_chk = sc1.check_valid_and_travel(D, r2)
    if ok and tr_chk < cur_tr:
        return r2, tr_chk
    return rows, cur_tr


def run_con_target(nm: str, bmap: dict, s1_secs=420, s2_secs=480, s3_secs=540, base_seed=71000):
    t0 = time.time()
    n = bmap[nm]["n"]
    ub = bmap[nm]["target_ub"]
    ilb = bmap[nm]["ilb"]
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    dp = os.path.join(WORK_DIR, f"{nm}.dist")
    tio.write_dist_file(nm, dp)
    banked_best = ub  # strictly < ub wins!

    print(f"\n============================================================", flush=True)
    print(f"[{now_s()}] [{nm}] n={n} ILB={ilb} UB={ub} (gap={ub-ilb} excess trips)", flush=True)
    print(f"============================================================", flush=True)

    # Stage 1: 3 fresh polygon sweeps + 3 fresh random init_mode=0 (4 ttsa_con + 2 ttsa_v4)
    s1_specs = []
    for cfg_i, bpath in [(0, BIN_CON), (1, BIN_CON), (2, BIN_V4)]:
        r0 = rts.build_fresh_sweep_seed(nm, D, n, cfg_i)
        sp = os.path.join(WORK_DIR, f"{nm}_s1_in{cfg_i}.sched")
        tio.write_sched_file(r0, sp)
        s1_specs.append((bpath, 10, sp))
    for bpath in [BIN_CON, BIN_CON, BIN_V4]:
        s1_specs.append((bpath, 0, None))

    b_tr, b_rows, b_path, trs1 = run_parallel_stage(nm, D, dp, s1_specs, s1_secs, base_seed, "s1")
    print(f"[{now_s()}] [{nm} S1 {s1_secs}s] best={b_tr} (excess={b_tr-ilb:+d}, vs UB={b_tr-ub:+d}) | all={trs1}", flush=True)
    if b_rows is not None and b_tr < banked_best:
        banked_best = dual_verify_and_bank(nm, b_rows, b_tr, ub, banked_best)

    # Catalyst 1 (Global SwapHomes + CON CP-SAT LNS)
    if b_rows is not None and b_tr > ilb:
        c_rows, c_tr = run_cpsat_catalyst(nm, D, b_rows, b_tr, secs=40.0, seed=base_seed + 500)
        if c_tr < b_tr:
            print(f"[{now_s()}] [{nm} Cat1] CP-SAT improved {b_tr} -> {c_tr} (vs UB={c_tr-ub:+d})", flush=True)
            b_tr, b_rows = c_tr, c_rows
            b_path = os.path.join(WORK_DIR, f"{nm}_cat1.sched")
            tio.write_sched_file(b_rows, b_path)
            if b_tr < banked_best:
                banked_best = dual_verify_and_bank(nm, b_rows, b_tr, ub, banked_best)

    # Stage 2: 6 continuations from best Stage 1/Cat1 checkpoint (4 ttsa_con [10,11,10,11] + 2 ttsa_v4 [10,11])
    if b_path is not None and b_tr > ilb:
        s2_specs = [
            (BIN_CON, 10, b_path),
            (BIN_CON, 11, b_path),
            (BIN_CON, 10, b_path),
            (BIN_CON, 11, b_path),
            (BIN_V4,  10, b_path),
            (BIN_V4,  11, b_path),
        ]
        b2_tr, b2_rows, b2_path, trs2 = run_parallel_stage(nm, D, dp, s2_specs, s2_secs, base_seed + 1000, "s2")
        if b2_rows is not None and b2_tr < b_tr:
            b_tr, b_rows, b_path = b2_tr, b2_rows, b2_path
        print(f"[{now_s()}] [{nm} S2 {s2_secs}s] best={b_tr} (excess={b_tr-ilb:+d}, vs UB={b_tr-ub:+d}) | all={trs2}", flush=True)
        if b_rows is not None and b_tr < banked_best:
            banked_best = dual_verify_and_bank(nm, b_rows, b_tr, ub, banked_best)

    # Stage 3: Deep push if within +10 of UB (and > ilb)
    if b_path is not None and b_tr > ilb and (b_tr - ub) <= 10:
        s3_specs = [
            (BIN_CON, 10, b_path),
            (BIN_CON, 11, b_path),
            (BIN_CON, 10, b_path),
            (BIN_CON, 11, b_path),
            (BIN_V4,  10, b_path),
            (BIN_V4,  11, b_path),
        ]
        b3_tr, b3_rows, b3_path, trs3 = run_parallel_stage(nm, D, dp, s3_specs, s3_secs, base_seed + 2000, "s3")
        if b3_rows is not None and b3_tr < b_tr:
            b_tr, b_rows, b_path = b3_tr, b3_rows, b3_path
        print(f"[{now_s()}] [{nm} S3 {s3_secs}s] best={b_tr} (excess={b_tr-ilb:+d}, vs UB={b_tr-ub:+d}) | all={trs3}", flush=True)
        if b_rows is not None and b_tr < banked_best:
            banked_best = dual_verify_and_bank(nm, b_rows, b_tr, ub, banked_best)

    # Final Catalyst
    if b_rows is not None and b_tr > ilb:
        c_rows, c_tr = run_cpsat_catalyst(nm, D, b_rows, b_tr, secs=40.0, seed=base_seed + 900)
        if c_tr < b_tr:
            print(f"[{now_s()}] [{nm} CatFinal] CP-SAT improved {b_tr} -> {c_tr} (vs UB={c_tr-ub:+d})", flush=True)
            b_tr, b_rows = c_tr, c_rows
            if b_tr < banked_best:
                banked_best = dual_verify_and_bank(nm, b_rows, b_tr, ub, banked_best)

    if b_rows is not None:
        os.makedirs(SAVED_DIR, exist_ok=True)
        ckpt = os.path.join(SAVED_DIR, f"{nm}_{b_tr}.sched")
        tio.write_sched_file(b_rows, ckpt)
        print(f"[{now_s()}] [{nm}] DONE in {(time.time()-t0)/60:.1f}m | final={b_tr} (excess={b_tr-ilb:+d}, vs UB={b_tr-ub:+d}) | saved={ckpt}", flush=True)
    return b_tr


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    bmap = tio.load_board_map()
    run_con_target("CON32", bmap, s1_secs=420, s2_secs=480, s3_secs=540, base_seed=71000)
    run_con_target("CON38", bmap, s1_secs=420, s2_secs=480, s3_secs=540, base_seed=81000)
    shutil.rmtree(WORK_DIR, ignore_errors=True)
    print("\n=== J23 BRANCH 4 (CON32 & CON38) STRIKE COMPLETE ===", flush=True)


if __name__ == "__main__":
    main()
