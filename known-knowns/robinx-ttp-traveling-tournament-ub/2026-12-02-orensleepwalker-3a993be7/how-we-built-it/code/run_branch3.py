"""
Junction-13 Branch 3 (`scans/2026-11-28-ttp-charlie/run_branch3.py`, ~2h 10m max):
Tier 2 `GAL` Snipers (following our -1,796-pt WR on GAL32!):
  - `GAL24` (n=24, UB=44,167, 6.98%) & `GAL22` (n=22, UB=33,754, 6.83%):
    6x pure `sh = 3, sw = -1` (1,350s TTSA + 180s CP-SAT).
  - `GAL28` (n=28, UB=74,985, 6.83%), `GAL34` (n=34, UB=142,468, 6.11%), `GAL40` (n=40, UB=240,063, 5.69%):
    Head-to-head 3x pure `sh = 3` + 3x exact `v == 0` Staggered `P_3` (1,350s TTSA + 180s CP-SAT).
Saves top-2 near-miss checkpoints in `work/saved_branch3/` for Branch 3a continuation!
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
import run_ttp_stage as rts  # noqa: E402
import staggered_p3 as sp3  # noqa: E402

TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_B3 = os.path.join(tio.WORK_DIR, "saved_branch3")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch3.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def run_gal_one(name: str, binfo: dict, use_p3_mix: bool, base_seed: int, ttsa_secs: float = 1350.0, cp_secs: float = 180.0):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_b3_{name}.dist")
    tio.write_dist_file(name, dp)

    in_paths = []
    tags = []
    if use_p3_mix:
        # 3x pure sh=3 sweep + 3x Staggered P_3 (apex=0, n//2, n-1)
        for wi in range(3):
            r_sw = rts.build_fresh_sweep_seed(name, D, n, 1)
            ip = os.path.join(tio.WORK_DIR, f"_b3_{name}_in{wi}.sched")
            tio.write_sched_file(r_sw, ip)
            in_paths.append(ip)
            tags.append("sh3")
        for idx, ap in enumerate([0, n // 2, n - 1]):
            r_p3, tr_p3, ok, _ = sp3.build_staggered_p3(D, n, apex_pos=ap, flip_all=(idx == 1), polish_swaphomes=True)
            assert ok
            ip = os.path.join(tio.WORK_DIR, f"_b3_{name}_in{3 + idx}.sched")
            tio.write_sched_file(r_p3, ip)
            in_paths.append(ip)
            tags.append(f"p3_a{ap}")
    else:
        for wi in range(6):
            r_sw = rts.build_fresh_sweep_seed(name, D, n, 1)
            ip = os.path.join(tio.WORK_DIR, f"_b3_{name}_in{wi}.sched")
            tio.write_sched_file(r_sw, ip)
            in_paths.append(ip)
            tags.append("sh3")

    modes = [10, 10, 11, 10, 11, 11]
    print(
        f"[{now_s()}] === BRANCH 3 [{name} n={n} UB={ub}]: 6x TTSA ({ttsa_secs:.0f}s) mix={tags} + {cp_secs:.0f}s CP-SAT ===",
        flush=True,
    )

    def rw(w_i):
        op = os.path.join(tio.WORK_DIR, f"_b3_{name}_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_b3_{name}_w{w_i}.json")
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
        f"all={[(r[0]['best'], r[2]) for r in res]} last_imp={res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s",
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
        else os.path.join(tio.WORK_DIR, f"_chk_b3_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, final_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_B3, exist_ok=True)
        tio.write_sched_file(final_rows, os.path.join(SAVED_B3, f"{name}_top0_{final_tr}.sched"))
        tio.write_sched_file(res[1][1], os.path.join(SAVED_B3, f"{name}_top1_{res[1][0]['best']}.sched"))

    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch3", "name": name, "n": n, "target_ub": ub,
        "ttsa_best": ttsa_best, "best_src": win_tag, "final": final_tr,
        "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "all_bests": [(r[0]["best"], r[2]) for r in res],
        "last_imp_sec": round(res[0][0]["last_imp_sec"], 1),
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": out_xml if is_win else None,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [B3 {name}]: {final_tr} vs {ub} | {st_s} | src={win_tag} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch3", targets=["GAL24", "GAL22", "GAL28", "GAL34", "GAL40"])
    wins = 0
    specs = [
        ("GAL24", False, 310001),
        ("GAL22", False, 320001),
        ("GAL28", True,  330001),
        ("GAL34", True,  340001),
        ("GAL40", True,  350001),
    ]
    for nm, p3m, sd in specs:
        rec = run_gal_one(nm, bmap[nm], p3m, sd)
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_h = (time.time() - t0) / 3600.0
    tio.log_pid("done", stage="branch3", wins=wins, count=len(specs), elapsed_hours=round(el_h, 2))
    print(f"[{now_s()}] === BRANCH 3 COMPLETE ({el_h:.2f}h): {wins}/{len(specs)} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
