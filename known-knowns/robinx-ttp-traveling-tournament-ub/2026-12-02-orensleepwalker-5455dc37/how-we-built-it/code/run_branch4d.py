"""
Junction-13 Branch 4d (`scans/2026-11-28-ttp-charlie/run_branch4d.py`, ~32 min experiment):
Half-Season `Beam-LNS` (Destroy-and-Repair):
  Alternately freezes `0..s_cut-1` on forward and time-reversed checkpoints (`s_cut in {R//2, R//3, 2*R//5}`),
  rebuilds ONLY the remaining 50%-67% of rounds with `W = 80,000` `beam_1d_lns`, and polishes top leaves with `v4`.
Targets:
  1. `LINE18` (n=18, UB=1,666, saved `1,688` +22 pts)
  2. `INCR12` (n=12, UB=3,008, saved `3,040` +32 pts)
  3. `LINE14` (n=14, UB=794, saved `796` +2 pts)
"""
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
import run_strike5 as rs5  # noqa: E402

BEAM_LNS = os.path.join(CHARLIE_DIR, "beam_1d_lns")
SAVED_4C = os.path.join(tio.WORK_DIR, "saved_branch4c")
SAVED_S6 = os.path.join(tio.WORK_DIR, "saved_strike6")
SAVED_4D = os.path.join(tio.WORK_DIR, "saved_branch4d")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch4d.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rev_sched(rows):
    return [list(reversed(r)) for r in rows]


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_4d_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_4D, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_4D, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_lns_target(name: str, binfo: dict, init_ckpt: str, beam_w: int, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    R = 2 * (n - 1)
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_4d_{name}.dist")
    tio.write_dist_file(name, dp)

    cur_rows = tio.read_sched_file(init_ckpt)
    cur_tr = pol.eval_sched_travel(D, cur_rows)
    start_tr = cur_tr
    print(f"[{now_s()}] === BRANCH 4d Beam-LNS [{name} n={n} R={R} UB={ub}]: start={cur_tr} ({cur_tr - ub:+d}) W={beam_w} ===", flush=True)

    # 4 alternating Half-Season Destroy-and-Repair passes: fwd R//2, rev R//2, fwd R//3, rev 2*R//5
    passes = [
        ("fwd_half", False, R // 2,       0.32, 95.0),
        ("rev_half", True,  R // 2,       0.32, 95.0),
        ("fwd_3rd",  False, R // 3,       0.35, 110.0),
        ("rev_40p",  True,  (2 * R) // 5, 0.35, 110.0),
    ]
    all_leaves = []
    seen_sigs = set()

    for pi, (lbl, do_rev, s_cut, ns, secs) in enumerate(passes):
        if cur_tr < ub:
            break
        src_rows = rev_sched(cur_rows) if do_rev else cur_rows
        in_p = os.path.join(tio.WORK_DIR, f"_4d_{name}_in_{pi}.sched")
        tio.write_sched_file(src_rows, in_p)
        pref = os.path.join(tio.WORK_DIR, f"_4d_{name}_p{pi}")
        jp = os.path.join(tio.WORK_DIR, f"_4d_{name}_p{pi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)

        subprocess.run(
            [BEAM_LNS, dp, str(beam_w), "8", f"{ns:.3f}", str(base_seed + pi * 1009), f"{secs:.1f}", str(ub), pref, jp, in_p, str(s_cut)],
            check=True,
        )
        j = json.load(open(jp))
        print(
            f"[{now_s()}] [{name}] pass {lbl} (cut={s_cut}/{R}): beam_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}",
            flush=True,
        )
        for li in range(j["n_saved"]):
            lp = f"{pref}_{li}.sched"
            lr = tio.read_sched_file(lp)
            if do_rev:
                lr = rev_sched(lr)
            ltr = pol.eval_sched_travel(D, lr)
            sig = tuple(tuple(row) for row in lr)
            if sig not in seen_sigs:
                seen_sigs.add(sig)
                all_leaves.append((ltr, lr))
            if ltr < cur_tr:
                cur_tr, cur_rows = ltr, lr
                print(f"[{now_s()}] [{name}] *** Beam-LNS DIRECT IMPROVEMENT: {cur_tr} ({cur_tr - ub:+d}) ***", flush=True)
            os.remove(lp)
        for p in (in_p, jp):
            if os.path.exists(p):
                os.remove(p)

    # Polish top 6 distinct Beam-LNS leaves with 240s 6x ttsa_v4!
    if cur_tr >= ub and all_leaves:
        all_leaves.sort(key=lambda z: z[0])
        top6 = all_leaves[:6]
        in_v4 = []
        for wi in range(6):
            ip = os.path.join(tio.WORK_DIR, f"_4d_{name}_v4in{wi}.sched")
            tio.write_sched_file(top6[wi % len(top6)][1], ip)
            in_v4.append(ip)
        res = rs5.run_v4_batch(dp, name, "4D", in_v4, [10, 11, 10, 11, 10, 11], secs=240.0, base_seed=base_seed + 9000)
        for ip in in_v4:
            if os.path.exists(ip):
                os.remove(ip)
        v4_tr = res[0][0]["best"]
        print(f"[{now_s()}] [{name}] 6-leaf Beam-LNS -> v4 (240s): best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res]}", flush=True)
        if v4_tr < cur_tr:
            cur_tr, cur_rows = v4_tr, res[0][1]

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, cur_rows, cur_tr, ub)
    gap = cur_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch4d", "name": name, "n": n, "target_ub": ub,
        "start_tr": start_tr, "final": cur_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1), "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [4d {name}]: {start_tr} -> {cur_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch4d", targets=["LINE18", "INCR12", "LINE14"])
    wins = 0
    specs = [
        ("LINE18", os.path.join(SAVED_4C, "LINE18_1688.sched"), 70000, 401001),
        ("INCR12", os.path.join(SAVED_S6, "INCR12_3040.sched"), 80000, 402001),
        ("LINE14", os.path.join(SAVED_S6, "LINE14_796.sched"),  80000, 403001),
    ]
    for nm, ck, bw, sd in specs:
        rec = run_lns_target(nm, bmap[nm], ck, bw, sd)
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="branch4d", wins=wins, count=len(specs), elapsed_mins=round(el_m, 1))
    print(f"[{now_s()}] === BRANCH 4d COMPLETE ({el_m:.1f}m): {wins}/{len(specs)} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
