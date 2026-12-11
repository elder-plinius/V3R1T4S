"""
5-Target Back-to-Back Strike (`scans/2026-11-28-ttp-charlie/run_strike5.py`)

Plan A (~45-75 min): Tier 1B Surgical Finisher on `INCR14` (+2), `LINE12` (+2), `LINE14` (+4)
  - Step A1: Direct `6x ttsa_v4` (300s) + Heavy `k = 7..8` (57%-67% of league!) Full-Season CP-SAT (120s)
             on our saved checkpoints in `work/saved_overnight_v2/`. Early-exit on any win.
  - Step A2 (survivors only): 4 independent `W = 30,000` `beam_1d_v2` seeds (20 diverse constructive leaves)
             -> deduplicate -> top 6 distinct topologies -> `6x ttsa_v4` (300s) + Heavy `k = 7..8` CP-SAT (120s).

Plan B (~1h-1h 50m): Pure `sh = 3, sw = -1` Gap-Spike Snipers on `INCR32` (11.90%) and `GAL38` (8.02%)
  - Exact `CIRC32 / GAL32 / INCR38`-winning recipe (`6x` pure `sh = 3`, 1,350s Stage A + 210s CP-SAT;
    Stage B checkpoint continuation only if Stage A misses within <= 2.5%).
"""
from concurrent.futures import ThreadPoolExecutor
import datetime
import glob
import json
import os
import random
import resource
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
SAVED_OV2 = os.path.join(tio.WORK_DIR, "saved_overnight_v2")
SAVED_S5 = os.path.join(tio.WORK_DIR, "saved_strike5")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "strike5.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def polish_heavy_1b(D, rows, total_secs: float = 120.0, seed: int = 1):
    """Heavy k = 7..8 (57%-67% of n=12..14!) full-season CP-SAT + Global SwapHomes."""
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass
    n = len(rows)
    R = len(rows[0])
    deadline = time.time() + total_secs
    rng = random.Random(seed)
    cur_rows, cur_tr = pol.solve_global_swaphomes(D, rows, secs=2.5, workers=6)
    nbrs = {i: sorted([j for j in range(n) if j != i], key=lambda j: D[(i, j)] + D[(j, i)]) for i in range(n)}

    step = 0
    while time.time() + 4.0 < deadline:
        step += 1
        rem = deadline - time.time()
        k_sz = 7 if (step % 2 == 1) else 8
        if step % 3 == 1:
            start_t = rng.randrange(0, n - k_sz + 1)
            k_teams = list(range(start_t, start_t + k_sz))
        elif step % 3 == 2:
            t_cost = []
            for t in range(n):
                p = t; c = 0
                for s in range(R):
                    v = cur_rows[t][s]; lc = t if v > 0 else (-v - 1)
                    c += D[(p, lc)]; p = lc
                c += D[(p, t)]
                t_cost.append((c, t))
            t_cost.sort(reverse=True)
            wt = t_cost[(step // 3) % min(4, n)][1]
            k_teams = [wt] + nbrs[wt][: k_sz - 1]
        else:
            k_teams = rng.sample(range(n), k_sz)

        cand_rows, cand_tr = pol.solve_k_teams_full_season(
            D, cur_rows, k_teams, secs=min(22.0, max(4.0, rem - 1.0)), workers=6, seed=seed + step * 61
        )
        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            if time.time() + 2.0 < deadline:
                cur_rows, cur_tr = pol.solve_global_swaphomes(D, cur_rows, secs=min(2.5, deadline - time.time()), workers=6)
    return cur_rows, cur_tr


def bank_or_verify(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_s5_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_S5, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_S5, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_v4_batch(dp: str, name: str, tag: str, in_paths: list, modes: list, secs: float, base_seed: int):
    def rw(w_i):
        op = os.path.join(tio.WORK_DIR, f"_s5_{tag}_{name}_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_s5_{tag}_{name}_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        sd = base_seed + w_i * 10007
        subprocess.run([TTSA_V4, dp, f"{secs:.1f}", str(sd), str(modes[w_i]), op, jp, in_paths[w_i]], check=True)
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


def run_plan_a_one(name: str, binfo: dict, ckpt_paths: list, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_s5_A_{name}.dist")
    tio.write_dist_file(name, dp)

    # --- STEP A1: Direct 300s 6x ttsa_v4 + 120s Heavy k=7..8 CP-SAT on saved checkpoints ---
    print(f"[{now_s()}] === PLAN A1 [{name} n={n} UB={ub}]: Direct 300s 6x ttsa_v4 + 120s k=7..8 CP-SAT ===", flush=True)
    in_a1 = [ckpt_paths[i % len(ckpt_paths)] for i in range(6)]
    res_a1 = run_v4_batch(dp, name, "A1", in_a1, [10, 11, 10, 11, 10, 11], secs=300.0, base_seed=base_seed)
    a1_v4 = res_a1[0][0]["best"]
    print(
        f"[{now_s()}] [{name}] A1 ttsa_v4 best={a1_v4} ({a1_v4 - ub:+d}) all={[r[0]['best'] for r in res_a1]} last_imp={res_a1[0][0]['last_imp_sec']:.0f}s/300s",
        flush=True,
    )
    if a1_v4 < ub:
        best_rows, best_tr = res_a1[0][1], a1_v4
    else:
        best_rows, best_tr = polish_heavy_1b(D, res_a1[0][1], total_secs=120.0, seed=base_seed + 55)
        print(f"[{now_s()}] [{name}] A1 Heavy k=7..8 CP-SAT: {a1_v4} -> {best_tr} ({best_tr - ub:+d})", flush=True)

    # --- STEP A2 (only if A1 did not win): 4x W=30,000 diverse B1-v2 seeds -> top 6 distinct -> 300s v4 + 120s CP-SAT ---
    if best_tr >= ub:
        print(f"[{now_s()}] === PLAN A2 [{name}]: 4x W=30k Diverse B1-v2 (20 leaves) -> 300s v4 + 120s k=7..8 CP-SAT ===", flush=True)
        all_leaves = []
        seen_sigs = set()
        noises = [0.28, 0.36, 0.44, 0.52]
        for bi in range(4):
            pref = os.path.join(tio.WORK_DIR, f"_s5_A2_{name}_b{bi}")
            jp = os.path.join(tio.WORK_DIR, f"_s5_A2_{name}_b{bi}.json")
            for old_f in glob.glob(f"{pref}_*.sched"):
                os.remove(old_f)
            subprocess.run(
                [BEAM_V2, dp, "30000", "8", f"{noises[bi]:.3f}", str(base_seed + 3000 + bi * 1009), "210.0", str(ub), pref, jp],
                check=True,
            )
            j = json.load(open(jp))
            print(f"[{now_s()}] [{name}] A2 batch {bi} (noise={noises[bi]}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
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
                ip = os.path.join(tio.WORK_DIR, f"_s5_A2_{name}_in{wi}.sched")
                tio.write_sched_file(top6[wi % len(top6)][1], ip)
                in_a2.append(ip)
            res_a2 = run_v4_batch(dp, name, "A2", in_a2, [10, 11, 10, 11, 10, 11], secs=300.0, base_seed=base_seed + 9000)
            for ip in in_a2:
                if os.path.exists(ip):
                    os.remove(ip)
            a2_v4 = res_a2[0][0]["best"]
            print(
                f"[{now_s()}] [{name}] A2 6-leaf ttsa_v4 best={a2_v4} ({a2_v4 - ub:+d}) all={[r[0]['best'] for r in res_a2]}",
                flush=True,
            )
            if a2_v4 < best_tr:
                best_tr, best_rows = a2_v4, res_a2[0][1]
            if best_tr >= ub:
                p_r, p_tr = polish_heavy_1b(D, res_a2[0][1], total_secs=120.0, seed=base_seed + 999)
                print(f"[{now_s()}] [{name}] A2 Heavy k=7..8 CP-SAT: {a2_v4} -> {p_tr} ({p_tr - ub:+d})", flush=True)
                if p_tr < best_tr:
                    best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_verify(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "plan_a",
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
    print(f"[{now_s()}] === RESULT [Plan A {name}]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_plan_b_one(name: str, binfo: dict, base_seed: int):
    """Exact CIRC32 / GAL32 / INCR38 winning recipe: 6x pure sh=3, sw=-1 (cfg=1), Stage B if Stage A within <= 2.5%."""
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_s5_B_{name}.dist")
    tio.write_dist_file(name, dp)

    print(f"[{now_s()}] === PLAN B [{name} n={n} UB={ub}]: 6x pure sh=3 TTSA (1350s) + 210s CP-SAT ===", flush=True)
    a_in = []
    for w_i in range(6):
        sw_r = rts.build_fresh_sweep_seed(name, D, n, 1)
        ip = os.path.join(tio.WORK_DIR, f"_s5_B_{name}_a_in{w_i}.sched")
        tio.write_sched_file(sw_r, ip)
        a_in.append(ip)

    a_res = run_v4_batch(dp, name, "BA", a_in, [10, 10, 10, 11, 11, 11], secs=1350.0, base_seed=base_seed)
    for ip in a_in:
        if os.path.exists(ip):
            os.remove(ip)
    a_best = a_res[0][0]["best"]
    print(
        f"[{now_s()}] [{name}] Stage A TTSA best={a_best} ({a_best - ub:+d}) all={[r[0]['best'] for r in a_res]} last_imp={a_res[0][0]['last_imp_sec']:.0f}s/1350s",
        flush=True,
    )

    p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, a_res[0][1], total_secs=140.0, workers=6, seed=base_seed + 11)
    p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, a_res[1][1], total_secs=70.0, workers=6, seed=base_seed + 22)
    pool = [(p1_tr, p1_r), (p2_tr, p2_r)] + [(r[0]["best"], r[1]) for r in a_res[2:]]
    pool.sort(key=lambda z: z[0])
    stage_a_tr = pool[0][0]
    final_tr, final_rows = pool[0]
    print(f"[{now_s()}] [{name}] Stage A CP-SAT: {a_best} -> {stage_a_tr} ({stage_a_tr - ub:+d})", flush=True)

    # Stage B continuation if missed within <= 2.5%
    if final_tr >= ub and (final_tr - ub) / ub <= 0.025:
        print(f"[{now_s()}] [{name}] Starting Stage B Checkpoint Continuation (1350s + 210s CP-SAT) from {final_tr}...", flush=True)
        b_srcs = [pool[0][1], pool[0][1], pool[1][1], pool[1][1], pool[2][1], pool[0][1]]
        b_in = []
        for w_i, sr in enumerate(b_srcs):
            ip = os.path.join(tio.WORK_DIR, f"_s5_B_{name}_b_in{w_i}.sched")
            tio.write_sched_file(sr, ip)
            b_in.append(ip)
        b_res = run_v4_batch(dp, name, "BB", b_in, [10, 11, 10, 11, 11, 11], secs=1350.0, base_seed=base_seed + 500003)
        for ip in b_in:
            if os.path.exists(ip):
                os.remove(ip)
        b_best = b_res[0][0]["best"]
        print(
            f"[{now_s()}] [{name}] Stage B TTSA best={b_best} ({b_best - ub:+d}) all={[r[0]['best'] for r in b_res]} last_imp={b_res[0][0]['last_imp_sec']:.0f}s/1350s",
            flush=True,
        )
        cand_all = [(r[0]["best"], r[1]) for r in b_res] + pool[:2]
        cand_all.sort(key=lambda z: z[0])
        f1_r, _, f1_tr = pol.polish_schedule_cpsat(name, cand_all[0][1], total_secs=140.0, workers=6, seed=base_seed + 33)
        f2_r, _, f2_tr = pol.polish_schedule_cpsat(name, cand_all[1][1], total_secs=70.0, workers=6, seed=base_seed + 44)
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
        "tag": "plan_b",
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
    print(f"[{now_s()}] === RESULT [Plan B {name}]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="strike5", targets=["INCR14", "LINE12", "LINE14", "INCR32", "GAL38"])
    wins = 0

    def record(rec):
        nonlocal wins
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    print(f"[{now_s()}] #################### PLAN A: TIER 1B SURGICAL FINISHER (3 ROWS) ####################", flush=True)
    plan_a_specs = [
        ("INCR14", [os.path.join(SAVED_OV2, "INCR14_5530.sched"), os.path.join(SAVED_OV2, "INCR14_5588.sched")], 810001),
        ("LINE12", [os.path.join(SAVED_OV2, "LINE12_514.sched"), os.path.join(SAVED_OV2, "LINE12_516.sched")], 820001),
        ("LINE14", [os.path.join(SAVED_OV2, "LINE14_798.sched"), os.path.join(SAVED_OV2, "LINE14_800.sched")], 830001),
    ]
    for nm, ckpts, sd in plan_a_specs:
        record(run_plan_a_one(nm, bmap[nm], ckpts, sd))

    print(f"[{now_s()}] #################### PLAN B: PURE sh=3 GAP-SPIKE SNIPERS (2 ROWS) ####################", flush=True)
    for nm, sd in [("INCR32", 840001), ("GAL38", 850001)]:
        record(run_plan_b_one(nm, bmap[nm], sd))

    el_h = (time.time() - t0) / 3600.0
    tio.log_pid("done", stage="strike5", wins=wins, count=5, elapsed_hours=round(el_h, 2))
    print(f"[{now_s()}] === 5-TARGET STRIKE COMPLETE ({el_h:.2f}h): {wins}/5 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
