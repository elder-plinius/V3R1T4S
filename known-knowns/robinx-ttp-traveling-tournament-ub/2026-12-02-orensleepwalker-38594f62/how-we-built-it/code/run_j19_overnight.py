"""
Junction-19 7.0-Hour Overnight Campaign (`scans/2026-11-28-ttp-charlie/run_j19_overnight.py`)
Hard wall-clock budget: 7.0 hours (25,200s). Quiet overnight (NO Telegram).

Phase 1 (~2h 00m) — Branch 2: Last Two Tier 1A `n = 32` Gap Spikes (`INCR32`, `LINE32`)
  - `INCR32`: 3x continuation from `saved_branch7/INCR32_145586.sched` + 3x fresh sh=3 (1,500s + 180s CP-SAT;
    auto Stage 2 if < 144,500).
  - `LINE32`: 6x fresh sh=3 (1,500s + 180s CP-SAT; auto Stage 2 if < 9,150).

Phase 2 (~2h 30m) — Branch 4: Break Tier 1C 0/20 Goose Egg (`n = 36` Composite n-1=35=5x7 & `n = 30`)
  - 6x pure sh=3 (1,350s + 180s CP-SAT) on: `CIRC36`, `LINE36`, `INCR36`, `CIRC30`, `LINE30`.

Phase 3 (remaining budget up to 7.0h) — `GAL28` (+0.87%) + `LINE24` + Adaptive Stage B Finishers
  - `GAL28`: 6x escape-pulse (`mode 11`) continuation (1,500s + 240s CP-SAT) from `saved_j19_b1/GAL28_75635.sched`.
  - `LINE24`: 6x pure sh=3 (1,350s + 180s CP-SAT).
  - Adaptive Stage B (1,500s + 180s CP-SAT) on top 1-2 closest non-won Phase 2 survivors (<= 2.5% gap).
"""
import datetime
import json
import os
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import run_strike5 as rs5  # noqa: E402

SAVED_B7 = os.path.join(tio.WORK_DIR, "saved_branch7")
SAVED_J19B1 = os.path.join(tio.WORK_DIR, "saved_j19_b1")
SAVED_OV = os.path.join(tio.WORK_DIR, "saved_j19_ov")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "j19_overnight.jsonl")

MAX_WALL_SECS = 7.0 * 3600.0  # 25,200s hard cap


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rem_secs(t0_global: float) -> float:
    return MAX_WALL_SECS - (time.time() - t0_global)


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_j19ov_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    ckpt = None
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_OV, exist_ok=True)
        ckpt = os.path.join(SAVED_OV, f"{name}_{final_tr}.sched")
        tio.write_sched_file(rows, ckpt)
    return is_win, (out_xml if is_win else None), ckpt, ver


def run_sh3_job(
    name: str,
    binfo: dict,
    tag: str,
    base_seed: int,
    t0_global: float,
    ttsa_secs: float = 1350.0,
    cp_secs: float = 180.0,
    ckpt_path: str = "",
    n_ckpt_workers: int = 0,
    modes=None,
    stage2_thresh: int = 0,
):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_j19ov_{tag}_{name}.dist")
    tio.write_dist_file(name, dp)

    if modes is None:
        modes = [10, 10, 10, 11, 11, 11]

    in_paths = []
    tmp_in = []
    use_ck = (n_ckpt_workers > 0 and ckpt_path and os.path.exists(ckpt_path))
    k_ck = n_ckpt_workers if use_ck else 0
    for _ in range(k_ck):
        in_paths.append(ckpt_path)
    for fi in range(6 - k_ck):
        sw_r = rts.build_fresh_sweep_seed(name, D, n, 1)
        fp = os.path.join(tio.WORK_DIR, f"_j19ov_{tag}_{name}_fr{fi}.sched")
        tio.write_sched_file(sw_r, fp)
        in_paths.append(fp)
        tmp_in.append(fp)

    lbl = f"{k_ck}x ckpt + {6 - k_ck}x fresh sh=3" if k_ck else "6x fresh sh=3"
    print(f"[{now_s()}] === [{tag} {name} n={n} UB={ub}]: {lbl} ({ttsa_secs:.0f}s) + {cp_secs:.0f}s CP-SAT ===", flush=True)

    res = rs5.run_v4_batch(dp, name, f"OV_{tag}", in_paths, modes, secs=ttsa_secs, base_seed=base_seed)
    for fp in tmp_in:
        if os.path.exists(fp):
            os.remove(fp)

    v4_best = res[0][0]["best"]
    print(
        f"[{now_s()}] [{name}] Stage 1 TTSA best={v4_best} ({v4_best - ub:+d}) "
        f"all={[r[0]['best'] for r in res]} last_imp={res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s",
        flush=True,
    )

    if v4_best < ub:
        final_rows, final_tr = res[0][1], v4_best
        pool = [(v4_best, final_rows)]
    else:
        p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, res[0][1], total_secs=cp_secs * 0.65, workers=6, seed=base_seed + 11)
        p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, res[1][1], total_secs=cp_secs * 0.35, workers=6, seed=base_seed + 22)
        pool = [(p1_tr, p1_r), (p2_tr, p2_r)] + [(r[0]["best"], r[1]) for r in res[2:]]
        pool.sort(key=lambda z: z[0])
        final_tr, final_rows = pool[0]
        print(f"[{now_s()}] [{name}] Stage 1 CP-SAT: {v4_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    # Optional Stage 2 checkpoint continuation if triggered AND budget allows!
    if stage2_thresh > 0 and final_tr >= ub and final_tr <= stage2_thresh and rem_secs(t0_global) > (ttsa_secs + cp_secs + 120.0):
        print(f"[{now_s()}] [{name}] Triggering Stage 2 Continuation ({ttsa_secs:.0f}s) from {final_tr}...", flush=True)
        b_srcs = [pool[0][1], pool[0][1], pool[1][1], pool[1][1], pool[2][1], pool[0][1]]
        b_in = []
        for wi, sr in enumerate(b_srcs):
            ip = os.path.join(tio.WORK_DIR, f"_j19ov_{tag}_{name}_s2_{wi}.sched")
            tio.write_sched_file(sr, ip)
            b_in.append(ip)
        res2 = rs5.run_v4_batch(dp, name, f"OV2_{tag}", b_in, [10, 11, 10, 11, 11, 11], secs=ttsa_secs, base_seed=base_seed + 500003)
        for ip in b_in:
            if os.path.exists(ip):
                os.remove(ip)
        b_best = res2[0][0]["best"]
        print(
            f"[{now_s()}] [{name}] Stage 2 TTSA best={b_best} ({b_best - ub:+d}) "
            f"all={[r[0]['best'] for r in res2]} last_imp={res2[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s",
            flush=True,
        )
        if b_best < ub:
            final_rows, final_tr = res2[0][1], b_best
        else:
            cand = [(r[0]["best"], r[1]) for r in res2] + pool[:2]
            cand.sort(key=lambda z: z[0])
            f1_r, _, f1_tr = pol.polish_schedule_cpsat(name, cand[0][1], total_secs=cp_secs * 0.65, workers=6, seed=base_seed + 33)
            f2_r, _, f2_tr = pol.polish_schedule_cpsat(name, cand[1][1], total_secs=cp_secs * 0.35, workers=6, seed=base_seed + 44)
            fp_all = [(f1_tr, f1_r), (f2_tr, f2_r)] + cand
            fp_all.sort(key=lambda z: z[0])
            final_tr, final_rows = fp_all[0]
            print(f"[{now_s()}] [{name}] Stage 2 CP-SAT: {b_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ckpt, ver = bank_or_save(name, final_rows, final_tr, ub)
    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": tag, "name": name, "n": n, "target_ub": ub,
        "final": final_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml, "ckpt": ckpt,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [{tag} {name}]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0_global = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="j19_overnight", budget_hours=7.0)
    wins = 0

    def record(rec):
        nonlocal wins
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    # =========================================================================
    # PHASE 1 (~2h 00m): Branch 2 — Last Two Tier 1A n=32 Gap Spikes
    # =========================================================================
    print(f"[{now_s()}] #################### PHASE 1: BRANCH 2 (INCR32 & LINE32) ####################", flush=True)
    if rem_secs(t0_global) > 1800.0:
        r_i32 = run_sh3_job(
            "INCR32", bmap["INCR32"], "p1_b2", 810001, t0_global,
            ttsa_secs=1500.0, cp_secs=180.0,
            ckpt_path=os.path.join(SAVED_B7, "INCR32_145586.sched"), n_ckpt_workers=3,
            stage2_thresh=144500,
        )
        record(r_i32)

    if rem_secs(t0_global) > 1800.0:
        r_l32 = run_sh3_job(
            "LINE32", bmap["LINE32"], "p1_b2", 820001, t0_global,
            ttsa_secs=1500.0, cp_secs=180.0,
            stage2_thresh=9150,
        )
        record(r_l32)

    # =========================================================================
    # PHASE 2 (~2h 30m): Branch 4 — Tier 1C n=36 (Composite 35!) & n=30
    # =========================================================================
    print(f"[{now_s()}] #################### PHASE 2: BRANCH 4 (TIER 1C n=36 & n=30) ####################", flush=True)
    p2_recs = []
    for idx, nm in enumerate(["CIRC36", "LINE36", "INCR36", "CIRC30", "LINE30"]):
        if rem_secs(t0_global) < 1650.0:
            print(f"[{now_s()}] [BUDGET] Stopping Phase 2 before {nm} (rem={rem_secs(t0_global):.0f}s)", flush=True)
            break
        rec = run_sh3_job(nm, bmap[nm], "p2_b4", 830001 + idx * 10007, t0_global, ttsa_secs=1350.0, cp_secs=180.0)
        record(rec)
        p2_recs.append(rec)

    # =========================================================================
    # PHASE 3 (remaining budget up to 7.0h): GAL28 (+0.87%) + LINE24 + Stage B
    # =========================================================================
    print(f"[{now_s()}] #################### PHASE 3: GAL28 + LINE24 + ADAPTIVE STAGE B ####################", flush=True)
    g28_ck = os.path.join(SAVED_J19B1, "GAL28_75635.sched")
    if rem_secs(t0_global) > 1850.0 and os.path.exists(g28_ck):
        r_g28 = run_sh3_job(
            "GAL28", bmap["GAL28"], "p3_gal28", 850001, t0_global,
            ttsa_secs=1500.0, cp_secs=240.0,
            ckpt_path=g28_ck, n_ckpt_workers=6,
            modes=[11, 11, 11, 11, 11, 11],
        )
        record(r_g28)

    if rem_secs(t0_global) > 1650.0:
        r_l24 = run_sh3_job("LINE24", bmap["LINE24"], "p3_line24", 860001, t0_global, ttsa_secs=1350.0, cp_secs=180.0)
        record(r_l24)

    # Adaptive Stage B on top 2 closest non-won Phase 2 survivors (<= 2.5% gap)
    surv = [r for r in p2_recs if not r["win"] and r.get("ckpt") and r["delta_pct"] <= 2.5]
    surv.sort(key=lambda r: r["delta_pct"])
    for idx, sr in enumerate(surv[:2]):
        rem = rem_secs(t0_global)
        if rem < 1100.0:
            break
        t_s = min(1500.0, max(750.0, rem - 280.0))
        rec = run_sh3_job(
            sr["name"], bmap[sr["name"]], "p3_b4_s2", 870001 + idx * 10007, t0_global,
            ttsa_secs=t_s, cp_secs=180.0,
            ckpt_path=sr["ckpt"], n_ckpt_workers=4,
            modes=[10, 11, 10, 11, 10, 11],
        )
        record(rec)

    el_h = (time.time() - t0_global) / 3600.0
    tio.log_pid("done", stage="j19_overnight", wins=wins, elapsed_hours=round(el_h, 2))
    print(f"\n[{now_s()}] === JUNCTION-19 OVERNIGHT COMPLETE ({el_h:.2f}h): {wins} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
