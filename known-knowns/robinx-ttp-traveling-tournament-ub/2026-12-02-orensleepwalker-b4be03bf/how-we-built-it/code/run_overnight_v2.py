"""
7.5-Hour 3-Phase Overnight Campaign (`scans/2026-11-28-ttp-charlie/run_overnight_v2.py`)
Hard wall-clock budget: 7.5 hours (27,000s). ZERO Telegram notifications (on-screen morning report).

Phase 1 (~2h 15m): B1-v2 (`beam_1d_v2`) + Top-5 `ttsa_v4` (60s) + `CP-SAT` (60s) on 9 untouched 1D rows:
  LINE12, LINE10, INCR12, LINE14, INCR14, LINE16, INCR16, LINE18, LINE20.
Phase 2 (~2h 45m): Pure `sh = 3, sw = -1` 2-Stage Checkpoint Continuation Sniper (CIRC38-winning recipe)
  on n=32 gap spikes: CIRC32, GAL32, LINE32.
Phase 3 (remaining budget up to 7.5h):
  - Adaptive deep B1-v2 (`W = 80k..120k`, 30m each) on top 3 closest non-won Phase 1 survivors (<= 2.0% gap),
  - Pure `sh = 3` 30-min snipers on LINE38 and INCR38.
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

BEAM_V2 = os.path.join(CHARLIE_DIR, "beam_1d_v2")
TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_DIR = os.path.join(tio.WORK_DIR, "saved_overnight_v2")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "overnight_v2.jsonl")

MAX_WALL_SECS = 7.5 * 3600.0  # 27,000s hard budget


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rem_budget(t0_global: float) -> float:
    return MAX_WALL_SECS - (time.time() - t0_global)


def bank_or_verify(name: str, rows, final_tr: int, ub: int, save_near_miss: bool = True):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_ov2_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        if save_near_miss and (final_tr - ub) / ub <= 0.015:
            os.makedirs(SAVED_DIR, exist_ok=True)
            tio.write_sched_file(rows, os.path.join(SAVED_DIR, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_b1v2_one(
    name: str,
    binfo: dict,
    beam_w: int,
    branch_k: int,
    noise: float,
    beam_secs: float,
    v4_secs: float,
    cpsat_secs: float,
    seed: int,
    tag: str,
):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}.dist")
    pref = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}_leaf")
    jp = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}.json")
    tio.write_dist_file(name, dp)
    for old_f in glob.glob(f"{pref}_*.sched"):
        os.remove(old_f)

    print(
        f"[{now_s()}] === [{tag} {name} n={n} UB={ub}]: beam_1d_v2 W={beam_w} K={branch_k} noise={noise} ({beam_secs:.0f}s) ===",
        flush=True,
    )
    subprocess.run(
        [BEAM_V2, dp, str(beam_w), str(branch_k), f"{noise:.3f}", str(seed), f"{beam_secs:.1f}", str(ub), pref, jp],
        check=True,
    )
    j = json.load(open(jp))
    raw_best = j["best"]
    n_saved = j["n_saved"]
    print(
        f"[{now_s()}] [{name}] beam_1d_v2 raw_best={raw_best} top={j['top_costs']} "
        f"runs={j['completed_runs']}/{j['total_runs']} early_win={j['early_win']} last_imp={j['last_imp_sec']:.1f}s/{j['elapsed_sec']:.1f}s",
        flush=True,
    )

    if raw_best <= 0 or n_saved == 0:
        for p in [dp, jp] + glob.glob(f"{pref}_*.sched"):
            if os.path.exists(p):
                os.remove(p)
        return {
            "tag": tag, "name": name, "n": n, "target_ub": ub,
            "raw_best": -1, "final": -1, "win": False, "delta": 999999, "delta_pct": 999.0,
            "wall_secs": round(time.time() - t0, 1),
        }

    # If beam_1d_v2 already hit < ub directly, skip TTSA/CP-SAT and bank immediately!
    if raw_best < ub:
        best_rows = tio.read_sched_file(f"{pref}_0.sched")
        final_rows, final_tr = best_rows, raw_best
        v4_best = raw_best
    else:
        # Pipe top-5 diverse beam leaves into parallel 6-worker ttsa_v4 (`v4_secs`), then CP-SAT (`cpsat_secs`)
        leaf_paths = [f"{pref}_{i}.sched" for i in range(n_saved)]
        in_paths = [leaf_paths[i % n_saved] for i in range(6)]
        modes = [10, 11, 10, 11, 10, 11]

        def rw(w_i):
            op = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}_v4_w{w_i}.out")
            j4 = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}_v4_w{w_i}.json")
            if os.path.exists(op):
                os.remove(op)
            subprocess.run(
                [TTSA_V4, dp, f"{v4_secs:.1f}", str(seed + 1000 + w_i * 997), str(modes[w_i]), op, j4, in_paths[w_i]],
                check=True,
            )
            return json.load(open(j4)), op, j4

        with ThreadPoolExecutor(max_workers=6) as ex:
            outs = list(ex.map(rw, range(6)))
        outs.sort(key=lambda z: z[0]["best"])
        v4_best = outs[0][0]["best"]
        cand_rows = tio.read_sched_file(outs[0][1])
        for _, op, j4 in outs:
            for p in (op, j4):
                if os.path.exists(p):
                    os.remove(p)

        print(
            f"[{now_s()}] [{name}] top-{n_saved} leaves -> ttsa_v4 ({v4_secs:.0f}s): {raw_best} -> {v4_best} ({v4_best - ub:+d}) all={[z[0]['best'] for z in outs]}",
            flush=True,
        )
        if v4_best < ub:
            final_rows, final_tr = cand_rows, v4_best
        else:
            final_rows, _, final_tr = pol.polish_schedule_cpsat(name, cand_rows, total_secs=cpsat_secs, workers=6, seed=seed + 777)
            print(f"[{now_s()}] [{name}] CP-SAT polish ({cpsat_secs:.0f}s): {v4_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    for p in [dp, jp] + glob.glob(f"{pref}_*.sched"):
        if os.path.exists(p):
            os.remove(p)

    is_win, win_xml, ver = bank_or_verify(name, final_rows, final_tr, ub)
    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": tag,
        "name": name,
        "n": n,
        "target_ub": ub,
        "beam_w": beam_w,
        "raw_best": raw_best,
        "v4_best": v4_best,
        "final": final_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "completed_runs": j["completed_runs"],
        "total_runs": j["total_runs"],
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [{tag} {name}]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_sh3_sniper(name: str, binfo: dict, base_seed: int, ttsa_secs: float, cpsat_secs: float, two_stage: bool, tag: str, t0_global: float):
    """Exact CIRC38 & Wave-2 winning recipe: ALL 6 workers on pure sh=3, sw=-1 (cfg=1), optional Stage B continuation."""
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}.dist")
    tio.write_dist_file(name, dp)

    print(
        f"[{now_s()}] === [{tag} {name} n={n} UB={ub}]: 6x pure sh=3 TTSA ({ttsa_secs:.0f}s) + CP-SAT ({cpsat_secs:.0f}s) two_stage={two_stage} ===",
        flush=True,
    )

    def run_batch(sub: str, in_paths: list, modes: list, s_off: int):
        def rw(w_i):
            op = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}_{sub}_w{w_i}.out")
            jp = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}_{sub}_w{w_i}.json")
            if os.path.exists(op):
                os.remove(op)
            sd = base_seed + s_off + w_i * 10007
            subprocess.run([TTSA_V4, dp, f"{ttsa_secs:.1f}", str(sd), str(modes[w_i]), op, jp, in_paths[w_i]], check=True)
            return json.load(open(jp)), op, jp

        with ThreadPoolExecutor(max_workers=6) as ex:
            outs = list(ex.map(rw, range(6)))
        outs.sort(key=lambda z: z[0]["best"])
        res = [(z[0], tio.read_sched_file(z[1])) for z in outs if z[0]["best"] > 0 and os.path.exists(z[1])]
        for _, op, jp in outs:
            for p in (op, jp):
                if os.path.exists(p):
                    os.remove(p)
        return res

    # Stage A: 6 fresh independent pure sh=3 (cfg=1) sweep seeds!
    a_in = []
    for w_i in range(6):
        sw_r = rts.build_fresh_sweep_seed(name, D, n, 1)
        ip = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}_a_in{w_i}.sched")
        tio.write_sched_file(sw_r, ip)
        a_in.append(ip)
    a_res = run_batch("A", a_in, [10, 10, 10, 11, 11, 11], 0)
    for ip in a_in:
        if os.path.exists(ip):
            os.remove(ip)

    a_best = a_res[0][0]["best"]
    print(
        f"[{now_s()}] [{name}] Stage A TTSA best={a_best} ({a_best - ub:+d}) all={[r[0]['best'] for r in a_res]} last_imp={a_res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s",
        flush=True,
    )

    p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, a_res[0][1], total_secs=cpsat_secs * 0.65, workers=6, seed=base_seed + 11)
    p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, a_res[1][1], total_secs=cpsat_secs * 0.35, workers=6, seed=base_seed + 22)
    pool = [(p1_tr, p1_r), (p2_tr, p2_r)] + [(r[0]["best"], r[1]) for r in a_res[2:]]
    pool.sort(key=lambda z: z[0])
    stage_a_tr = pool[0][0]
    print(f"[{now_s()}] [{name}] Stage A CP-SAT: {a_best} -> {stage_a_tr} ({stage_a_tr - ub:+d})", flush=True)

    final_tr, final_rows = pool[0]

    # Stage B checkpoint continuation if not yet won AND enough budget remains!
    if two_stage and final_tr >= ub and rem_budget(t0_global) > (ttsa_secs + cpsat_secs + 120.0):
        print(f"[{now_s()}] [{name}] Starting Stage B Checkpoint Continuation from {final_tr}...", flush=True)
        b_srcs = [pool[0][1], pool[0][1], pool[1][1], pool[1][1], pool[2][1], pool[0][1]]
        b_in = []
        for w_i, sr in enumerate(b_srcs):
            ip = os.path.join(tio.WORK_DIR, f"_ov2_{tag}_{name}_b_in{w_i}.sched")
            tio.write_sched_file(sr, ip)
            b_in.append(ip)
        b_res = run_batch("B", b_in, [10, 11, 10, 11, 11, 11], 500003)
        for ip in b_in:
            if os.path.exists(ip):
                os.remove(ip)
        b_best = b_res[0][0]["best"]
        print(
            f"[{now_s()}] [{name}] Stage B TTSA best={b_best} ({b_best - ub:+d}) all={[r[0]['best'] for r in b_res]} last_imp={b_res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s",
            flush=True,
        )
        cand_all = [(r[0]["best"], r[1]) for r in b_res] + pool[:2]
        cand_all.sort(key=lambda z: z[0])
        f1_r, _, f1_tr = pol.polish_schedule_cpsat(name, cand_all[0][1], total_secs=cpsat_secs * 0.65, workers=6, seed=base_seed + 33)
        f2_r, _, f2_tr = pol.polish_schedule_cpsat(name, cand_all[1][1], total_secs=cpsat_secs * 0.35, workers=6, seed=base_seed + 44)
        final_pool = [(f1_tr, f1_r), (f2_tr, f2_r)] + cand_all
        final_pool.sort(key=lambda z: z[0])
        final_tr, final_rows = final_pool[0]
        print(f"[{now_s()}] [{name}] Stage B CP-SAT: {b_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_verify(name, final_rows, final_tr, ub)
    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": tag,
        "name": name,
        "n": n,
        "target_ub": ub,
        "stage_a": stage_a_tr,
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
    print(f"[{now_s()}] === RESULT [{tag} {name}]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0_global = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="overnight_v2", budget_hours=7.5)
    total_wins = 0
    p1_results = []

    def record(rec):
        nonlocal total_wins
        if rec.get("win"):
            total_wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    # =========================================================================
    # PHASE 1 (~2h 15m): B1-v2 Constructive 1D Sweep on 9 untouched 1D rows
    # =========================================================================
    print(f"[{now_s()}] #################### PHASE 1: B1-v2 1D SWEEP (9 ROWS) ####################", flush=True)
    p1_specs = [
        # (name, beam_w, branch_k, noise, beam_secs, v4_secs, cpsat_secs, seed)
        ("LINE12", 70000, 8, 0.35, 660.0, 60.0, 60.0, 710001),
        ("LINE10", 80000, 8, 0.35, 660.0, 60.0, 60.0, 710101),
        ("INCR12", 60000, 8, 0.35, 660.0, 60.0, 60.0, 710201),
        ("LINE14", 50000, 8, 0.40, 720.0, 60.0, 60.0, 710301),
        ("INCR14", 50000, 8, 0.40, 720.0, 60.0, 60.0, 710401),
        ("LINE16", 35000, 6, 0.40, 720.0, 60.0, 60.0, 710501),
        ("INCR16", 35000, 6, 0.40, 720.0, 60.0, 60.0, 710601),
        ("LINE18", 25000, 6, 0.45, 720.0, 60.0, 60.0, 710701),
        ("LINE20", 20000, 6, 0.45, 720.0, 60.0, 60.0, 710801),
    ]
    for nm, bw, bk, ns, bsec, v4s, cps, sd in p1_specs:
        if rem_budget(t0_global) < bsec + v4s + cps + 60.0:
            break
        rec = run_b1v2_one(nm, bmap[nm], bw, bk, ns, bsec, v4s, cps, sd, tag="p1_b1v2")
        record(rec)
        p1_results.append(rec)

    # =========================================================================
    # PHASE 2 (~2h 45m): Pure sh=3 2-Stage Sniper on n=32 Gap Spikes
    # =========================================================================
    print(f"[{now_s()}] #################### PHASE 2: PURE sh=3 n=32 SNIPERS ####################", flush=True)
    p2_targets = [
        ("CIRC32", 720001),
        ("GAL32",  720101),
        ("LINE32", 720201),
    ]
    for nm, sd in p2_targets:
        if rem_budget(t0_global) < 1650.0:
            break
        rec = run_sh3_sniper(nm, bmap[nm], base_seed=sd, ttsa_secs=1350.0, cpsat_secs=210.0, two_stage=True, tag="p2_sh3", t0_global=t0_global)
        record(rec)

    # =========================================================================
    # PHASE 3 (remaining budget up to 7.5h): Adaptive Deep B1-v2 + n=38 Snipers
    # =========================================================================
    print(f"[{now_s()}] #################### PHASE 3: ADAPTIVE DEEP FINISH + n=38 ####################", flush=True)
    # 3A: Top 3 closest non-won Phase 1 survivors within <= 2.5% of UB (30 min each, wider W)
    survivors = [r for r in p1_results if not r["win"] and r["final"] > 0 and r["delta_pct"] <= 2.5]
    survivors.sort(key=lambda r: r["delta_pct"])
    for idx, sr in enumerate(survivors[:3]):
        nm = sr["name"]
        n = sr["n"]
        if rem_budget(t0_global) < 1850.0:
            break
        deep_w = 120000 if n <= 12 else (90000 if n == 14 else (60000 if n == 16 else 40000))
        rec = run_b1v2_one(nm, bmap[nm], deep_w, 8, 0.35, 1440.0, 120.0, 180.0, 730001 + idx * 1009, tag="p3_deep_b1")
        record(rec)

    # 3B: LINE38 and INCR38 pure sh=3 snipers (30 min each, or remaining time)
    for idx, nm in enumerate(["LINE38", "INCR38"]):
        rem = rem_budget(t0_global)
        if rem < 900.0:
            break
        t_ttsa = min(1500.0, max(600.0, rem - 300.0))
        t_cp = min(240.0, max(90.0, rem - t_ttsa - 60.0))
        rec = run_sh3_sniper(nm, bmap[nm], base_seed=740001 + idx * 1009, ttsa_secs=t_ttsa, cpsat_secs=t_cp, two_stage=False, tag="p3_sh3_n38", t0_global=t0_global)
        record(rec)

    elapsed_h = (time.time() - t0_global) / 3600.0
    tio.log_pid("done", stage="overnight_v2", wins=total_wins, elapsed_hours=round(elapsed_h, 2))
    print(f"\n[{now_s()}] === OVERNIGHT V2 COMPLETE ({elapsed_h:.2f}h): {total_wins} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
