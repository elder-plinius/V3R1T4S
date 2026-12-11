"""
Junction-13 Branch 4 (~32 min):
  1. INCR18 (`n=18`, UB=14,856, prev=15,030 +1.17%):
     Untested low-noise sweet spot `[0.28, 0.34, 0.40, 0.44]` at wider `W = 40,000` (4 x 270s = 18m)
     -> top 6 distinct leaves -> 300s 6x ttsa_v4 + 120s Heavy k=7..8 CP-SAT.
  2. LINE14 (`n=14`, UB=794, saved=796 +2 pts):
     Warm-started Near-Full-League `k = 10..12` (71%-86% of league unlocked!) Full-Season CP-SAT
     directly from `saved_strike5/LINE14_796.sched` (6 x 90s = 9m), early-exiting on < 794.
"""
import datetime
import glob
import json
import os
import resource
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_strike5 as rs5  # noqa: E402

BEAM_V2 = os.path.join(CHARLIE_DIR, "beam_1d_v2")
SAVED_S5 = os.path.join(tio.WORK_DIR, "saved_strike5")
SAVED_B4 = os.path.join(tio.WORK_DIR, "saved_branch4")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch4.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_b4_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_B4, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_B4, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_incr18_lownoise(binfo: dict, base_seed: int):
    t0 = time.time()
    name = "INCR18"
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, "_b4_INCR18.dist")
    tio.write_dist_file(name, dp)

    noises = [0.28, 0.34, 0.40, 0.44]
    print(f"[{now_s()}] === BRANCH 4 [INCR18 n=18 UB={ub}]: 4x W=40000 B1-v2 noises={noises} (270s ea) -> 300s v4 + 120s CP-SAT ===", flush=True)
    all_leaves = []
    seen_sigs = set()
    best_tr = 10**18
    best_rows = None

    for bi, ns in enumerate(noises):
        pref = os.path.join(tio.WORK_DIR, f"_b4_INCR18_b{bi}")
        jp = os.path.join(tio.WORK_DIR, f"_b4_INCR18_b{bi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)
        subprocess.run(
            [BEAM_V2, dp, "40000", "6", f"{ns:.3f}", str(base_seed + bi * 1009), "270.0", str(ub), pref, jp],
            check=True,
        )
        j = json.load(open(jp))
        print(f"[{now_s()}] [INCR18] batch {bi} (noise={ns}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
        for li in range(j["n_saved"]):
            lp = f"{pref}_{li}.sched"
            lr = tio.read_sched_file(lp)
            sig = tuple(tuple(row) for row in lr)
            if sig not in seen_sigs:
                seen_sigs.add(sig)
                all_leaves.append((j["top_costs"][li], lr))
            os.remove(lp)
        if os.path.exists(jp):
            os.remove(jp)
        if j["best"] > 0 and j["best"] < ub:
            all_leaves.sort(key=lambda z: z[0])
            best_tr, best_rows = all_leaves[0]
            break

    if best_tr >= ub and all_leaves:
        all_leaves.sort(key=lambda z: z[0])
        top6 = all_leaves[:6]
        in_v4 = []
        for wi in range(6):
            ip = os.path.join(tio.WORK_DIR, f"_b4_INCR18_in{wi}.sched")
            tio.write_sched_file(top6[wi % len(top6)][1], ip)
            in_v4.append(ip)
        res_v4 = rs5.run_v4_batch(dp, name, "B4", in_v4, [10, 11, 10, 11, 10, 11], secs=300.0, base_seed=base_seed + 9000)
        for ip in in_v4:
            if os.path.exists(ip):
                os.remove(ip)
        v4_tr = res_v4[0][0]["best"]
        print(f"[{now_s()}] [INCR18] 6-leaf ttsa_v4 best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res_v4]}", flush=True)
        best_tr, best_rows = v4_tr, res_v4[0][1]
        if best_tr >= ub:
            p_r, p_tr = rs5.polish_heavy_1b(D, best_rows, total_secs=120.0, seed=base_seed + 999)
            print(f"[{now_s()}] [INCR18] Heavy k=7..8 CP-SAT: {v4_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
            if p_tr < best_tr:
                best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4_incr18",
        "name": name,
        "n": n,
        "target_ub": ub,
        "final": best_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [INCR18]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_line14_nearfull_cpsat(binfo: dict, base_seed: int):
    t0 = time.time()
    name = "LINE14"
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass

    ckpt = os.path.join(SAVED_S5, "LINE14_796.sched")
    cur_rows = tio.read_sched_file(ckpt)
    cur_rows, cur_tr = pol.solve_global_swaphomes(D, cur_rows, secs=3.0, workers=6)
    print(f"[{now_s()}] === BRANCH 4 [LINE14 n=14 UB={ub}]: Warm-Started k=10..12 Near-Full CP-SAT from {cur_tr} ===", flush=True)

    # 6 structured large-cluster unlocks: k=10 (left, right, middle), k=11 (left, right), k=12 (middle 12/14!)
    clusters = [
        ("k10_left",   list(range(0, 10)),   90.0),
        ("k10_right",  list(range(4, 14)),   90.0),
        ("k10_mid",    list(range(2, 12)),   90.0),
        ("k11_left",   list(range(0, 11)),   90.0),
        ("k11_right",  list(range(3, 14)),   90.0),
        ("k12_mid",    list(range(1, 13)),  100.0),
    ]
    for idx, (lbl, k_teams, secs) in enumerate(clusters):
        if cur_tr < ub:
            break
        cand_rows, cand_tr = pol.solve_k_teams_full_season(
            D, cur_rows, k_teams, secs=secs, workers=6, seed=base_seed + idx * 71
        )
        print(f"[{now_s()}] [LINE14] {lbl} ({len(k_teams)}/14 teams, {secs:.0f}s): {cur_tr} -> {cand_tr}", flush=True)
        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            cur_rows, cur_tr = pol.solve_global_swaphomes(D, cur_rows, secs=3.0, workers=6)

    is_win, win_xml, ver = bank_or_save(name, cur_rows, cur_tr, ub)
    gap = cur_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4_line14",
        "name": name,
        "n": n,
        "target_ub": ub,
        "final": cur_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [LINE14]: {cur_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch4", targets=["INCR18", "LINE14"])
    wins = 0
    for rec in [
        run_incr18_lownoise(bmap["INCR18"], base_seed=970001),
        run_line14_nearfull_cpsat(bmap["LINE14"], base_seed=980001),
    ]:
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="branch4", wins=wins, count=2, elapsed_mins=round(el_m, 1))
    print(f"[{now_s()}] === BRANCH 4 COMPLETE ({el_m:.1f}m): {wins}/2 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
