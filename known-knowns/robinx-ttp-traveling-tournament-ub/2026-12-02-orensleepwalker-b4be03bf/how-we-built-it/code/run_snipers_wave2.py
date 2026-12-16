"""
Sniper Wave 2: Exact `CIRC38`-Winning Laser Sniper (`sh=2,3,4`, 1350s ttsa_v4 + 270s CP-SAT)
Targets: `CIRC24`, `CIRC32`, `LINE20`, `INCR18`
(`scans/2026-11-28-ttp-charlie/run_snipers_wave2.py`)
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

TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
TARGETS = ["CIRC24", "CIRC32", "LINE20", "INCR18"]


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def snipe_one(name: str, binfo: dict, base_seed: int, ttsa_secs: float = 1350.0, cpsat_secs: float = 270.0):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    dp = os.path.join(tio.WORK_DIR, f"_sw2_{name}.dist")
    tio.write_dist_file(name, dp)

    # Exact CIRC38 winning recipe: 3 workers on cfg=1 (sh=3, modes 10/10/11) + 3 on cfg=0,2,3 (sh=2,hR-2,4)
    cfgs = [
        (1, base_seed + 11, 10),
        (1, base_seed + 999, 10),
        (1, base_seed + 1777, 11),
        (0, base_seed + 2555, 10),
        (2, base_seed + 3333, 10),
        (3, base_seed + 4111, 10),
    ]
    in_files = []
    for w_i, (ci, sd, md) in enumerate(cfgs):
        sw_rows = rts.build_fresh_sweep_seed(name, D, n, ci)
        ip = os.path.join(tio.WORK_DIR, f"_sw2_{name}_in{w_i}.sched")
        tio.write_sched_file(sw_rows, ip)
        in_files.append(ip)

    def rw(w_i):
        ci, sd, md = cfgs[w_i]
        op = os.path.join(tio.WORK_DIR, f"_sw2_{name}_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_sw2_{name}_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        subprocess.run([TTSA_V4, dp, f"{ttsa_secs:.1f}", str(sd), str(md), op, jp, in_files[w_i]], check=True)
        return json.load(open(jp)), op, jp

    with ThreadPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(rw, range(6)))
    outs.sort(key=lambda z: z[0]["best"])
    bst, bop, _ = outs[0]
    ttsa_best = bst["best"]
    r1_in = tio.read_sched_file(bop)
    r2_in = tio.read_sched_file(outs[1][1])

    # Polish top 2 schedules with CP-SAT (65% / 35%)
    p1_rows, _, p1_tr = pol.polish_schedule_cpsat(name, r1_in, total_secs=cpsat_secs * 0.65, workers=6, seed=base_seed + 1)
    p2_rows, _, p2_tr = pol.polish_schedule_cpsat(name, r2_in, total_secs=cpsat_secs * 0.35, workers=6, seed=base_seed + 2)
    if p2_tr < p1_tr:
        pol_rows, final_tr = p2_rows, p2_tr
    else:
        pol_rows, final_tr = p1_rows, p1_tr

    is_win = (final_tr < ub)
    out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml") if is_win else os.path.join(tio.WORK_DIR, f"_chk_{name}_{final_tr}.xml")
    tio.sched_to_robinx_xml(name, pol_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win and os.path.exists(out_xml):
        os.remove(out_xml)

    for _, op, jp in outs:
        for p in (op, jp):
            if os.path.exists(p):
                os.remove(p)
    for p in in_files + [dp]:
        if os.path.exists(p):
            os.remove(p)

    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "snipers_wave2",
        "name": name,
        "n": n,
        "target_ub": ub,
        "ttsa_half": bst["half_best"],
        "ttsa_best": ttsa_best,
        "final": final_tr,
        "cpsat_gain": ttsa_best - final_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "seed_bests": [z[0]["best"] for z in outs],
        "last_imp_sec": bst["last_imp_sec"],
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": out_xml if is_win else None,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(
        f"[{now_s()}] [wave2 {name:7s} n={n:2d}] UB={ub:6d} | half={bst['half_best']:6d} -> "
        f"ttsa={ttsa_best:6d} -> cp={final_tr:6d} | {st_s} | seeds={rec['seed_bests'][:3]} "
        f"last_imp={bst['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s diff={ver['diff_pct']:.0f}% | {rec['wall_secs']:.1f}s",
        flush=True,
    )
    return rec


def main():
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    bmap = tio.load_board_map()
    out_jsonl = os.path.join(tio.LOGS_DIR, "snipers_wave2.jsonl")
    tio.log_pid("start", stage="snipers_wave2", targets=TARGETS)
    wins = 0
    for idx, nm in enumerate(TARGETS):
        rec = snipe_one(nm, bmap[nm], base_seed=8800000 + idx * 100003)
        if rec["win"]:
            wins += 1
        with open(out_jsonl, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    tio.log_pid("done", stage="snipers_wave2", wins=wins, count=len(TARGETS))
    print(f"\n[{now_s()}] === SNIPER WAVE 2 COMPLETE: {wins}/{len(TARGETS)} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
