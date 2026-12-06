"""
B2 Step 0 Gate: Deterministic Exhaustive 5-Neighborhood Tabu Search (`tabu_ttp`)
Targets:
  1. `LINE20` (n=20, UB=2320) starting directly from saved Fork 1 checkpoints (`2334, 2342, 2344`, +14 pts!)
     + Half-League (`k = 9..10`) 1D CP-SAT polish (`90s`)!
  2. `LINE28` (n=28, UB=5860) starting directly from zero-violation Staggered P_3 (`~6040 -> 5922`, +62 pts!)
(~12 min total: 6 min per target).
(`scans/2026-11-28-ttp-charlie/run_b2_gate.py`)
"""
from concurrent.futures import ThreadPoolExecutor
import datetime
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
import staggered_p3 as sp3  # noqa: E402

TABU_TTP = os.path.join(CHARLIE_DIR, "tabu_ttp")
SAVED_F1 = os.path.join(tio.WORK_DIR, "saved_fork1")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def polish_half_league_1d(D, rows, total_secs: float = 90.0, seed: int = 1):
    """Half-league k = 9..10 (45%-50% of LINE20!) full-season CP-SAT polish."""
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass
    n = len(rows)
    deadline = time.time() + total_secs
    rng = random.Random(seed)
    cur_rows, cur_tr = pol.solve_global_swaphomes(D, rows, secs=2.5, workers=6)
    step = 0
    while time.time() + 6.0 < deadline:
        step += 1
        rem = deadline - time.time()
        k_sz = 9 if (step % 2 == 1) else 10
        if step % 3 == 1:
            k_teams = list(range(0, k_sz))
        elif step % 3 == 2:
            k_teams = list(range(n - k_sz, n))
        else:
            start_t = rng.randrange(0, n - k_sz + 1)
            k_teams = list(range(start_t, start_t + k_sz))
        cand_rows, cand_tr = pol.solve_k_teams_full_season(
            D, cur_rows, k_teams, secs=min(28.0, max(5.0, rem - 1.0)), workers=6, seed=seed + step * 59
        )
        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            if time.time() + 2.0 < deadline:
                cur_rows, cur_tr = pol.solve_global_swaphomes(D, cur_rows, secs=min(2.5, deadline - time.time()), workers=6)
    return cur_rows, cur_tr


def run_b2_target(name: str, binfo: dict, in_paths: list, modes: list, tabu_secs: float, cpsat_secs: float, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    dp = os.path.join(tio.WORK_DIR, f"_b2_{name}.dist")
    tio.write_dist_file(name, dp)

    print(f"[{now_s()}] === B2 GATE [{name} n={n} UB={ub}]: 6x tabu_ttp ({tabu_secs:.0f}s) + {cpsat_secs:.0f}s CP-SAT ===", flush=True)

    def rw(w_i):
        op = os.path.join(tio.WORK_DIR, f"_b2_{name}_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_b2_{name}_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        sd = base_seed + w_i * 10007
        subprocess.run([TABU_TTP, dp, f"{tabu_secs:.1f}", str(sd), str(modes[w_i]), op, jp, in_paths[w_i]], check=True)
        return json.load(open(jp)), op, jp, w_i

    with ThreadPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(rw, range(6)))
    outs.sort(key=lambda z: z[0]["best"])
    bst, bop, _, bw = outs[0]
    tabu_best = bst["best"]
    best_rows = tio.read_sched_file(bop)

    print(
        f"[{now_s()}] [{name}] tabu_ttp best={tabu_best} ({tabu_best - ub:+d}) "
        f"all={[z[0]['best'] for z in outs]} iters={bst['iters']} kicks={bst['kicks']} last_imp={bst['last_imp_sec']:.1f}s/{tabu_secs:.0f}s",
        flush=True,
    )

    for _, op, jp, _ in outs:
        for p in (op, jp):
            if os.path.exists(p):
                os.remove(p)
    if os.path.exists(dp):
        os.remove(dp)

    if cpsat_secs > 0:
        if name == "LINE20":
            final_rows, final_tr = polish_half_league_1d(D, best_rows, total_secs=cpsat_secs, seed=base_seed + 99)
        else:
            final_rows, _, final_tr = pol.polish_schedule_cpsat(name, best_rows, total_secs=cpsat_secs, workers=6, seed=base_seed + 99)
        print(f"[{now_s()}] [{name}] CP-SAT polish ({cpsat_secs:.0f}s): {tabu_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)
    else:
        final_rows, final_tr = best_rows, tabu_best

    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_b2_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, final_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win and os.path.exists(out_xml):
        os.remove(out_xml)

    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "b2_gate",
        "name": name,
        "n": n,
        "target_ub": ub,
        "tabu_best": tabu_best,
        "final": final_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "all_bests": [z[0]["best"] for z in outs],
        "iters": bst["iters"],
        "kicks": bst["kicks"],
        "last_imp_sec": round(bst["last_imp_sec"], 1),
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": out_xml if is_win else None,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [{name}]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    bmap = tio.load_board_map()
    out_jsonl = os.path.join(tio.LOGS_DIR, "b2_gate.jsonl")
    tio.log_pid("start", stage="b2_gate", targets=["LINE20", "LINE28"])
    wins = 0

    # 1. LINE20 from saved Fork 1 checkpoints (2334, 2342, 2344)
    l20_in = [
        os.path.join(SAVED_F1, "LINE20_top0_2334.sched"),
        os.path.join(SAVED_F1, "LINE20_top0_2334.sched"),
        os.path.join(SAVED_F1, "LINE20_top0_2334.sched"),
        os.path.join(SAVED_F1, "LINE20_top1_2342.sched"),
        os.path.join(SAVED_F1, "LINE20_top1_2342.sched"),
        os.path.join(SAVED_F1, "LINE20_top2_2344.sched"),
    ]
    rec20 = run_b2_target("LINE20", bmap["LINE20"], l20_in, [0, 1, 2, 0, 1, 2], tabu_secs=270.0, cpsat_secs=90.0, base_seed=610001)
    if rec20["win"]:
        wins += 1
    with open(out_jsonl, "a") as jf:
        jf.write(json.dumps(rec20) + "\n")

    # 2. LINE28 from fresh v==0 Staggered P_3 starts (apex at 0, 14, 27 x flip_all)
    I28 = tio.TC.load(tio.inst_xml_path("LINE28"))
    p3_variants = [(0, False, False), (27, False, False), (14, False, False), (0, False, True), (27, False, True), (14, True, False)]
    l28_in = []
    for w_i, (ap, rv, fl) in enumerate(p3_variants):
        r28, _, ok, _ = sp3.build_staggered_p3(I28["D"], 28, apex_pos=ap, rev_order=rv, flip_all=fl, polish_swaphomes=True)
        assert ok
        p = os.path.join(tio.WORK_DIR, f"_b2_LINE28_in{w_i}.sched")
        tio.write_sched_file(r28, p)
        l28_in.append(p)
    rec28 = run_b2_target("LINE28", bmap["LINE28"], l28_in, [0, 1, 2, 0, 1, 2], tabu_secs=300.0, cpsat_secs=60.0, base_seed=620001)
    for p in l28_in:
        if os.path.exists(p):
            os.remove(p)
    if rec28["win"]:
        wins += 1
    with open(out_jsonl, "a") as jf:
        jf.write(json.dumps(rec28) + "\n")

    tio.log_pid("done", stage="b2_gate", wins=wins, count=2)
    print(f"[{now_s()}] === B2 STEP 0 GATE COMPLETE: {wins}/2 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
