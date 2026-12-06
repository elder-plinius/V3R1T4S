"""
Strike-6 (`scans/2026-11-28-ttp-charlie/run_strike6.py`):
  1. INCR32 (`n=32`, UB=142,592): 2-stage checkpoint continuation directly from `saved_strike5/INCR32_147112.sched`
     (4 workers continuing from 147,112 + 2 fresh pure sh=3 seeds, 1,350s + 210s CP-SAT, optional Stage C).
  2. LINE14 (`n=14`, UB=794, saved 796 +2 pts!): A1 direct 300s v4 + 120s k=7..8 CP-SAT, then A2 higher-noise
     `[0.48, 0.52, 0.56, 0.62]` 20-leaf B1-v2 + 300s v4 + 120s CP-SAT if needed.
  3. INCR12 (`n=12`, UB=3,008), LINE18 (`n=18`, UB=1,666), INCR18 (`n=18`, UB=14,856):
     Winning Plan A higher-noise `[0.46, 0.52, 0.58, 0.65]` 20-leaf B1-v2 -> 300s 6x ttsa_v4 + 120s k=7..8 CP-SAT.
"""
from concurrent.futures import ThreadPoolExecutor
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
import run_strike5 as rs5  # noqa: E402

BEAM_V2 = os.path.join(CHARLIE_DIR, "beam_1d_v2")
TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_S5 = os.path.join(tio.WORK_DIR, "saved_strike5")
SAVED_OV2 = os.path.join(tio.WORK_DIR, "saved_overnight_v2")
SAVED_S6 = os.path.join(tio.WORK_DIR, "saved_strike6")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "strike6.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_s6_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_S6, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_S6, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_incr32_finish(binfo: dict, base_seed: int):
    t0 = time.time()
    name = "INCR32"
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, "_s6_INCR32.dist")
    tio.write_dist_file(name, dp)

    ckpt_path = os.path.join(SAVED_S5, "INCR32_147112.sched")
    assert os.path.exists(ckpt_path), f"Missing {ckpt_path}"

    print(f"[{now_s()}] === STRIKE-6 [INCR32 n=32 UB={ub}]: Stage B Continuation from 147,112 (4x ckpt + 2x fresh sh=3, 1350s) ===", flush=True)
    b_in = [ckpt_path, ckpt_path, ckpt_path, ckpt_path]
    fresh_tmp = []
    for fi in range(2):
        sw_r = rts.build_fresh_sweep_seed(name, D, n, 1)
        fp = os.path.join(tio.WORK_DIR, f"_s6_INCR32_fresh{fi}.sched")
        tio.write_sched_file(sw_r, fp)
        b_in.append(fp)
        fresh_tmp.append(fp)

    b_res = rs5.run_v4_batch(dp, name, "S6B", b_in, [10, 11, 10, 11, 10, 11], secs=1350.0, base_seed=base_seed)
    for fp in fresh_tmp:
        if os.path.exists(fp):
            os.remove(fp)

    b_best = b_res[0][0]["best"]
    print(
        f"[{now_s()}] [INCR32] Stage B TTSA best={b_best} ({b_best - ub:+d}) all={[r[0]['best'] for r in b_res]} last_imp={b_res[0][0]['last_imp_sec']:.0f}s/1350s",
        flush=True,
    )
    p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, b_res[0][1], total_secs=140.0, workers=6, seed=base_seed + 11)
    p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, b_res[1][1], total_secs=70.0, workers=6, seed=base_seed + 22)
    pool = [(p1_tr, p1_r), (p2_tr, p2_r)] + [(r[0]["best"], r[1]) for r in b_res[2:]]
    pool.sort(key=lambda z: z[0])
    stage_b_tr = pool[0][0]
    final_tr, final_rows = pool[0]
    print(f"[{now_s()}] [INCR32] Stage B CP-SAT: {b_best} -> {stage_b_tr} ({stage_b_tr - ub:+d})", flush=True)

    # Stage C continuation if still not won AND still making real progress (< 145,500)
    if final_tr >= ub and final_tr < 145500:
        print(f"[{now_s()}] [INCR32] Starting Stage C Continuation (1350s + 210s CP-SAT) from {final_tr}...", flush=True)
        c_srcs = [pool[0][1], pool[0][1], pool[1][1], pool[1][1], pool[2][1], pool[0][1]]
        c_in = []
        for wi, sr in enumerate(c_srcs):
            ip = os.path.join(tio.WORK_DIR, f"_s6_INCR32_c{wi}.sched")
            tio.write_sched_file(sr, ip)
            c_in.append(ip)
        c_res = rs5.run_v4_batch(dp, name, "S6C", c_in, [10, 11, 10, 11, 11, 11], secs=1350.0, base_seed=base_seed + 500003)
        for ip in c_in:
            if os.path.exists(ip):
                os.remove(ip)
        c_best = c_res[0][0]["best"]
        print(
            f"[{now_s()}] [INCR32] Stage C TTSA best={c_best} ({c_best - ub:+d}) all={[r[0]['best'] for r in c_res]} last_imp={c_res[0][0]['last_imp_sec']:.0f}s/1350s",
            flush=True,
        )
        cand_all = [(r[0]["best"], r[1]) for r in c_res] + pool[:2]
        cand_all.sort(key=lambda z: z[0])
        f1_r, _, f1_tr = pol.polish_schedule_cpsat(name, cand_all[0][1], total_secs=140.0, workers=6, seed=base_seed + 33)
        f2_r, _, f2_tr = pol.polish_schedule_cpsat(name, cand_all[1][1], total_secs=70.0, workers=6, seed=base_seed + 44)
        final_pool = [(f1_tr, f1_r), (f2_tr, f2_r)] + cand_all
        final_pool.sort(key=lambda z: z[0])
        final_tr, final_rows = final_pool[0]
        print(f"[{now_s()}] [INCR32] Stage C CP-SAT: {c_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, final_rows, final_tr, ub)
    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "s6_incr32",
        "name": name,
        "n": n,
        "target_ub": ub,
        "stage_b": stage_b_tr,
        "final": final_tr,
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
    print(f"[{now_s()}] === RESULT [INCR32]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_b1_noisy_one(name: str, binfo: dict, beam_w: int, branch_k: int, noises: list, ckpt_paths: list, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_s6_{name}.dist")
    tio.write_dist_file(name, dp)

    best_tr = 10**18
    best_rows = None

    # Optional Step A1: direct polish on saved checkpoints (used for LINE14_796!)
    if ckpt_paths:
        print(f"[{now_s()}] === STRIKE-6 A1 [{name} n={n} UB={ub}]: Direct 300s 6x ttsa_v4 + 120s k=7..8 CP-SAT ===", flush=True)
        in_a1 = [ckpt_paths[i % len(ckpt_paths)] for i in range(6)]
        res_a1 = rs5.run_v4_batch(dp, name, "S6A1", in_a1, [10, 11, 10, 11, 10, 11], secs=300.0, base_seed=base_seed)
        a1_v4 = res_a1[0][0]["best"]
        print(f"[{now_s()}] [{name}] A1 ttsa_v4 best={a1_v4} ({a1_v4 - ub:+d}) all={[r[0]['best'] for r in res_a1]}", flush=True)
        best_tr, best_rows = a1_v4, res_a1[0][1]
        if best_tr >= ub:
            p_r, p_tr = rs5.polish_heavy_1b(D, best_rows, total_secs=120.0, seed=base_seed + 55)
            print(f"[{now_s()}] [{name}] A1 Heavy k=7..8 CP-SAT: {a1_v4} -> {p_tr} ({p_tr - ub:+d})", flush=True)
            if p_tr < best_tr:
                best_tr, best_rows = p_tr, p_r

    # Step A2: 4x higher-noise B1-v2 batches (20 diverse constructive leaves) -> top 6 distinct -> 300s v4 + 120s CP-SAT
    if best_tr >= ub:
        print(f"[{now_s()}] === STRIKE-6 A2 [{name} n={n} UB={ub}]: 4x W={beam_w} B1-v2 noises={noises} -> 300s v4 + 120s CP-SAT ===", flush=True)
        all_leaves = []
        seen_sigs = set()
        for bi, ns in enumerate(noises):
            pref = os.path.join(tio.WORK_DIR, f"_s6_A2_{name}_b{bi}")
            jp = os.path.join(tio.WORK_DIR, f"_s6_A2_{name}_b{bi}.json")
            for old_f in glob.glob(f"{pref}_*.sched"):
                os.remove(old_f)
            subprocess.run(
                [BEAM_V2, dp, str(beam_w), str(branch_k), f"{ns:.3f}", str(base_seed + 4000 + bi * 1009), "210.0", str(ub), pref, jp],
                check=True,
            )
            j = json.load(open(jp))
            print(f"[{now_s()}] [{name}] A2 batch {bi} (noise={ns}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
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
            in_a2 = []
            for wi in range(6):
                ip = os.path.join(tio.WORK_DIR, f"_s6_A2_{name}_in{wi}.sched")
                tio.write_sched_file(top6[wi % len(top6)][1], ip)
                in_a2.append(ip)
            res_a2 = rs5.run_v4_batch(dp, name, "S6A2", in_a2, [10, 11, 10, 11, 10, 11], secs=300.0, base_seed=base_seed + 9000)
            for ip in in_a2:
                if os.path.exists(ip):
                    os.remove(ip)
            a2_v4 = res_a2[0][0]["best"]
            print(f"[{now_s()}] [{name}] A2 6-leaf ttsa_v4 best={a2_v4} ({a2_v4 - ub:+d}) all={[r[0]['best'] for r in res_a2]}", flush=True)
            if a2_v4 < best_tr:
                best_tr, best_rows = a2_v4, res_a2[0][1]
            if best_tr >= ub:
                p_r, p_tr = rs5.polish_heavy_1b(D, res_a2[0][1], total_secs=120.0, seed=base_seed + 999)
                print(f"[{now_s()}] [{name}] A2 Heavy k=7..8 CP-SAT: {a2_v4} -> {p_tr} ({p_tr - ub:+d})", flush=True)
                if p_tr < best_tr:
                    best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "s6_b1_noisy",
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
    print(f"[{now_s()}] === RESULT [{name}]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="strike6", targets=["INCR32", "LINE14", "INCR12", "LINE18", "INCR18"])
    wins = 0

    def record(rec):
        nonlocal wins
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    # 1. FIRST: INCR32 continuation from 147,112
    record(run_incr32_finish(bmap["INCR32"], base_seed=910001))

    # 2. THEN: LINE14 (+2), INCR12, LINE18, INCR18 with winning higher-noise Plan A B1-v2 recipe
    l14_ckpts = [
        p for p in [
            os.path.join(SAVED_S5, "LINE14_796.sched"),
            os.path.join(SAVED_OV2, "LINE14_798.sched"),
        ] if os.path.exists(p)
    ]
    specs = [
        ("LINE14", 30000, 8, [0.48, 0.52, 0.56, 0.62], l14_ckpts, 920001),
        ("INCR12", 35000, 8, [0.46, 0.52, 0.58, 0.65], [],        930001),
        ("LINE18", 25000, 6, [0.46, 0.52, 0.58, 0.65], [],        940001),
        ("INCR18", 25000, 6, [0.46, 0.52, 0.58, 0.65], [],        950001),
    ]
    for nm, bw, bk, ns, ck, sd in specs:
        record(run_b1_noisy_one(nm, bmap[nm], bw, bk, ns, ck, sd))

    el_h = (time.time() - t0) / 3600.0
    tio.log_pid("done", stage="strike6", wins=wins, count=5, elapsed_hours=round(el_h, 2))
    print(f"[{now_s()}] === STRIKE-6 COMPLETE ({el_h:.2f}h): {wins}/5 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
