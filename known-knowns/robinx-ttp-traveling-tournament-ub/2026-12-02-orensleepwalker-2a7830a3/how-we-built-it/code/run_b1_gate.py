"""
B1 Step 0 Gate: Constructive 1D Randomized Parallel Beam Search (`beam_1d`) + 60s CP-SAT Polish
Targets: `LINE10` (n=10, UB=302, v4=304) and `LINE12` (n=12, UB=524, v4=530) (~12 min total).
(`scans/2026-11-28-ttp-charlie/run_b1_gate.py`)
"""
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

BEAM_1D = os.path.join(CHARLIE_DIR, "beam_1d")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def run_one(name: str, binfo: dict, beam_w: int, branch_k: int, noise: float, beam_secs: float, cpsat_secs: float, seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_b1_{name}.dist")
    sp = os.path.join(tio.WORK_DIR, f"_b1_{name}.sched")
    jp = os.path.join(tio.WORK_DIR, f"_b1_{name}.json")
    tio.write_dist_file(name, dp)
    if os.path.exists(sp):
        os.remove(sp)

    print(
        f"[{now_s()}] === B1 GATE [{name} n={n} UB={ub}]: beam_1d W={beam_w} K={branch_k} noise={noise} for {beam_secs:.0f}s ===",
        flush=True,
    )
    subprocess.run(
        [BEAM_1D, dp, str(beam_w), str(branch_k), f"{noise:.3f}", str(seed), f"{beam_secs:.1f}", sp, jp],
        check=True,
    )
    j = json.load(open(jp))
    raw_best = j["best"]
    print(
        f"[{now_s()}] [{name}] beam_1d raw_best={raw_best} ({raw_best - ub:+d}) "
        f"runs={j['completed_runs']}/{j['total_runs']} last_imp={j['last_imp_sec']:.1f}s/{j['elapsed_sec']:.1f}s",
        flush=True,
    )

    if raw_best <= 0 or not os.path.exists(sp):
        for p in (dp, sp, jp):
            if os.path.exists(p):
                os.remove(p)
        return {"name": name, "raw_best": -1, "final": -1, "win": False}

    rows = tio.read_sched_file(sp)
    pol_rows, _, final_tr = pol.polish_schedule_cpsat(name, rows, total_secs=cpsat_secs, workers=6, seed=seed + 77)
    print(f"[{now_s()}] [{name}] CP-SAT polish ({cpsat_secs:.0f}s): {raw_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_b1_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, pol_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win and os.path.exists(out_xml):
        os.remove(out_xml)
    for p in (dp, sp, jp):
        if os.path.exists(p):
            os.remove(p)

    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "b1_gate",
        "name": name,
        "n": n,
        "target_ub": ub,
        "beam_w": beam_w,
        "branch_k": branch_k,
        "raw_best": raw_best,
        "final": final_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "completed_runs": j["completed_runs"],
        "total_runs": j["total_runs"],
        "last_imp_sec": round(j["last_imp_sec"], 1),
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
    out_jsonl = os.path.join(tio.LOGS_DIR, "b1_gate.jsonl")
    tio.log_pid("start", stage="b1_gate", targets=["LINE10", "LINE12"])
    specs = [
        ("LINE10", 35000, 8, 0.35, 300.0, 60.0, 510001),
        ("LINE12", 25000, 8, 0.45, 300.0, 60.0, 520001),
    ]
    wins = 0
    for nm, bw, bk, ns, bsec, csec, sd in specs:
        rec = run_one(nm, bmap[nm], bw, bk, ns, bsec, csec, sd)
        if rec["win"]:
            wins += 1
        with open(out_jsonl, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    tio.log_pid("done", stage="b1_gate", wins=wins, count=len(specs))
    print(f"[{now_s()}] === B1 STEP 0 GATE COMPLETE: {wins}/{len(specs)} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
