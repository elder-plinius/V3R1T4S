#!/usr/bin/env python3
"""Dual-checker verifier (check2 + stream_check.py + gbdc.wcnfhash), banker & summary for 728e104ddd + P1 railway strike."""
import csv
import glob
import json
import lzma
import os
import re
import resource
import shutil
import subprocess
import threading

WS = "WORKSPACE"
SCANS = f"{WS}/scans"
BASE = f"{SCANS}/2026-12-22-charlie-728-p1rail"
R28 = f"{SCANS}/2026-12-14-charlie-R2-R8"
PY = f"{WS}/.venv-research/bin/python"
SUMMARY_PATH = f"{BASE}/logs/summary.json"
TSV_PATH = f"{BASE}/logs/results.tsv"
LOCK = threading.Lock()


def _find_inst(h10):
    z = sorted(glob.glob(f"{SCANS}/2026-12-17-andy-z296-zenodo/inst/{h10}*.wcnf.xz"))
    if z:
        return z[0]
    c = sorted(glob.glob(f"{SCANS}/2026-12-03-maxsat-charlie/inst/{h10}*.wcnf.xz"))
    assert c, f"Missing instance for {h10}"
    return c[0]


def _sp(rel):
    return f"{SCANS}/{rel}" if rel else None


ROWS = [
    ("P2", "ILP", "728e104ddd", "inductive-logic-programming-minimum-description-length", "XL", 7599291, 494, 502, _sp("2026-12-22-charlie-ilp-xl/sols/728e104ddd_502.sol.xz")),
    ("P1", "RAIL", "7e0aa11845", "railway-timetabling", "L", 3854064, 1051023, 1051059, _sp("2026-12-03-maxsat-charlie/wins/WIN_railway-timetabling_7e0aa11845_1051059.sol")),
    ("P1", "RAIL", "6ad341a037", "railway-timetabling", "XL", 5697062, 2015831, 2015918, _sp("2026-12-03-maxsat-charlie/wins/WIN_railway-timetabling_6ad341a037_2015918.sol")),
]

ROW_ORDER = [r[2] for r in ROWS]
ROW_META = {
    h: {
        "bin": b, "group": g, "h10": h, "family": fam, "size": sz,
        "nc": nc, "bar": bar, "old_ours": old, "seed_path": sp, "inst": _find_inst(h),
    }
    for b, g, h, fam, sz, nc, bar, old, sp in ROWS
}


def _write_tsv_unlocked(data):
    tmp = TSV_PATH + ".tmp"
    with open(tmp, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bin", "group", "h10", "size", "family", "nc", "bar", "old_ours", "best", "delta_vs_bar", "lb", "verdict", "best_solver", "witness", "checker", "notes"])
        for h in ROW_ORDER:
            r = data[h]
            w.writerow([
                r["bin"], r["group"], h, r["size"], r["family"], r["nc"],
                r["bar"], r["old_ours"], r["best"], r["best"] - r["bar"],
                "" if r["lb"] is None else int(r["lb"]),
                r["verdict"], r.get("best_solver") or "",
                r.get("witness") or "", r.get("checker") or "",
                r.get("notes") or "",
            ])
    os.replace(tmp, TSV_PATH)


def _save_unlocked(data):
    tmp = SUMMARY_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp, SUMMARY_PATH)
    _write_tsv_unlocked(data)


def ensure_summary():
    with LOCK:
        if os.path.exists(SUMMARY_PATH):
            with open(SUMMARY_PATH) as f:
                data = json.load(f)
            if not os.path.exists(TSV_PATH):
                _write_tsv_unlocked(data)
            return data
        data = {
            h: {
                "bin": ROW_META[h]["bin"],
                "group": ROW_META[h]["group"],
                "size": ROW_META[h]["size"],
                "family": ROW_META[h]["family"],
                "nc": ROW_META[h]["nc"],
                "bar": ROW_META[h]["bar"],
                "old_ours": ROW_META[h]["old_ours"],
                "best": ROW_META[h]["old_ours"],
                "lb": None,
                "verdict": "NOT_STARTED",
                "best_solver": "",
                "witness": "",
                "checker": "",
                "notes": "",
            }
            for h in ROW_ORDER
        }
        _save_unlocked(data)
        return data


def load_summary():
    return ensure_summary()


def best_saved_path(h10):
    sols = glob.glob(f"{BASE}/sols/{h10}_*.sol.xz")
    if sols:
        sols.sort(key=lambda p: int(p.rsplit("_", 1)[1].split(".")[0]))
        return sols[0]
    return ROW_META[h10]["seed_path"]


def mark_started(h10):
    with LOCK:
        with open(SUMMARY_PATH) as f:
            data = json.load(f)
        r = data[h10]
        if r["verdict"] == "NOT_STARTED":
            r["verdict"] = "HELD"
            _save_unlocked(data)


def verify_and_bank(h10, sol_path, solver_label="", is_opt=False, lb=None):
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    m = ROW_META[h10]
    inst, fam, bar, old_ours = m["inst"], m["family"], m["bar"], m["old_ours"]
    r1 = subprocess.run(
        ["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{R28}/code/check2", sol_path],
        capture_output=True, text=True, timeout=240,
    ).stdout.strip()
    r2 = subprocess.run(
        [PY, "-I", f"{R28}/code/stream_check.py", inst, sol_path],
        capture_output=True, text=True, timeout=360,
    ).stdout.strip()
    rh = subprocess.run(
        [PY, "-I", "-c", f"import gbdc, os; print(gbdc.wcnfhash('{inst}') == os.path.basename('{inst}')[:-8])"],
        capture_output=True, text=True, timeout=90,
    ).stdout.strip()
    m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
    m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
    assert m1 and m2 and int(m1[1]) == int(m2[1]) and rh == "True", f"Verify err {h10}: {r1} | {r2} | {rh}"
    cost = int(m1[1])

    banked_xz = None
    with LOCK:
        with open(SUMMARY_PATH) as f:
            data = json.load(f)
        row = data[h10]
        if lb is not None and (row["lb"] is None or int(lb) > row["lb"]):
            row["lb"] = int(lb)
        if is_opt and (row["lb"] is None or cost > row["lb"]):
            row["lb"] = cost

        should_bank = cost < row["best"]
        if should_bank:
            sol_xz = f"{BASE}/sols/{h10}_{cost}.sol.xz"
            with open(sol_path, "rb") as f_in, lzma.open(sol_xz, "wb") as g_out:
                shutil.copyfileobj(f_in, g_out)
            for old in glob.glob(f"{BASE}/sols/{h10}_*.sol.xz"):
                if os.path.abspath(old) != os.path.abspath(sol_xz):
                    os.remove(old)
            banked_xz = sol_xz
            row["witness"] = sol_xz
            row["checker"] = f"check2: {r1} | stream: {r2} | hash True"
            row["best"] = cost
            row["best_solver"] = solver_label

            if cost < bar:
                win_xz = f"{BASE}/wins/WIN_{fam}_{h10}_{cost}.sol.xz"
                shutil.copy2(sol_xz, win_xz)
                for old_w in glob.glob(f"{BASE}/wins/WIN_*_{h10}_*.sol.xz"):
                    if os.path.abspath(old_w) != os.path.abspath(win_xz):
                        os.remove(old_w)
                row["witness"] = win_xz
                print(f"[BANK {h10}] WON cost={cost} (old={old_ours}, bar={bar}, delta={cost-bar:+d}) via {solver_label}", flush=True)
            else:
                print(f"[BANK {h10}] IMPROVED cost={cost} (old={old_ours}, bar={bar}, delta={cost-bar:+d}) via {solver_label}", flush=True)
            print(f"  check2: {r1}", flush=True)
            print(f"  stream: {r2} | hash True", flush=True)

        if row["best"] < bar:
            row["verdict"] = "WON"
        elif row["best"] < old_ours:
            row["verdict"] = "IMPROVED"
        elif row["verdict"] == "NOT_STARTED":
            row["verdict"] = "HELD"

        _save_unlocked(data)
    return cost, banked_xz


def append_note(h10, note):
    if not note:
        return
    with LOCK:
        with open(SUMMARY_PATH) as f:
            data = json.load(f)
        row = data[h10]
        row["notes"] = (row.get("notes", "") + "; " + note).lstrip("; ")
        _save_unlocked(data)
