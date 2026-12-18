#!/usr/bin/env python3
"""Shared dual-checker verifier (check2 + stream_check.py + gbdc.wcnfhash) and win/sol banker for 2026-12-15 overnight."""
import calendar
import glob
import lzma
import os
import re
import resource
import shutil
import subprocess
import sys

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-overnight"
CH = f"{WS}/scans/2026-12-03-maxsat-charlie"
R28 = f"{WS}/scans/2026-12-14-charlie-R2-R8"
PY = f"{WS}/.venv-research/bin/python"

# Hardcap 09:30 AM local = 07:30Z -> hard solver stop 09:15 AM local = 07:15Z
SOLVER_DEADLINE_UTC = float(calendar.timegm((2026, 12, 15, 7, 15, 0)))

ROW_META = {
    # Priority 1 & 2: R4
    "a9bd49d81d": ("interpretable-rule-based-classifiers", 509),
    "7c9444a229": ("interpretable-rule-based-classifiers", 59),
    "d65e49e03a": ("interpretable-rule-based-classifiers", 74),
    "b3dac30ce7": ("interpretable-rule-based-classifiers", 136),
    "6bc865b176": ("interpretable-rule-based-classifiers", 113),
    "39c6ace4e0": ("interpretable-rule-based-classifiers", 133),
    # Priority 3: R9
    "4c1825b8c1": ("railway-timetabling", 25434),
    "88a7c40956": ("xai-mindset", 244),
    "c621bcb28b": ("xai-mindset", 244),
    "2228134d6a": ("xai-mindset", 513),
    "02a100f8d9": ("minimum-weight-dominating-set", 11163601),
    "c11072a5d2": ("large-graph-community-detection", 52467),
    # Priority 4: R2a
    "8f584c205b": ("parametric-role-based-access-control-maintenance", 37060),
    "cc28e0c9dc": ("parametric-role-based-access-control-maintenance", 53308),
    "42be37d6ac": ("parametric-role-based-access-control-maintenance", 65840),
    "8598f3ee63": ("parametric-role-based-access-control-maintenance", 196053),
    "8512fdbd5d": ("parametric-role-based-access-control-maintenance", 175952),
}


def best_saved_cost(h10):
    sols = glob.glob(f"{BASE}/sols/{h10}_*.sol.xz")
    wins = glob.glob(f"{BASE}/wins/WIN_*_{h10}_*.sol.xz")
    cands = [int(p.rsplit("_", 1)[1].split(".")[0]) for p in (sols + wins)]
    return min(cands) if cands else None


def is_won(h10):
    return len(glob.glob(f"{BASE}/wins/WIN_*_{h10}_*.sol.xz")) > 0


def verify_and_bank(h10, expected_cost, sol_path):
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    family, to_beat = ROW_META[h10]
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]

    r1 = subprocess.run(
        ["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{R28}/code/check2", sol_path],
        capture_output=True,
        text=True,
    ).stdout.strip()
    r2 = subprocess.run(
        [PY, "-I", f"{R28}/code/stream_check.py", inst, sol_path],
        capture_output=True,
        text=True,
    ).stdout.strip()
    rh = subprocess.run(
        [PY, "-I", "-c", f"import gbdc, os; print(gbdc.wcnfhash('{inst}') == os.path.basename('{inst}')[:-8])"],
        capture_output=True,
        text=True,
    ).stdout.strip()

    is_win = expected_cost < to_beat
    print(f"[BANK {h10}] cost={expected_cost} to_beat={to_beat} ({'WIN' if is_win else 'SOL'})", flush=True)
    print(f"  check2: {r1}", flush=True)
    print(f"  stream: {r2} | hash_ok={rh}", flush=True)

    m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
    m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
    assert m1 and m2 and int(m1[1]) == expected_cost and int(m2[1]) == expected_cost and rh == "True", (
        f"Verification failed for {h10}: expected={expected_cost} | c1={r1} | c2={r2} | rh={rh}"
    )

    prev_saved = [int(p.rsplit("_", 1)[1].split(".")[0]) for p in glob.glob(f"{BASE}/sols/{h10}_*.sol.xz")]
    if not prev_saved or expected_cost < min(prev_saved):
        sol_xz = f"{BASE}/sols/{h10}_{expected_cost}.sol.xz"
        with open(sol_path, "rb") as f, lzma.open(sol_xz, "wb") as g:
            shutil.copyfileobj(f, g)
        for old in glob.glob(f"{BASE}/sols/{h10}_*.sol.xz"):
            if os.path.abspath(old) != os.path.abspath(sol_xz):
                os.remove(old)
        print(f"  >>> BANKED SOL: {sol_xz}", flush=True)
        if is_win:
            win_xz = f"{BASE}/wins/WIN_{family}_{h10}_{expected_cost}.sol.xz"
            shutil.copy(sol_xz, win_xz)
            for old_w in glob.glob(f"{BASE}/wins/WIN_*_{h10}_*.sol.xz"):
                if os.path.abspath(old_w) != os.path.abspath(win_xz):
                    os.remove(old_w)
            print(f"  >>> BANKED WIN: {win_xz}", flush=True)
    return expected_cost


if __name__ == "__main__":
    verify_and_bank(sys.argv[1], int(sys.argv[2]), sys.argv[3])
