"""
Junction-13 Branch 4a (`scans/2026-11-28-ttp-charlie/run_branch4a.py`):
Tests `B1-v2.1` (`beam_1d_v21`: per-team local edge-scaled noise `noise * 0.5 * (StepT[u] + StepT[v])`)
on the 3 skewed-scale INCR targets (`INCR18 +56`, `INCR12 +32`, `INCR16 +222`) (~45 min max).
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

BEAM_V21 = os.path.join(CHARLIE_DIR, "beam_1d_v21")
SAVED_4A = os.path.join(tio.WORK_DIR, "saved_branch4a")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch4a.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_4a_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_4A, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_4A, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_one(name: str, binfo: dict, beam_w: int, branch_k: int, noises: list, batch_secs: float, v4_secs: float, cp_secs: float, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_4a_{name}.dist")
    tio.write_dist_file(name, dp)

    print(
        f"[{now_s()}] === BRANCH 4a [{name} n={n} UB={ub}]: {len(noises)}x W={beam_w} B1-v2.1 local-noise={noises} ({batch_secs:.0f}s ea) ===",
        flush=True,
    )
    all_leaves = []
    seen_sigs = set()
    best_tr = 10**18
    best_rows = None
    batch_stats = []

    for bi, ns in enumerate(noises):
        pref = os.path.join(tio.WORK_DIR, f"_4a_{name}_b{bi}")
        jp = os.path.join(tio.WORK_DIR, f"_4a_{name}_b{bi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)
        subprocess.run(
            [BEAM_V21, dp, str(beam_w), str(branch_k), f"{ns:.3f}", str(base_seed + bi * 1009), f"{batch_secs:.1f}", str(ub), pref, jp],
            check=True,
        )
        j = json.load(open(jp))
        batch_stats.append((ns, j["best"], j["completed_runs"], j["total_runs"]))
        print(
            f"[{now_s()}] [{name}] batch {bi} (local_noise={ns}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}",
            flush=True,
        )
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
            ip = os.path.join(tio.WORK_DIR, f"_4a_{name}_in{wi}.sched")
            tio.write_sched_file(top6[wi % len(top6)][1], ip)
            in_v4.append(ip)
        res_v4 = rs5.run_v4_batch(dp, name, "4A", in_v4, [10, 11, 10, 11, 10, 11], secs=v4_secs, base_seed=base_seed + 9000)
        for ip in in_v4:
            if os.path.exists(ip):
                os.remove(ip)
        v4_tr = res_v4[0][0]["best"]
        print(f"[{now_s()}] [{name}] 6-leaf ttsa_v4 ({v4_secs:.0f}s) best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res_v4]}", flush=True)
        best_tr, best_rows = v4_tr, res_v4[0][1]
        if best_tr >= ub and cp_secs > 0:
            p_r, p_tr = rs5.polish_heavy_1b(D, best_rows, total_secs=cp_secs, seed=base_seed + 999)
            print(f"[{now_s()}] [{name}] Heavy k=7..8 CP-SAT ({cp_secs:.0f}s): {v4_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
            if p_tr < best_tr:
                best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4a",
        "name": name,
        "n": n,
        "target_ub": ub,
        "batch_stats": batch_stats,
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
    print(f"[{now_s()}] === RESULT [4a {name}]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch4a", targets=["INCR18", "INCR12", "INCR16"])
    wins = 0
    specs = [
        ("INCR18", 40000, 6, [0.20, 0.30, 0.40, 0.50], 240.0, 300.0, 90.0, 410001),
        ("INCR12", 40000, 8, [0.25, 0.38, 0.52],       180.0, 240.0, 60.0, 420001),
        ("INCR16", 35000, 6, [0.25, 0.38, 0.52],       180.0, 240.0, 60.0, 430001),
    ]
    for nm, bw, bk, ns, bsec, v4s, cps, sd in specs:
        rec = run_one(nm, bmap[nm], bw, bk, ns, bsec, v4s, cps, sd)
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="branch4a", wins=wins, count=len(specs), elapsed_mins=round(el_m, 1))
    print(f"[{now_s()}] === BRANCH 4a COMPLETE ({el_m:.1f}m): {wins}/{len(specs)} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
