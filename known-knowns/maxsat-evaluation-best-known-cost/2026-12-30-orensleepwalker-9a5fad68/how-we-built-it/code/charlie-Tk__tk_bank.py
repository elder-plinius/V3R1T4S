#!/usr/bin/env python3
"""Dual-checker verifier (check2 + stream_check.py + gbdc.wcnfhash) and win/sol banker for 2026-12-15 Tk (4c1825b8c1)."""
import glob
import lzma
import os
import re
import resource
import shutil
import subprocess
import sys

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-Tk"
RMW = f"{WS}/scans/2026-12-14-charlie-railway-mwds"
CH = f"{WS}/scans/2026-12-03-maxsat-charlie"
R28 = f"{WS}/scans/2026-12-14-charlie-R2-R8"
PY = f"{WS}/.venv-research/bin/python"

sys.path.insert(0, f"{RMW}/tools")
import rail_bank

ROW_META = {
    "4c1825b8c1": ("railway-timetabling", 25426),
}


def best_saved_cost(h10="4c1825b8c1"):
    sols = glob.glob(f"{BASE}/sols/{h10}_*.sol.xz")
    wins = glob.glob(f"{BASE}/wins/WIN_*_{h10}_*.sol.xz")
    cands = [int(p.rsplit("_", 1)[1].split(".")[0]) for p in (sols + wins)]
    return min(cands) if cands else None


def is_won(h10="4c1825b8c1"):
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


def bank_is(is_path, prefix, h10="4c1825b8c1"):
    aux_path = f"{prefix}_aux.bin"
    csr_path = f"{prefix}.csr"
    n_soft, n_vars, aux_pos = rail_bank.load_aux(aux_path)
    verts = rail_bank.read_is(is_path)
    rail_bank.verify_is_on_csr(csr_path, verts)
    cost = n_soft - len(verts)
    cur = best_saved_cost(h10)
    if cur is not None and cost >= cur:
        return cost
    assign = [False] * (n_vars + 1)
    sel = [False] * n_soft
    for v in verts:
        sel[v] = True
        assign[v + 1] = True
    for ai, plist in enumerate(aux_pos):
        val = False
        for u in plist:
            if sel[u]:
                val = True
                break
        assign[n_soft + 1 + ai] = val

    sol_tmp = f"{BASE}/work/{h10}_{cost}_{os.getpid()}.sol"
    try:
        with open(sol_tmp, "w") as f:
            f.write(" ".join(str(i if assign[i] else -i) for i in range(1, n_vars + 1)) + "\n")
        verify_and_bank(h10, cost, sol_tmp)
        return cost
    finally:
        if os.path.exists(sol_tmp):
            os.remove(sol_tmp)
