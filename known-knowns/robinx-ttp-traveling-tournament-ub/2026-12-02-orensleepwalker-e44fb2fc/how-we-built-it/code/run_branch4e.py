"""
Junction-13 Branch 4e (`scans/2026-11-28-ttp-charlie/run_branch4e.py`, ~40 min max):
Going for a `7 / 7` CLEAN SWEEP of Tier 1B!
Targets the last 2 remaining Tier 1B rows (`n = 16 = 6(2) + 4`!):
  1. `LINE16` (n=16, R=30, UB=1,140)
  2. `INCR16` (n=16, R=30, UB=9,100)

Pipeline per target:
  - Seed Warm-up: Exact v==0 Staggered P_3 (`apex in {0, 8, 15}` x `flip_all`) + `150s` 6x ttsa_v4.
  - Cycle 1: 4 alternating Half-Season `Beam-LNS` passes (`W=75,000`, 100s ea) -> `240s` 6x ttsa_v4.
  - Cycle 2 (if Cycle 1 didn't win): Re-seed `Beam-LNS` from Cycle 1's best schedule -> 4 passes -> `240s` v4 + `90s` Heavy k=7..8 CP-SAT.
"""
import datetime
import glob
import json
import os
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import staggered_p3 as sp3  # noqa: E402
import run_strike5 as rs5  # noqa: E402

BEAM_LNS = os.path.join(CHARLIE_DIR, "beam_1d_lns")
SAVED_4A = os.path.join(tio.WORK_DIR, "saved_branch4a")
SAVED_4E = os.path.join(tio.WORK_DIR, "saved_branch4e")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch4e.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rev_sched(rows):
    return [list(reversed(r)) for r in rows]


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_4e_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_4E, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_4E, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_4e_target(name: str, binfo: dict, extra_ckpt: str, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    R = 2 * (n - 1)
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_4e_{name}.dist")
    tio.write_dist_file(name, dp)

    # --- WARM-UP: Exact v==0 Staggered P_3 (n=16=6*2+4) + 150s 6x ttsa_v4 ---
    print(f"[{now_s()}] === BRANCH 4e [{name} n={n} R={R} UB={ub}]: Staggered P_3 Warm-up (150s v4) ===", flush=True)
    p3_variants = [(0, False, False), (15, False, False), (8, False, False), (0, False, True), (15, False, True), (8, True, False)]
    in_w = []
    tmp_w = []
    for wi, (ap, rv, fl) in enumerate(p3_variants):
        if wi == 5 and extra_ckpt and os.path.exists(extra_ckpt):
            in_w.append(extra_ckpt)
            continue
        r_p3, tr_p3, ok, _ = sp3.build_staggered_p3(D, n, apex_pos=ap, rev_order=rv, flip_all=fl, polish_swaphomes=True)
        assert ok
        ip = os.path.join(tio.WORK_DIR, f"_4e_{name}_p3_{wi}.sched")
        tio.write_sched_file(r_p3, ip)
        in_w.append(ip)
        tmp_w.append(ip)

    res_w = rs5.run_v4_batch(dp, name, "4EW", in_w, [10, 11, 10, 11, 10, 11], secs=150.0, base_seed=base_seed)
    for ip in tmp_w:
        if os.path.exists(ip):
            os.remove(ip)
    cur_tr, cur_rows = res_w[0][0]["best"], res_w[0][1]
    start_tr = cur_tr
    print(f"[{now_s()}] [{name}] P_3+v4 warm-up best={cur_tr} ({cur_tr - ub:+d}) all={[r[0]['best'] for r in res_w]}", flush=True)

    # --- 2 ITERATED CYCLES of Half-Season Beam-LNS (W=75,000) -> 240s 6x v4 ---
    cycle_specs = [
        [("c1_fwd_half", False, R // 2,       0.32, 100.0),
         ("c1_rev_half", True,  R // 2,       0.32, 100.0),
         ("c1_fwd_3rd",  False, R // 3,       0.36, 110.0),
         ("c1_rev_40p",  True,  (2 * R) // 5, 0.36, 110.0)],
        [("c2_fwd_half", False, R // 2,       0.30, 100.0),
         ("c2_rev_half", True,  R // 2,       0.30, 100.0),
         ("c2_fwd_40p",  False, (2 * R) // 5, 0.38, 110.0),
         ("c2_rev_3rd",  True,  R // 3,       0.38, 110.0)],
    ]

    for ci, passes in enumerate(cycle_specs):
        if cur_tr < ub:
            break
        print(f"[{now_s()}] === [{name}] Beam-LNS Cycle {ci + 1} starting from {cur_tr} ({cur_tr - ub:+d}) ===", flush=True)
        all_leaves = []
        seen_sigs = set()

        for pi, (lbl, do_rev, s_cut, ns, secs) in enumerate(passes):
            if cur_tr < ub:
                break
            src_rows = rev_sched(cur_rows) if do_rev else cur_rows
            in_p = os.path.join(tio.WORK_DIR, f"_4e_{name}_c{ci}_in{pi}.sched")
            tio.write_sched_file(src_rows, in_p)
            pref = os.path.join(tio.WORK_DIR, f"_4e_{name}_c{ci}_p{pi}")
            jp = os.path.join(tio.WORK_DIR, f"_4e_{name}_c{ci}_p{pi}.json")
            for old_f in glob.glob(f"{pref}_*.sched"):
                os.remove(old_f)

            subprocess.run(
                [BEAM_LNS, dp, "75000", "8", f"{ns:.3f}", str(base_seed + (ci + 1) * 10000 + pi * 1009), f"{secs:.1f}", str(ub), pref, jp, in_p, str(s_cut)],
                check=True,
            )
            j = json.load(open(jp))
            print(
                f"[{now_s()}] [{name}] {lbl} (cut={s_cut}/{R}): beam_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}",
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
                    print(f"[{now_s()}] [{name}] *** Beam-LNS DIRECT IMPROVEMENT: {cur_tr} ({cur_tr - ub:+d}) ***", flush=True)
                os.remove(lp)
            for p in (in_p, jp):
                if os.path.exists(p):
                    os.remove(p)

        if cur_tr >= ub and all_leaves:
            all_leaves.sort(key=lambda z: z[0])
            top6 = all_leaves[:6]
            in_v4 = []
            for wi in range(6):
                ip = os.path.join(tio.WORK_DIR, f"_4e_{name}_c{ci}_v4in{wi}.sched")
                tio.write_sched_file(top6[wi % len(top6)][1], ip)
                in_v4.append(ip)
            res = rs5.run_v4_batch(dp, name, f"4EC{ci}", in_v4, [10, 11, 10, 11, 10, 11], secs=240.0, base_seed=base_seed + (ci + 1) * 50000)
            for ip in in_v4:
                if os.path.exists(ip):
                    os.remove(ip)
            v4_tr = res[0][0]["best"]
            print(f"[{now_s()}] [{name}] Cycle {ci + 1} -> v4 (240s): best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res]}", flush=True)
            if v4_tr < cur_tr:
                cur_tr, cur_rows = v4_tr, res[0][1]

    if cur_tr >= ub:
        p_r, p_tr = rs5.polish_heavy_1b(D, cur_rows, total_secs=90.0, seed=base_seed + 999)
        print(f"[{now_s()}] [{name}] Final Heavy k=7..8 CP-SAT (90s): {cur_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
        if p_tr < cur_tr:
            cur_tr, cur_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, cur_rows, cur_tr, ub)
    gap = cur_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4e", "name": name, "n": n, "target_ub": ub,
        "start_tr": start_tr, "final": cur_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1), "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [4e {name}]: {start_tr} -> {cur_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch4e", targets=["LINE16", "INCR16"])
    wins = 0
    for nm, ck, sd in [
        ("LINE16", "", 501001),
        ("INCR16", os.path.join(SAVED_4A, "INCR16_9352.sched"), 502001),
    ]:
        rec = run_4e_target(nm, bmap[nm], ck, sd)
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="branch4e", wins=wins, count=2, elapsed_mins=round(el_m, 1))
    print(f"[{now_s()}] === BRANCH 4e COMPLETE ({el_m:.1f}m): {wins}/2 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
