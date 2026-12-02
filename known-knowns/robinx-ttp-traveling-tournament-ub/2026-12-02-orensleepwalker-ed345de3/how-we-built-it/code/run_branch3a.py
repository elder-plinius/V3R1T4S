"""
Junction-13 Branch 3a (`scans/2026-11-28-ttp-charlie/run_branch3a.py`, ~60 min max):
Discovered from Branch 3: scanning ALL `n` possible `apex_pos` choices aligns the `Q` 3-team triples with
the natural 3D galaxy constellations and slashes `t = 0s` travel by `-5,407` pts on `GAL34` (`+0.41%` at t=0s!)
and `-3,989` pts on `GAL40` (`+0.89%` at t=0s!) before `ttsa_v4` even starts!

Targets: `GAL34` (UB 142,468), `GAL40` (UB 240,063), `GAL28` (UB 74,985).
Each gets top-6 best `apex_pos` `Staggered P_3` starts (with Global SwapHomes) -> 1,100s 6x ttsa_v4 + 150s CP-SAT.
"""
from concurrent.futures import ThreadPoolExecutor
import datetime
import json
import os
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import staggered_p3 as sp3  # noqa: E402

TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_3A = os.path.join(tio.WORK_DIR, "saved_branch3a")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch3a.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def run_3a_one(name: str, binfo: dict, base_seed: int, ttsa_secs: float = 1100.0, cp_secs: float = 150.0):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_3a_{name}.dist")
    tio.write_dist_file(name, dp)

    # Scan ALL n apex_pos choices at t=0s (fast, no SwapHomes yet), then Global SwapHomes on top 6!
    cands = []
    for ap in range(n):
        rows_0, tr_0, ok, _ = sp3.build_staggered_p3(D, n, apex_pos=ap, polish_swaphomes=False)
        if ok:
            cands.append((tr_0, ap, rows_0))
    cands.sort(key=lambda z: z[0])
    top6 = cands[:6]
    print(
        f"[{now_s()}] === BRANCH 3a [{name} n={n} UB={ub}]: Top-6 optimal-apex P_3 t0={[(z[0], f'ap{z[1]}') for z in top6]} ===",
        flush=True,
    )

    in_paths = []
    tags = []
    for wi, (tr_0, ap, rows_0) in enumerate(top6):
        opt_r, opt_tr = pol.solve_global_swaphomes(D, rows_0, secs=2.5, workers=6)
        ip = os.path.join(tio.WORK_DIR, f"_3a_{name}_in{wi}.sched")
        tio.write_sched_file(opt_r, ip)
        in_paths.append(ip)
        tags.append(f"ap{ap}:{opt_tr}")

    modes = [10, 11, 10, 11, 10, 11]
    print(f"[{now_s()}] [{name}] After Global SwapHomes: {tags} -> 6x ttsa_v4 ({ttsa_secs:.0f}s)...", flush=True)

    def rw(w_i):
        op = os.path.join(tio.WORK_DIR, f"_3a_{name}_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_3a_{name}_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        sd = base_seed + w_i * 10007
        subprocess.run([TTSA_V4, dp, f"{ttsa_secs:.1f}", str(sd), str(modes[w_i]), op, jp, in_paths[w_i]], check=True)
        return json.load(open(jp)), op, jp, tags[w_i]

    with ThreadPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(rw, range(6)))
    outs.sort(key=lambda z: z[0]["best"])
    res = [(z[0], tio.read_sched_file(z[1]), z[3]) for z in outs if z[0]["best"] > 0 and os.path.exists(z[1])]
    for _, op, jp, _ in outs:
        for p in (op, jp):
            if os.path.exists(p):
                os.remove(p)
    for ip in in_paths:
        if os.path.exists(ip):
            os.remove(ip)
    if os.path.exists(dp):
        os.remove(dp)

    ttsa_best = res[0][0]["best"]
    win_tag = res[0][2]
    print(
        f"[{now_s()}] [{name}] TTSA best={ttsa_best} ({ttsa_best - ub:+d}, via {win_tag}) "
        f"all={[(r[0]['best'], r[2].split(':')[0]) for r in res]} last_imp={res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s",
        flush=True,
    )

    if ttsa_best < ub:
        final_rows, final_tr = res[0][1], ttsa_best
    else:
        p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, res[0][1], total_secs=cp_secs * 0.65, workers=6, seed=base_seed + 11)
        p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, res[1][1], total_secs=cp_secs * 0.35, workers=6, seed=base_seed + 22)
        if p2_tr < p1_tr:
            final_rows, final_tr = p2_r, p2_tr
        else:
            final_rows, final_tr = p1_r, p1_tr
        print(f"[{now_s()}] [{name}] CP-SAT ({cp_secs:.0f}s): {ttsa_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_3a_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, final_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_3A, exist_ok=True)
        tio.write_sched_file(final_rows, os.path.join(SAVED_3A, f"{name}_{final_tr}.sched"))

    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch3a", "name": name, "n": n, "target_ub": ub,
        "best_src": win_tag, "final": final_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "last_imp_sec": round(res[0][0]["last_imp_sec"], 1),
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": out_xml if is_win else None,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [3a {name}]: {final_tr} vs {ub} | {st_s} | src={win_tag} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch3a", targets=["GAL34", "GAL40", "GAL28"])
    wins = 0
    for nm, sd in [("GAL34", 361001), ("GAL40", 362001), ("GAL28", 363001)]:
        rec = run_3a_one(nm, bmap[nm], sd)
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="branch3a", wins=wins, count=3, elapsed_mins=round(el_m, 1))
    print(f"[{now_s()}] === BRANCH 3a COMPLETE ({el_m:.1f}m): {wins}/3 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
