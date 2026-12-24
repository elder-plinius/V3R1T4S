"""
Junction-13 Branch 4b (`scans/2026-11-28-ttp-charlie/run_branch4b.py`, ~42 min max):
Tests `B1-v2.2` (`beam_1d_v22`: early SE1 double-rematch lookahead at rem_after <= 10 + rem_after==3 prune +
8000 endgame node_cap + W=65k focused on proven local_noise=[0.24, 0.28, 0.32]):
  1. INCR18 (`UB 14,856`, saved `14,886` +30 pts!):
     - Step 1 (600s): Direct 6x ttsa_v4 continuation from `14,886` + `14,912` (early-exit on < 14,856!).
     - Step 2 (if needed): 3x W=65,000 B1-v2.2 at local_noise=[0.24, 0.28, 0.32] (300s ea) -> 420s 6x v4 + 90s CP-SAT.
  2. INCR24 (`Tier 1C`, `n=24`, `UB 44,884`, `8.23%` gap, completely untouched by B1!):
     - 3x W=20,000 B1-v2.2 at local_noise=[0.24, 0.28, 0.32] (240s ea) -> 300s 6x v4 + 60s CP-SAT.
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
import run_strike5 as rs5  # noqa: E402

BEAM_V22 = os.path.join(CHARLIE_DIR, "beam_1d_v22")
SAVED_4A = os.path.join(tio.WORK_DIR, "saved_branch4a")
SAVED_B4 = os.path.join(tio.WORK_DIR, "saved_branch4")
SAVED_4B = os.path.join(tio.WORK_DIR, "saved_branch4b")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch4b.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_4b_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_4B, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_4B, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_incr18_4b(binfo: dict, base_seed: int):
    t0 = time.time()
    name = "INCR18"
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, "_4b_INCR18.dist")
    tio.write_dist_file(name, dp)

    c1 = os.path.join(SAVED_4A, "INCR18_14886.sched")
    c2 = os.path.join(SAVED_B4, "INCR18_14912.sched")
    print(f"[{now_s()}] === BRANCH 4b Step 1 [INCR18 UB={ub}]: Direct 600s 6x ttsa_v4 continuation from 14,886 / 14,912 ===", flush=True)
    res1 = rs5.run_v4_batch(dp, name, "4B1", [c1, c1, c1, c1, c2, c2], [10, 11, 10, 11, 10, 11], secs=600.0, base_seed=base_seed)
    best_tr = res1[0][0]["best"]
    best_rows = res1[0][1]
    print(f"[{now_s()}] [INCR18] Step 1 v4 (600s) best={best_tr} ({best_tr - ub:+d}) all={[r[0]['best'] for r in res1]} last_imp={res1[0][0]['last_imp_sec']:.0f}s/600s", flush=True)

    if best_tr >= ub:
        noises = [0.24, 0.28, 0.32]
        print(f"[{now_s()}] === BRANCH 4b Step 2 [INCR18]: 3x W=65000 B1-v2.2 local_noise={noises} (300s ea) -> 420s v4 + 90s CP-SAT ===", flush=True)
        all_leaves = []
        seen_sigs = set()
        for bi, ns in enumerate(noises):
            pref = os.path.join(tio.WORK_DIR, f"_4b_INCR18_b{bi}")
            jp = os.path.join(tio.WORK_DIR, f"_4b_INCR18_b{bi}.json")
            for old_f in glob.glob(f"{pref}_*.sched"):
                os.remove(old_f)
            subprocess.run(
                [BEAM_V22, dp, "65000", "6", f"{ns:.3f}", str(base_seed + 2000 + bi * 1009), "300.0", str(ub), pref, jp],
                check=True,
            )
            j = json.load(open(jp))
            print(f"[{now_s()}] [INCR18] 4b batch {bi} (local_noise={ns}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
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
                ip = os.path.join(tio.WORK_DIR, f"_4b_INCR18_in{wi}.sched")
                tio.write_sched_file(top6[wi % len(top6)][1], ip)
                in_v4.append(ip)
            res2 = rs5.run_v4_batch(dp, name, "4B2", in_v4, [10, 11, 10, 11, 10, 11], secs=420.0, base_seed=base_seed + 9000)
            for ip in in_v4:
                if os.path.exists(ip):
                    os.remove(ip)
            v4_tr = res2[0][0]["best"]
            print(f"[{now_s()}] [INCR18] Step 2 6-leaf v4 (420s) best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res2]}", flush=True)
            if v4_tr < best_tr:
                best_tr, best_rows = v4_tr, res2[0][1]
            if best_tr >= ub:
                p_r, p_tr = rs5.polish_heavy_1b(D, best_rows, total_secs=90.0, seed=base_seed + 999)
                print(f"[{now_s()}] [INCR18] Heavy k=7..8 CP-SAT (90s): {best_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
                if p_tr < best_tr:
                    best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4b", "name": name, "n": n, "target_ub": ub,
        "final": best_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1), "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [4b INCR18]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_incr24_4b(binfo: dict, base_seed: int):
    t0 = time.time()
    name = "INCR24"
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, "_4b_INCR24.dist")
    tio.write_dist_file(name, dp)

    noises = [0.24, 0.28, 0.32]
    print(f"[{now_s()}] === BRANCH 4b [INCR24 n=24 UB={ub}]: 3x W=20000 B1-v2.2 local_noise={noises} (240s ea) -> 300s v4 + 60s CP-SAT ===", flush=True)
    all_leaves = []
    seen_sigs = set()
    best_tr = 10**18
    best_rows = None

    for bi, ns in enumerate(noises):
        pref = os.path.join(tio.WORK_DIR, f"_4b_INCR24_b{bi}")
        jp = os.path.join(tio.WORK_DIR, f"_4b_INCR24_b{bi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)
        subprocess.run(
            [BEAM_V22, dp, "20000", "6", f"{ns:.3f}", str(base_seed + bi * 1009), "240.0", str(ub), pref, jp],
            check=True,
        )
        j = json.load(open(jp))
        print(f"[{now_s()}] [INCR24] batch {bi} (local_noise={ns}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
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
            ip = os.path.join(tio.WORK_DIR, f"_4b_INCR24_in{wi}.sched")
            tio.write_sched_file(top6[wi % len(top6)][1], ip)
            in_v4.append(ip)
        res = rs5.run_v4_batch(dp, name, "4B24", in_v4, [10, 11, 10, 11, 10, 11], secs=300.0, base_seed=base_seed + 9000)
        for ip in in_v4:
            if os.path.exists(ip):
                os.remove(ip)
        best_tr, best_rows = res[0][0]["best"], res[0][1]
        print(f"[{now_s()}] [INCR24] 6-leaf v4 (300s) best={best_tr} ({best_tr - ub:+d}) all={[r[0]['best'] for r in res]}", flush=True)
        if best_tr >= ub:
            p_r, p_tr = rs5.polish_heavy_1b(D, best_rows, total_secs=60.0, seed=base_seed + 999)
            print(f"[{now_s()}] [INCR24] CP-SAT (60s): {best_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
            if p_tr < best_tr:
                best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    if best_rows is None:
        return {"tag": "branch4b", "name": name, "n": n, "target_ub": ub, "final": -1, "win": False, "delta": 999999, "delta_pct": 999.0, "wall_secs": round(time.time() - t0, 1)}

    is_win, win_xml, ver = bank_or_save(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4b", "name": name, "n": n, "target_ub": ub,
        "final": best_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1), "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [4b INCR24]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch4b", targets=["INCR18", "INCR24"])
    wins = 0
    for rec in [
        run_incr18_4b(bmap["INCR18"], base_seed=450001),
        run_incr24_4b(bmap["INCR24"], base_seed=460001),
    ]:
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="branch4b", wins=wins, count=2, elapsed_mins=round(el_m, 1))
    print(f"[{now_s()}] === BRANCH 4b COMPLETE ({el_m:.1f}m): {wins}/2 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
