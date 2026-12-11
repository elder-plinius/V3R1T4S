"""
Junction-13 Branch 2 + Adaptive Branch 2a (`scans/2026-11-28-ttp-charlie/run_branch2.py`):
Tests our brand-new `beam_circ` (`B1-CIRC` + Half-Season `Beam-LNS-CIRC` with exact O(n) circular CVRP(k=3) LB):
  - Branch 2: Constructive `B1-CIRC` (3 diverse noise batches -> top 6 leaves -> 240s 6x ttsa_v4 + 60s CP-SAT)
    on `CIRC20` (7.75%), `CIRC18` (6.73%), `CIRC16` (6.15%), `CIRC14` (4.76%), and `CIRC22` (Tier 1C untouched, 8.72%!).
  - Branch 2a (remaining time up to hard deadline): Half-Season `Beam-LNS-CIRC` (`beam_circ` with prefix cut)
    on the top closest non-won survivors within <= 3.0% of UB!

Strict hard deadline passed via CLI arg `max_secs` (never overruns the 7.0h overnight budget!).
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

BEAM_CIRC = os.path.join(CHARLIE_DIR, "beam_circ")
SAVED_B2 = os.path.join(tio.WORK_DIR, "saved_branch2")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch2.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rev_sched(rows):
    return [list(reversed(r)) for r in rows]


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_b2_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_B2, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_B2, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_b2_one(name: str, binfo: dict, beam_w: int, branch_k: int, noises: list, batch_secs: float, v4_secs: float, cp_secs: float, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_b2_{name}.dist")
    tio.write_dist_file(name, dp)

    print(
        f"[{now_s()}] === BRANCH 2 [{name} n={n} UB={ub}]: {len(noises)}x W={beam_w} beam_circ noises={noises} ({batch_secs:.0f}s ea) ===",
        flush=True,
    )
    all_leaves = []
    seen_sigs = set()
    best_tr = 10**18
    best_rows = None

    for bi, ns in enumerate(noises):
        pref = os.path.join(tio.WORK_DIR, f"_b2_{name}_b{bi}")
        jp = os.path.join(tio.WORK_DIR, f"_b2_{name}_b{bi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)
        subprocess.run(
            [BEAM_CIRC, dp, str(beam_w), str(branch_k), f"{ns:.3f}", str(base_seed + bi * 1009), f"{batch_secs:.1f}", str(ub), pref, jp],
            check=True,
        )
        j = json.load(open(jp))
        print(
            f"[{now_s()}] [{name}] batch {bi} (noise={ns}): raw_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}",
            flush=True,
        )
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
        in_v4 = []
        for wi in range(6):
            ip = os.path.join(tio.WORK_DIR, f"_b2_{name}_in{wi}.sched")
            tio.write_sched_file(top6[wi % len(top6)][1], ip)
            in_v4.append(ip)
        res = rs5.run_v4_batch(dp, name, "B2", in_v4, [10, 11, 10, 11, 10, 11], secs=v4_secs, base_seed=base_seed + 9000)
        for ip in in_v4:
            if os.path.exists(ip):
                os.remove(ip)
        v4_tr = res[0][0]["best"]
        print(f"[{now_s()}] [{name}] 6-leaf v4 ({v4_secs:.0f}s) best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res]}", flush=True)
        best_tr, best_rows = v4_tr, res[0][1]
        if best_tr >= ub and cp_secs > 0:
            p_r, _, p_tr = pol.polish_schedule_cpsat(name, best_rows, total_secs=cp_secs, workers=6, seed=base_seed + 999)
            print(f"[{now_s()}] [{name}] CP-SAT ({cp_secs:.0f}s): {v4_tr} -> {p_tr} ({p_tr - ub:+d})", flush=True)
            if p_tr < best_tr:
                best_tr, best_rows = p_tr, p_r

    if os.path.exists(dp):
        os.remove(dp)

    if best_rows is None:
        return {"tag": "branch2", "name": name, "n": n, "target_ub": ub, "final": -1, "win": False, "delta": 999999, "delta_pct": 999.0, "wall_secs": round(time.time() - t0, 1)}

    is_win, win_xml, ver = bank_or_save(name, best_rows, best_tr, ub)
    gap = best_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch2", "name": name, "n": n, "target_ub": ub,
        "final": best_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1), "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
        "ckpt": None if is_win else os.path.join(SAVED_B2, f"{name}_{best_tr}.sched"),
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [B2 {name}]: {best_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_b2a_lns(name: str, binfo: dict, init_ckpt: str, beam_w: int, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    R = 2 * (n - 1)
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_b2a_{name}.dist")
    tio.write_dist_file(name, dp)

    cur_rows = tio.read_sched_file(init_ckpt)
    cur_tr = pol.eval_sched_travel(D, cur_rows)
    start_tr = cur_tr
    print(f"[{now_s()}] === BRANCH 2a Beam-LNS-CIRC [{name} n={n} UB={ub}]: start={cur_tr} ({cur_tr - ub:+d}) W={beam_w} ===", flush=True)

    passes = [
        ("fwd_half", False, R // 2,       0.32, 95.0),
        ("rev_half", True,  R // 2,       0.32, 95.0),
        ("fwd_3rd",  False, R // 3,       0.36, 110.0),
        ("rev_40p",  True,  (2 * R) // 5, 0.36, 110.0),
    ]
    all_leaves = []
    seen_sigs = set()
    for pi, (lbl, do_rev, s_cut, ns, secs) in enumerate(passes):
        if cur_tr < ub:
            break
        src_rows = rev_sched(cur_rows) if do_rev else cur_rows
        in_p = os.path.join(tio.WORK_DIR, f"_b2a_{name}_in_{pi}.sched")
        tio.write_sched_file(src_rows, in_p)
        pref = os.path.join(tio.WORK_DIR, f"_b2a_{name}_p{pi}")
        jp = os.path.join(tio.WORK_DIR, f"_b2a_{name}_p{pi}.json")
        for old_f in glob.glob(f"{pref}_*.sched"):
            os.remove(old_f)
        subprocess.run(
            [BEAM_CIRC, dp, str(beam_w), "8", f"{ns:.3f}", str(base_seed + pi * 1009), f"{secs:.1f}", str(ub), pref, jp, in_p, str(s_cut)],
            check=True,
        )
        j = json.load(open(jp))
        print(f"[{now_s()}] [{name}] {lbl} (cut={s_cut}/{R}): beam_best={j['best']} top={j['top_costs']} runs={j['completed_runs']}/{j['total_runs']}", flush=True)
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
                print(f"[{now_s()}] [{name}] *** Beam-LNS-CIRC DIRECT IMPROVEMENT: {cur_tr} ({cur_tr - ub:+d}) ***", flush=True)
            os.remove(lp)
        for p in (in_p, jp):
            if os.path.exists(p):
                os.remove(p)

    if cur_tr >= ub and all_leaves:
        all_leaves.sort(key=lambda z: z[0])
        top6 = all_leaves[:6]
        in_v4 = []
        for wi in range(6):
            ip = os.path.join(tio.WORK_DIR, f"_b2a_{name}_v4in{wi}.sched")
            tio.write_sched_file(top6[wi % len(top6)][1], ip)
            in_v4.append(ip)
        res = rs5.run_v4_batch(dp, name, "B2A", in_v4, [10, 11, 10, 11, 10, 11], secs=240.0, base_seed=base_seed + 9000)
        for ip in in_v4:
            if os.path.exists(ip):
                os.remove(ip)
        v4_tr = res[0][0]["best"]
        print(f"[{now_s()}] [{name}] 6-leaf Beam-LNS-CIRC -> v4 (240s): best={v4_tr} ({v4_tr - ub:+d}) all={[r[0]['best'] for r in res]}", flush=True)
        if v4_tr < cur_tr:
            cur_tr, cur_rows = v4_tr, res[0][1]

    if os.path.exists(dp):
        os.remove(dp)

    is_win, win_xml, ver = bank_or_save(name, cur_rows, cur_tr, ub)
    gap = cur_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "branch2a", "name": name, "n": n, "target_ub": ub,
        "start_tr": start_tr, "final": cur_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1), "win_xml": win_xml,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [B2a {name}]: {start_tr} -> {cur_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    max_secs = float(sys.argv[1]) if len(sys.argv) > 1 else 9600.0
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch2", max_secs=max_secs)
    wins = 0
    b2_recs = []

    def rem():
        return max_secs - (time.time() - t0)

    def record(rec):
        nonlocal wins
        if rec.get("win"):
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    print(f"[{now_s()}] #################### BRANCH 2: B1-CIRC SWEEP (budget={max_secs/60:.1f}m) ####################", flush=True)
    specs = [
        # (name, W, K, noises, batch_secs, v4_secs, cp_secs, seed)
        ("CIRC20", 30000, 6, [0.26, 0.34, 0.42], 240.0, 240.0, 60.0, 210001),
        ("CIRC18", 40000, 6, [0.26, 0.34, 0.42], 240.0, 240.0, 60.0, 220001),
        ("CIRC16", 45000, 8, [0.26, 0.34, 0.42], 210.0, 240.0, 60.0, 230001),
        ("CIRC14", 60000, 8, [0.26, 0.34, 0.42], 210.0, 240.0, 60.0, 240001),
        ("CIRC22", 25000, 6, [0.26, 0.34, 0.42], 240.0, 240.0, 60.0, 250001),
    ]
    for nm, bw, bk, ns, bsec, v4s, cps, sd in specs:
        need = len(ns) * bsec + v4s + cps + 60.0
        if rem() < need:
            print(f"[{now_s()}] [BUDGET] Stopping Branch 2 before {nm} (rem={rem():.0f}s < {need:.0f}s)", flush=True)
            break
        rec = run_b2_one(nm, bmap[nm], bw, bk, ns, bsec, v4s, cps, sd)
        record(rec)
        b2_recs.append(rec)

    # Adaptive Branch 2a: Half-Season Beam-LNS-CIRC on closest non-won survivors (<= 3.5% gap)
    survivors = [r for r in b2_recs if not r["win"] and r.get("ckpt") and r["delta_pct"] <= 3.5]
    survivors.sort(key=lambda r: r["delta_pct"])
    if survivors and rem() > 750.0:
        print(f"[{now_s()}] #################### BRANCH 2a: BEAM-LNS-CIRC SURVIVORS (rem={rem()/60:.1f}m) ####################", flush=True)
        for idx, sr in enumerate(survivors):
            if rem() < 750.0:
                break
            bw = 80000 if sr["n"] <= 16 else 65000
            rec = run_b2a_lns(sr["name"], bmap[sr["name"]], sr["ckpt"], bw, 280001 + idx * 1009)
            record(rec)

    el_h = (time.time() - t0) / 3600.0
    tio.log_pid("done", stage="branch2", wins=wins, elapsed_hours=round(el_h, 2))
    print(f"[{now_s()}] === BRANCH 2/2a COMPLETE ({el_h:.2f}h): {wins} NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
