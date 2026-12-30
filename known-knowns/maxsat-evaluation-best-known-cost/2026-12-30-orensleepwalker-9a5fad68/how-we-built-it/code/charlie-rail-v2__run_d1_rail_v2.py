#!/usr/bin/env python3
"""Orchestrator for the 3-lever D1 railway-timetabling attack (f891f51339, 7e0aa11845, 6ad341a037).
Spawns rail_v2_worker.py in an isolated subprocess per row (5 cores max, RLIMIT_AS=7 GiB, RLIMIT_CORE=0).
Dual-verifies every improvement (check2 + stream_check.py + gbdc.wcnfhash == True).
Keeps orig_seed_sol strictly separate from best_sol so reviewer benchmarks always run from the true bar seed!
"""
import csv
import datetime
import glob
import json
import lzma
import os
import re
import resource
import shutil
import subprocess
import sys
import time

WS = "WORKSPACE"
SCANS = f"{WS}/scans"
BASE = f"{SCANS}/2026-12-27-charlie-d1-rail-v2"
R28 = f"{SCANS}/2026-12-14-charlie-R2-R8"
CLAIM = f"{WS}/runs/2026-12-22-2006-maxsat-railway5/claim"
PY = f"{WS}/.venv-research/bin/python"

WORKER = f"{BASE}/tools/rail_v2_worker.py"
REV_ILS = f"{SCANS}/2026-12-23-charlie-p1-panelback/tools/rail_rev_ils"

WORK = f"{BASE}/work"
LOGS = f"{BASE}/logs"
SOLS = f"{BASE}/sols"
WINS = f"{BASE}/wins"
LOG_PATH = f"{LOGS}/run.log"
STATE_PATH = f"{LOGS}/state.json"
TSV_PATH = f"{LOGS}/results.tsv"

WORKERS = 5
MEM_MB = 7168
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
T_LAUNCH = time.time()

ROWS = [
    {"h10": "f891f51339", "full": "f891f513398f55ca8de1bd6bf72753c8", "name": "SingleDay_15_weighted", "target": 3628936, "l2_budget": 900,  "l1_milp": 360},
    {"h10": "7e0aa11845", "full": "7e0aa11845ef1a9ca9a4dde2109e4fca", "name": "MultiDay_3_weighted",   "target": 1050362, "l2_budget": 1100, "l1_milp": 0},
    {"h10": "6ad341a037", "full": "6ad341a03765d944df57fa97b9500846", "name": "MultiDay_4_weighted",   "target": 2014534, "l2_budget": 1100, "l1_milp": 0},
]
for _r in ROWS:
    _r["inst"] = f"{CLAIM}/data/inst/{_r['full']}.wcnf.xz"
    _r["orig_seed"] = f"{SCANS}/2026-12-27-andy-overnight/rows/{_r['h10']}/best.sol"
ROW_MAP = {r["h10"]: r for r in ROWS}

STATE = {
    r["h10"]: {
        "h10": r["h10"], "name": r["name"], "target": r["target"],
        "orig_seed_cost": None, "orig_seed_sol": r["orig_seed"],
        "best_cost": None, "delta": None, "won": False, "proven_opt": False,
        "verdict": "NOT_STARTED", "best_solver": "", "best_sol": "",
        "reviewer_ils_cost": None, "meta": None, "checker": "",
    }
    for r in ROWS
}


def now_s():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%SZ")


def log(msg):
    line = f"[{now_s()}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a") as f:
        f.write(line + "\n")


def avail_ram_mb():
    try:
        with open("/proc/meminfo") as f:
            for ln in f:
                if ln.startswith("MemAvailable:"):
                    return int(ln.split()[1]) / 1024.0
    except Exception:
        pass
    return -1.0


def make_preexec(mem_mb=MEM_MB):
    def _pre():
        try:
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            lim = int(mem_mb) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
        except Exception:
            pass
    return _pre


def save_state():
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(STATE, f, indent=2)
    os.replace(tmp, STATE_PATH)
    tmp_t = TSV_PATH + ".tmp"
    with open(tmp_t, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["h10", "name", "target", "best_cost", "delta", "won", "proven_opt", "verdict", "reviewer_ils_cost", "best_solver", "best_sol"])
        for r in ROWS:
            s = STATE[r["h10"]]
            w.writerow([s["h10"], s["name"], s["target"], s["best_cost"] or "",
                        "" if s["delta"] is None else s["delta"],
                        s["won"], s["proven_opt"], s["verdict"],
                        "" if s["reviewer_ils_cost"] is None else s["reviewer_ils_cost"],
                        s["best_solver"], s["best_sol"]])
    os.replace(tmp_t, TSV_PATH)


def verify_file(h10, sol_path):
    inst = ROW_MAP[h10]["inst"]
    r1 = subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{R28}/code/check2", sol_path],
                        capture_output=True, text=True, timeout=240, preexec_fn=make_preexec(3072)).stdout.strip()
    r2 = subprocess.run([PY, "-I", f"{R28}/code/stream_check.py", inst, sol_path],
                        capture_output=True, text=True, timeout=300, preexec_fn=make_preexec(3072)).stdout.strip()
    rh = subprocess.run([PY, "-I", "-c", f"import gbdc, os; print(gbdc.wcnfhash('{inst}') == os.path.basename('{inst}')[:-8])"],
                        capture_output=True, text=True, timeout=90, preexec_fn=make_preexec(2048)).stdout.strip()
    m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
    m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
    assert m1 and m2 and int(m1[1]) == int(m2[1]) and rh == "True", f"Verify FAIL {h10}: {r1} | {r2} | {rh}"
    return int(m1[1]), f"check2: {r1} | stream: {r2} | hash True"


def normalize_to_v(src_sol, out_v):
    with open(src_sol) as fi, open(out_v, "w") as fo:
        s = fi.read().strip()
        if not s.startswith("v "):
            s = "v " + s
        fo.write(s + "\n")


def normalize_to_plain(src_sol, out_p):
    with open(src_sol) as fi, open(out_p, "w") as fo:
        s = fi.read().strip()
        if s.startswith("v "):
            s = s[2:].strip()
        fo.write(s + "\n")


def bank_if_best(h10, sol_plain, label, is_opt=False):
    cost, chk = verify_file(h10, sol_plain)
    s = STATE[h10]
    if is_opt:
        s["proven_opt"] = True
    if s["best_cost"] is None or cost < s["best_cost"]:
        bx = f"{SOLS}/{h10}_{cost}.sol.xz"
        with open(sol_plain, "rb") as fi, lzma.open(bx, "wb") as go:
            shutil.copyfileobj(fi, go)
        for old in glob.glob(f"{SOLS}/{h10}_*.sol.xz"):
            if os.path.abspath(old) != os.path.abspath(bx):
                os.remove(old)
        s["best_cost"] = cost
        s["delta"] = cost - s["target"]
        s["won"] = (cost < s["target"])
        s["best_solver"] = label
        s["best_sol"] = bx
        s["checker"] = chk
        if s["won"]:
            wx = f"{WINS}/WIN_railway-timetabling_{h10}_{cost}.sol.xz"
            shutil.copy2(bx, wx)
            for ow in glob.glob(f"{WINS}/WIN_railway-timetabling_{h10}_*.sol.xz"):
                if os.path.abspath(ow) != os.path.abspath(wx):
                    os.remove(ow)
            s["best_sol"] = wx
            s["verdict"] = "PROVEN_OPT_WIN" if s["proven_opt"] else "WON"
            log(f"[BANK {h10}] *** WON *** cost={cost} (target={s['target']}, d={s['delta']:+d}) via {label}")
        elif s["proven_opt"]:
            s["verdict"] = "PROVEN_OPT_TIE" if cost == s["target"] else "PROVEN_OPT"
            log(f"[BANK {h10}] PROVEN_OPT cost={cost} (target={s['target']}, d={s['delta']:+d}) via {label}")
        else:
            s["verdict"] = "HELD"
            log(f"[BANK {h10}] BEST cost={cost} (target={s['target']}, d={s['delta']:+d}) via {label}")
    elif is_opt:
        s["verdict"] = "PROVEN_OPT_WIN" if s["won"] else ("PROVEN_OPT_TIE" if s["best_cost"] == s["target"] else "PROVEN_OPT")
    save_state()
    return cost


def run_row(r):
    h10 = r["h10"]
    log(f"\n====== D1 RAIL-V2 {h10} ({r['name']}, target<{r['target']}, ram_avail={avail_ram_mb():.0f}MB) ======")
    orig_plain = f"{WORK}/{h10}_orig_plain.sol"
    normalize_to_plain(r["orig_seed"], orig_plain)
    seed_cost, _ = verify_file(h10, orig_plain)
    STATE[h10]["orig_seed_cost"] = seed_cost
    bank_if_best(h10, orig_plain, "orig_seed")
    log(f"[{h10}] orig_seed={r['orig_seed']} cost={seed_cost} VALID")

    out_sol = f"{WORK}/{h10}_best.sol"
    meta_json = f"{LOGS}/{h10}_meta.json"
    highs_log = f"{LOGS}/{h10}_highs.log"
    w_log = f"{LOGS}/{h10}_worker.log"
    for p in (out_sol, out_sol + ".tmp"):
        if os.path.exists(p):
            os.remove(p)

    cmd = [
        PY, "-u", WORKER,
        h10, r["full"], r["inst"], orig_plain, out_sol, WORK, meta_json,
        "--l2-budget", str(r["l2_budget"]),
        "--l1-milp-secs", str(r["l1_milp"]),
        "--workers", str(WORKERS),
        "--seed", "20261227",
        "--highs-log", highs_log,
    ]
    tmo = r["l2_budget"] + r["l1_milp"] + 600.0
    t0 = time.time()
    with open(w_log, "w") as lf:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, preexec_fn=make_preexec(MEM_MB))
        for ln in p.stdout:
            lf.write(ln)
            lf.flush()
            if any(k in ln for k in ("LOAD ", "L1_", "L3_", "L2_DROP", "L2_PROG", "L2_DONE", "DONE", "ERR")):
                log(f"[{h10}] {ln.strip()}")
        try:
            rc = p.wait(timeout=tmo)
        except subprocess.TimeoutExpired:
            p.terminate()
            try:
                rc = p.wait(timeout=15)
            except subprocess.TimeoutExpired:
                p.kill()
                rc = -999
    dt = time.time() - t0
    log(f"[{h10}] worker finished rc={rc} dt={dt:.1f}s ram_avail={avail_ram_mb():.0f}MB")

    is_opt = False
    if os.path.exists(meta_json):
        meta = json.load(open(meta_json))
        STATE[h10]["meta"] = meta
        if meta.get("l1") and meta["l1"].get("milp_is_opt"):
            is_opt = True
        save_state()

    if os.path.exists(out_sol) and os.path.getsize(out_sol) > 0:
        bank_if_best(h10, out_sol, "rail_v2_worker", is_opt=is_opt)
    elif is_opt:
        STATE[h10]["proven_opt"] = True
        STATE[h10]["verdict"] = "PROVEN_OPT_TIE" if STATE[h10]["best_cost"] == STATE[h10]["target"] else "PROVEN_OPT"
        save_state()

    # If we WON, polish winning solution AND run reviewer benchmark from the TRUE orig_seed!
    if STATE[h10]["won"]:
        pol_in_v = f"{WORK}/{h10}_pol_in.sol"
        pol_out_v = f"{WORK}/{h10}_pol_out.sol"
        pol_plain = f"{WORK}/{h10}_pol_plain.sol"
        try:
            with lzma.open(STATE[h10]["best_sol"], "rt") as fi, open(pol_in_v, "w") as fo:
                s = fi.read().strip()
                fo.write(("" if s.startswith("v ") else "v ") + s + "\n")
            subprocess.run([REV_ILS, r["inst"], pol_in_v, "180", "801", pol_out_v],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                           timeout=240, preexec_fn=make_preexec(3000))
            if os.path.exists(pol_out_v) and os.path.getsize(pol_out_v) > 0:
                normalize_to_plain(pol_out_v, pol_plain)
                bank_if_best(h10, pol_plain, "rail_v2_worker+rev_ils180")
        finally:
            for p in (pol_in_v, pol_out_v, pol_plain):
                if os.path.exists(p): os.remove(p)

        # Reviewer benchmark from TRUE orig_seed (never overwritten!)
        rev_in_v = f"{WORK}/{h10}_rev_in.sol"
        rev_out_v = f"{WORK}/{h10}_rev_out.sol"
        rev_plain = f"{WORK}/{h10}_rev_plain.sol"
        try:
            normalize_to_v(r["orig_seed"], rev_in_v)
            subprocess.run([REV_ILS, r["inst"], rev_in_v, "180", "802", rev_out_v],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                           timeout=240, preexec_fn=make_preexec(3000))
            if os.path.exists(rev_out_v) and os.path.getsize(rev_out_v) > 0:
                normalize_to_plain(rev_out_v, rev_plain)
                rcost, _ = verify_file(h10, rev_plain)
                STATE[h10]["reviewer_ils_cost"] = rcost
                save_state()
                log(f"[{h10}] reviewer_ils180 from TRUE orig_seed={seed_cost} reached {rcost} VALID")
        finally:
            for p in (rev_in_v, rev_out_v, rev_plain):
                if os.path.exists(p): os.remove(p)

    # Clean per-row scratch
    for p in glob.glob(f"{WORK}/{h10}_*") + glob.glob(f"{WORK}/pert_*"):
        try:
            os.remove(p)
        except OSError:
            pass
    s = STATE[h10]
    log(f"[{h10}] ROW_END verdict={s['verdict']} best={s['best_cost']} target={s['target']} d={s['delta']} solver={s['best_solver']}")


def main():
    os.makedirs(WORK, exist_ok=True)
    os.makedirs(LOGS, exist_ok=True)
    os.makedirs(SOLS, exist_ok=True)
    os.makedirs(WINS, exist_ok=True)
    save_state()
    log(f"=== START D1 RAIL-V2 (3-lever attack: f891f51339, 7e0aa11845, 6ad341a037; 5 cores, <7 GiB RAM) ===")
    for r in ROWS:
        try:
            run_row(r)
        except Exception as e:
            log(f"[{r['h10']}] ROW ERROR: {e}")
    dt = time.time() - T_LAUNCH
    won_n = sum(1 for r in ROWS if STATE[r["h10"]]["won"])
    log(f"\n=== D1 RAIL-V2 DONE in {dt:.1f}s ({dt/60:.1f}m) | won={won_n}/3 ===")
    for r in ROWS:
        s = STATE[r["h10"]]
        log(f"  {s['h10']} {s['verdict']:15s} best={s['best_cost']} target={s['target']} d={s['delta']} solver={s['best_solver']}")


if __name__ == "__main__":
    main()
