"""
6-Core Staggered Diagonal P_3 Solver for `n = 6m + 4` (`15` Tier 1 + `5` Tier 2 rows)
(`scans/2026-11-28-ttp-charlie/run_staggered_p3.py`)

Architecture (`100%` Fresh Starts — ZERO record XMLs read):
  1. Generates `6` diverse `v == 0` Staggered Diagonal P_3 schedules (`s = (3m + p + p') mod 6Q`)
     varying `apex_pos`, `rev_order`, `flip_all`, and cluster-order permutations / `sh`.
  2. Runs all `6` `ttsa_v4` C++ workers in parallel (`mode=10` gentle ratchet on top 3 + `mode=11`
     wider escape waves on next 3) to break out of the canonical `K_Q` macro-symmetry and fix `apex`.
  3. Polishes the top 2 schedules with `6`-worker OR-Tools CP-SAT (`solve_k_teams_full_season` +
     `solve_global_swaphomes`).
  4. Dual-verifies (`ttp_check.py` + `RobinX`) and banks every strict `< target_ub` world record!
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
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

TTSA_BIN = os.path.join(CHARLIE_DIR, "ttsa_v4")

TIER1_6M4 = [
    "LINE28", "INCR40", "LINE40", "CIRC40", "CIRC28",
    "INCR34", "CIRC34", "LINE34", "INCR28",
    "CIRC22", "INCR22", "LINE22", "INCR16", "LINE16", "LINE10",
]
TIER2_6M4 = ["GAL34", "GAL40", "GAL28", "GAL22", "NFL28"]


def _run_ttsa(args):
    dp, secs, seed, mode, ip, op, jp = args
    cmd = [TTSA_BIN, dp, f"{secs:.2f}", str(seed), str(mode), op, jp, ip]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ttsa_v4 failed: {proc.stderr[-200:]}")
    return json.load(open(jp)), op


def solve_p3_instance(name: str, binfo: dict, ttsa_secs: float, cpsat_secs: float, base_seed: int, tag: str):
    t0 = time.time()
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    os.makedirs(tio.WINS_DIR, exist_ok=True)
    os.makedirs(tio.LOGS_DIR, exist_ok=True)

    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    n = binfo["n"]
    dp = os.path.join(tio.WORK_DIR, f"{name}_{tag}.dist")
    tio.write_dist_file(name, dp)

    # Build candidate `v == 0` Staggered P_3 starts across diverse apex positions & orientations
    if name.startswith("LINE") or name.startswith("INCR"):
        ap_list = [n - 1, n // 2, 0, max(1, n // 3), min(n - 2, (2 * n) // 3), n // 2]
    else:
        ap_list = [(k * n) // 6 for k in range(6)]

    cands = []
    for k in range(6):
        rows, tr, ok, vc = sp3.build_staggered_p3(
            D, n, apex_pos=ap_list[k], rev_order=(k % 2 == 1), flip_all=(k >= 3), polish_swaphomes=True
        )
        cands.append((vc, tr, rows, k))
    cands.sort(key=lambda z: (z[0], z[1]))
    best_t0 = cands[0][1]

    # Top 2 starts get 2 workers each (mode=10 gentle + mode=11 escape); next 2 get 1 worker each!
    selected = [
        (cands[0][2], 10),
        (cands[0][2], 11),
        (cands[1][2], 10),
        (cands[1][2], 11),
        (cands[2][2], 10),
        (cands[3][2], 11),
    ]

    tasks = []
    cleanup = [dp]
    for w_i, (s_rows, mode) in enumerate(selected):
        sd = base_seed + w_i * 10007
        ip = os.path.join(tio.WORK_DIR, f"{name}_{tag}_in{w_i}.sched")
        op = os.path.join(tio.WORK_DIR, f"{name}_{tag}_w{w_i}.sched")
        jp = os.path.join(tio.WORK_DIR, f"{name}_{tag}_w{w_i}.json")
        tio.write_sched_file(s_rows, ip)
        if os.path.exists(op):
            os.remove(op)
        cleanup.extend([ip, op, jp])
        tasks.append((dp, ttsa_secs, sd, mode, ip, op, jp))

    with ProcessPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(_run_ttsa, tasks))

    valids = [(st, sp) for st, sp in outs if st["best"] > 0 and os.path.exists(sp)]
    valids.sort(key=lambda z: z[0]["best"])
    best_st, best_sp = valids[0]
    ttsa_best = best_st["best"]
    ttsa_half = best_st["half_best"]
    seed_bests = [st["best"] for st, _ in valids]
    best_rows = tio.read_sched_file(best_sp)

    if cpsat_secs > 1.0:
        pol_rows, _, final_tr = pol.polish_schedule_cpsat(name, best_rows, total_secs=cpsat_secs, workers=6, seed=base_seed + 1)
    else:
        pol_rows, final_tr = best_rows, ttsa_best

    for p in cleanup:
        if os.path.exists(p):
            os.remove(p)

    ub = binfo["target_ub"]
    is_win = (final_tr < ub)
    out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml") if is_win else os.path.join(tio.WORK_DIR, f"_chk_{name}_{final_tr}.xml")
    tio.sched_to_robinx_xml(name, pol_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win and os.path.exists(out_xml):
        os.remove(out_xml)

    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": tag,
        "name": name,
        "n": n,
        "target_ub": ub,
        "p3_t0": best_t0,
        "ttsa_half": ttsa_half,
        "ttsa_best": ttsa_best,
        "final": final_tr,
        "cpsat_gain": ttsa_best - final_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "seed_bests": seed_bests,
        "last_imp_sec": best_st["last_imp_sec"],
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": out_xml if is_win else None,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** FULL WIN ({gap:+d}) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(
        f"[{tag} {name:7s} n={n:2d}] UB={ub:7d} | t0={best_t0:7d} -> half={ttsa_half:7d} -> "
        f"ttsa={ttsa_best:7d} -> cp={final_tr:7d} | {st_s} | seeds={seed_bests[:3]} "
        f"last_imp={best_st['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s diff={ver['diff_pct']:.0f}% | {rec['wall_secs']:.1f}s",
        flush=True,
    )
    return rec


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--instances", type=str, required=True)
    parser.add_argument("--ttsa-secs", type=float, default=150.0)
    parser.add_argument("--cpsat-secs", type=float, default=60.0)
    parser.add_argument("--seed", type=int, default=7100001)
    parser.add_argument("--tag", type=str, default="p3")
    parser.add_argument("--out-jsonl", type=str, required=True)
    args = parser.parse_args()

    bmap = tio.load_board_map()
    names = [x.strip() for x in args.instances.split(",") if x.strip()]
    tio.log_pid("start", stage=args.tag, count=len(names))
    wins = 0
    for idx, nm in enumerate(names):
        rec = solve_p3_instance(nm, bmap[nm], args.ttsa_secs, args.cpsat_secs, args.seed + idx * 100003, args.tag)
        if rec["win"]:
            wins += 1
        with open(args.out_jsonl, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    tio.log_pid("done", stage=args.tag, wins=wins, count=len(names))
    print(f"=== [{args.tag}] Finished {len(names)} instances: {wins}/{len(names)} FULL WINS ===", flush=True)


if __name__ == "__main__":
    main()
