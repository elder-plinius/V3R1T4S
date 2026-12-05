"""
Junction-13 Branch 4c (`scans/2026-11-28-ttp-charlie/run_branch4c.py`, ~44 min max, inside 2.5h cap):
Applies Branch 4b's winning `B1-v2.2` (81% completion rate via early SE1 lookahead) + low-noise `[0.24..0.34]`
+ 600s `v4` continuation combo to:
  1. `LINE18` (`Tier 1A`, n=18, UB=1,666, prev=1,692 +1.56% — never got low-noise or B1-v2.2 or 600s v4!)
  2. `INCR22` (`Tier 1C`, n=22, UB=31,514, 6.58% gap — untouched by B1, right in B1-v2.2's n=18..22 sweet spot!)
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
SAVED_S6 = os.path.join(tio.WORK_DIR, "saved_strike6")
SAVED_4C = os.path.join(tio.WORK_DIR, "saved_branch4c")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch4c.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_4c_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_4C, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_4C, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_4c_one(name: str, binfo: dict, beam_w: int, noises: list, batch_secs: float, v4_secs: float, extra_ckpt: str, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_4c_{name}.dist")
    tio.write_dist_file(name, dp)

    print(f"[{now_s()}] === BRANCH 4c [{name} n={n} UB={ub}]: 3x W={beam_w} B1-v2.2 noises={noises} ({batch_secs:.0f}s ea) -> {v4_secs:.0f}s v4 ===", flush=True)
    all_leaves = []
    seen_sigs = set()
    best_tr = 10**18
    best_rows = None

    for bi, ns in enumerate(noises):
        pref = os.path.join(tio.WORK_DIR, f"_4c_{name}_b{bi}")
        jp = os.path.join(tio.WORK_DIR, f"_4c_{name}_b{bi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)
        subprocess.run(
            [BEAM_V22, dp, str(beam_w), "6", f"{ns:.3f}", str(base_seed + bi * 1009), f"{batch_secs:.1f}", str(ub), pref, jp],
            check=True,
        )
        j = json.load(open(jp))
        print(f"[{now_s()}] [{name}] batch {bi} (noise={ns}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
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
        top_n = 5 if (extra_ckpt and os.path.exists(extra_ckpt)) else 6
        top_leaves = all_leaves[:top_n]
        in_v4 = []
        tmp_in = []
        for wi in range(top_n):
            ip = os.path.join(tio.WORK_DIR, f"_4c_{name}_in{wi}.sched")
            tio.write_sched_file(top_leaves[wi % len(top_leaves)][1], ip)
            in_v4.append(ip)
            tmp_in.append(ip)
        if top_n == 5:
            in_v4.append(extra_ckpt)
        res = rs5.run_v4_batch(dp, name, "4C", in_v4, [10, 11, 10, 11, 10, 11], secs=v4_secs, base_seed=base_seed + 9000)
        for ip in tmp_in:
            if os.path.exists(ip):
                os.remove(ip)
        best_tr, best_rows = res[0][0]["best"], res[0][1]
        print(f"[{now_s()}] [{name}] 6-leaf v4 ({v4_secs:.0f}s) best={best_tr} ({best_tr - ub:+d}) all={[r[0]['best'] for r in res]} last_imp={res[0][0]['last_imp_sec']:.0f}s", flush=True)
        if best_tr >= ub:
            p_r, p_tr = rs5.polish_heavy_1b(D, best_rows, total_secs=60.0, seed=base_seed + 999)
            print(f"[{now_s()}] [{name}] Heavy k=7..8 CP-SAT (60s): {best_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
            if p_tr < best_tr:
                best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4c", "name": name, "n": n, "target_ub": ub,
        "final": best_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1), "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [4c {name}]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch4c", targets=["LINE18", "INCR22"])
    wins = 0
    l18_ck = os.path.join(SAVED_S6, "LINE18_1692.sched")
    for rec in [
        run_4c_one("LINE18", bmap["LINE18"], 60000, [0.24, 0.28, 0.34], 240.0, 600.0, l18_ck, 480001),
        run_4c_one("INCR22", bmap["INCR22"], 30000, [0.24, 0.28, 0.32], 240.0, 480.0, "",     490001),
    ]:
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="branch4c", wins=wins, count=2, elapsed_mins=round(el_m, 1))
    print(f"[{now_s()}] === BRANCH 4c COMPLETE ({el_m:.1f}m): {wins}/2 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
