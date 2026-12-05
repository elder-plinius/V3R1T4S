"""
Junction-13 Branch 7 -> Branch 5 Combined Campaign (`scans/2026-11-28-ttp-charlie/run_branch7_then_5.py`):

Part 1 — Branch 7 (~1.8h max): Remaining Tier 1A Survivors
  1. `INCR32` (UB 142,592, saved 146,110 +2.47%): 4x continuation + 2x fresh pure sh=3 (1,500s + 180s CP-SAT).
  2. `LINE32` (UB 8,932, prev 9,116 +2.06%): 6x pure sh=3 (1,500s + 180s CP-SAT).
  3. `LINE18` (UB 1,666, saved 1,688 +1.32%): 4-cut Half-Season Beam-LNS (W=80k) + 600s 6x v4 + 90s k=7..8 CP-SAT.
  4. `LINE38` (UB 14,756, prev 15,186 +2.91%): 6x pure sh=3 (1,500s + 180s CP-SAT).

Part 2 — Branch 5 (~1.8h max): Optimal-Apex `Staggered P_3` on Tier 1C `n = 6m + 4` Untouched Rows
  - Pre-screens all 9 Tier 1C `n = 6m + 4` rows (`LINE28, INCR40, LINE40, INCR34, INCR28, LINE34, CIRC28, CIRC34, CIRC40`)
    across all `n` `apex_pos` choices at `t = 0s`, selects the top 5 closest by `%` gap, and runs our Branch 3a
    winning recipe (`top-6 optimal-apex P_3` + Global SwapHomes -> 1,100s 6x ttsa_v4 + 150s CP-SAT) on each!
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
import run_ttp_stage as rts  # noqa: E402
import staggered_p3 as sp3  # noqa: E402
import run_strike5 as rs5  # noqa: E402
import run_branch3a as r3a  # noqa: E402

BEAM_LNS = os.path.join(CHARLIE_DIR, "beam_1d_lns")
SAVED_S6 = os.path.join(tio.WORK_DIR, "saved_strike6")
SAVED_4C = os.path.join(tio.WORK_DIR, "saved_branch4c")
SAVED_B7 = os.path.join(tio.WORK_DIR, "saved_branch7")
OUT_B7 = os.path.join(tio.LOGS_DIR, "branch7.jsonl")
OUT_B5 = os.path.join(tio.LOGS_DIR, "branch5.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rev_sched(rows):
    return [list(reversed(r)) for r in rows]


def bank_or_save(name: str, rows, final_tr: int, ub: int, save_dir: str):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_b75_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(save_dir, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(save_dir, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_b7_sh3(name: str, binfo: dict, ckpt_path: str, base_seed: int, ttsa_secs: float = 1500.0, cp_secs: float = 180.0):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_b7_{name}.dist")
    tio.write_dist_file(name, dp)

    in_paths = []
    tmp_in = []
    if ckpt_path and os.path.exists(ckpt_path):
        in_paths = [ckpt_path, ckpt_path, ckpt_path, ckpt_path]
        for fi in range(2):
            sw_r = rts.build_fresh_sweep_seed(name, D, n, 1)
            fp = os.path.join(tio.WORK_DIR, f"_b7_{name}_fr{fi}.sched")
            tio.write_sched_file(sw_r, fp)
            in_paths.append(fp)
            tmp_in.append(fp)
        mode_lbl = "4x ckpt + 2x fresh sh=3"
    else:
        for fi in range(6):
            sw_r = rts.build_fresh_sweep_seed(name, D, n, 1)
            fp = os.path.join(tio.WORK_DIR, f"_b7_{name}_fr{fi}.sched")
            tio.write_sched_file(sw_r, fp)
            in_paths.append(fp)
            tmp_in.append(fp)
        mode_lbl = "6x fresh sh=3"

    print(f"[{now_s()}] === BRANCH 7 [{name} n={n} UB={ub}]: {mode_lbl} ({ttsa_secs:.0f}s) + {cp_secs:.0f}s CP-SAT ===", flush=True)
    res = rs5.run_v4_batch(dp, name, "B7", in_paths, [10, 11, 10, 11, 10, 11], secs=ttsa_secs, base_seed=base_seed)
    for fp in tmp_in:
        if os.path.exists(fp):
            os.remove(fp)
    if os.path.exists(dp):
        os.remove(dp)

    v4_best = res[0][0]["best"]
    print(f"[{now_s()}] [{name}] TTSA best={v4_best} ({v4_best - ub:+d}) all={[r[0]['best'] for r in res]} last_imp={res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s", flush=True)
    if v4_best < ub:
        final_rows, final_tr = res[0][1], v4_best
    else:
        p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, res[0][1], total_secs=cp_secs * 0.65, workers=6, seed=base_seed + 11)
        p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, res[1][1], total_secs=cp_secs * 0.35, workers=6, seed=base_seed + 22)
        final_rows, final_tr = (p2_r, p2_tr) if p2_tr < p1_tr else (p1_r, p1_tr)
        print(f"[{now_s()}] [{name}] CP-SAT: {v4_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    is_win, win_xml, ver = bank_or_save(name, final_rows, final_tr, ub, SAVED_B7)
    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch7", "name": name, "n": n, "target_ub": ub,
        "final": final_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "last_imp_sec": round(res[0][0]["last_imp_sec"], 1),
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml, "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [B7 {name}]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_b7_line18(binfo: dict, base_seed: int):
    t0 = time.time()
    name = "LINE18"
    n = binfo["n"]
    R = 2 * (n - 1)
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, "_b7_LINE18.dist")
    tio.write_dist_file(name, dp)

    ckpt = os.path.join(SAVED_4C, "LINE18_1688.sched")
    cur_rows = tio.read_sched_file(ckpt)
    cur_tr = pol.eval_sched_travel(D, cur_rows)
    print(f"[{now_s()}] === BRANCH 7 [LINE18 n=18 UB={ub}]: Beam-LNS (W=80k) + 600s 6x v4 from {cur_tr} ===", flush=True)

    passes = [
        ("fwd_half", False, R // 2,       0.28, 120.0),
        ("rev_half", True,  R // 2,       0.28, 120.0),
        ("fwd_40p",  False, (2 * R) // 5, 0.34, 120.0),
        ("rev_40p",  True,  (2 * R) // 5, 0.34, 120.0),
    ]
    all_leaves = [(cur_tr, cur_rows)]
    seen_sigs = {tuple(tuple(r) for r in cur_rows)}
    for pi, (lbl, do_rev, s_cut, ns, secs) in enumerate(passes):
        if cur_tr < ub:
            break
        src_rows = rev_sched(cur_rows) if do_rev else cur_rows
        in_p = os.path.join(tio.WORK_DIR, f"_b7_L18_in{pi}.sched")
        tio.write_sched_file(src_rows, in_p)
        pref = os.path.join(tio.WORK_DIR, f"_b7_L18_p{pi}")
        jp = os.path.join(tio.WORK_DIR, f"_b7_L18_p{pi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)
        subprocess.run(
            [BEAM_LNS, dp, "80000", "8", f"{ns:.3f}", str(base_seed + pi * 1009), f"{secs:.1f}", str(ub), pref, jp, in_p, str(s_cut)],
            check=True,
        )
        j = json.load(open(jp))
        print(f"[{now_s()}] [LINE18] {lbl}: beam_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
        for li in range(j["n_saved"]):
            lp = f"{pref}_{li}.sched"
            lr = tio.read_sched_file(lp)
            if do_rev:
                lr = rev_sched(lr)
            ltr = pol.eval_sched_travel(D, lr)
            sig = tuple(tuple(r) for r in lr)
            if sig not in seen_sigs:
                seen_sigs.add(sig)
                all_leaves.append((ltr, lr))
            if ltr < cur_tr:
                cur_tr, cur_rows = ltr, lr
            os.remove(lp)
        for p in (in_p, jp):
            if os.path.exists(p):
                os.remove(p)

    if cur_tr >= ub:
        all_leaves.sort(key=lambda z: z[0])
        top6 = all_leaves[:6]
        in_v4 = []
        for wi in range(6):
            ip = os.path.join(tio.WORK_DIR, f"_b7_L18_v4_{wi}.sched")
            tio.write_sched_file(top6[wi % len(top6)][1], ip)
            in_v4.append(ip)
        res = rs5.run_v4_batch(dp, name, "B7L18", in_v4, [10, 11, 10, 11, 10, 11], secs=600.0, base_seed=base_seed + 9000)
        for ip in in_v4:
            if os.path.exists(ip):
                os.remove(ip)
        v4_tr = res[0][0]["best"]
        print(f"[{now_s()}] [LINE18] 6-leaf v4 (600s) best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res]}", flush=True)
        if v4_tr < cur_tr:
            cur_tr, cur_rows = v4_tr, res[0][1]
        if cur_tr >= ub:
            p_r, p_tr = rs5.polish_heavy_1b(D, cur_rows, total_secs=90.0, seed=base_seed + 999)
            print(f"[{now_s()}] [LINE18] Heavy k=7..8 CP-SAT: {cur_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
            if p_tr < cur_tr:
                cur_tr, cur_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, cur_rows, cur_tr, ub, SAVED_B7)
    gap = cur_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch7", "name": name, "n": n, "target_ub": ub,
        "final": cur_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml, "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [B7 LINE18]: {cur_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch7_then_5")

    # =========================================================================
    # PART 1: BRANCH 7 (Tier 1A Survivors)
    # =========================================================================
    print(f"[{now_s()}] #################### BRANCH 7: TIER 1A SURVIVORS ####################", flush=True)
    b7_wins = 0
    b7_recs = [
        run_b7_sh3("INCR32", bmap["INCR32"], os.path.join(SAVED_S6, "INCR32_146110.sched"), 701001),
        run_b7_sh3("LINE32", bmap["LINE32"], "", 702001),
        run_b7_line18(bmap["LINE18"], 703001),
        run_b7_sh3("LINE38", bmap["LINE38"], "", 704001),
    ]
    for rec in b7_recs:
        if rec["win"]:
            b7_wins += 1
        with open(OUT_B7, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    print(f"[{now_s()}] === BRANCH 7 COMPLETE: {b7_wins}/4 NEW WORLD RECORDS ===\n", flush=True)

    # =========================================================================
    # PART 2: RETURN TO JUNCTION-13 -> BRANCH 5 (Tier 1C n=6m+4 Optimal-Apex P_3)
    # =========================================================================
    print(f"[{now_s()}] #################### BRANCH 5: TIER 1C n=6m+4 OPTIMAL-APEX P_3 ####################", flush=True)
    t1c_p3 = ["LINE28", "INCR40", "LINE40", "INCR34", "INCR28", "LINE34", "CIRC28", "CIRC34", "CIRC40"]
    ranked = []
    for nm in t1c_p3:
        n = bmap[nm]["n"]
        ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]
        best_t0 = 10**18
        best_ap = 0
        for ap in range(n):
            _, tr0, ok, _ = sp3.build_staggered_p3(D, n, apex_pos=ap, polish_swaphomes=False)
            if ok and tr0 < best_t0:
                best_t0 = tr0
                best_ap = ap
        gpct = 100.0 * (best_t0 - ub) / ub
        ranked.append((gpct, nm, best_t0, best_ap, ub))
    ranked.sort()
    print(f"[{now_s()}] [Branch 5 Pre-Screen] Ranked Tier 1C n=6m+4 by t=0s Optimal-Apex P_3 gap:", flush=True)
    for gpct, nm, bt0, bap, ub in ranked:
        print(f"    {nm:7s} t0={bt0:7d} (ap={bap:2d}) vs UB={ub:7d} ({gpct:+.2f}%)", flush=True)

    b5_wins = 0
    for idx, (gpct, nm, bt0, bap, ub) in enumerate(ranked[:5]):
        rec = r3a.run_3a_one(nm, bmap[nm], base_seed=510001 + idx * 10007, ttsa_secs=1100.0, cp_secs=150.0)
        rec["tag"] = "branch5"
        if rec["win"]:
            b5_wins += 1
        with open(OUT_B5, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    el_h = (time.time() - t0) / 3600.0
    tio.log_pid("done", stage="branch7_then_5", b7_wins=b7_wins, b5_wins=b5_wins, elapsed_hours=round(el_h, 2))
    print(f"\n[{now_s()}] === BRANCH 7 + BRANCH 5 COMPLETE ({el_h:.2f}h): {b7_wins} (B7) + {b5_wins} (B5) = {b7_wins + b5_wins} NEW WRs ===", flush=True)


if __name__ == "__main__":
    main()
