#!/usr/bin/env python3
"""Reconstruct, verify with check2 + stream_check.py + gbdc.wcnfhash, and bank best DNA solution."""
import glob
import json
import lzma
import os
import re
import shutil
import subprocess
import sys

BASE = "WORKSPACE/scans/2026-12-14-charlie-dna-older"
R28 = "WORKSPACE/scans/2026-12-14-charlie-R2-R8"
PY = "WORKSPACE/.venv-research/bin/python"


def bank_one(h10, out_txt):
    with open(f"{BASE}/tools/dna_{h10}_meta.json") as mf:
        meta = json.load(mf)
    nv = meta["nv"]
    N = meta["N"]
    M = meta["M"]
    ours_now = meta["ours_now"]
    TRI_START = meta["TRI_START"]
    neg_pairs = meta["neg_pairs"]
    inst = meta["inst"]

    with open(out_txt) as tf:
        lines = tf.read().splitlines()
    rep_cost = int(lines[0].strip())
    parent = [0] + [int(x) for x in lines[1].split()]
    home = [int(x) for x in lines[2].split()]
    assert len(parent) == M + 1 and len(home) == N

    B = [[0] * M for _ in range(N)]
    for c in range(N):
        u = home[c]
        steps = 0
        while u > 0:
            B[c][u - 1] = 1
            u = parent[u]
            steps += 1
            assert steps <= M + 1

    assign = [False] * (nv + 1)
    for c in range(N):
        base = c * M + 1
        for m in range(M):
            assign[base + m] = bool(B[c][m])
    col_masks = [0] * M
    for m in range(M):
        mask = 0
        for c in range(N):
            if B[c][m]:
                mask |= 1 << c
        col_masks[m] = mask
    idx = TRI_START
    for j1 in range(M):
        m1 = col_masks[j1]
        for j2 in range(j1 + 1, M):
            m2 = col_masks[j2]
            assign[idx] = bool((~m1) & m2)
            assign[idx + 1] = bool(m1 & (~m2))
            assign[idx + 2] = bool(m1 & m2)
            idx += 3
    for a, b in neg_pairs:
        assign[b] = not assign[a]

    sol_path = f"{BASE}/work/{h10}_{rep_cost}_{os.getpid()}.sol"
    with open(sol_path, "w") as f:
        f.write(" ".join(str(i if assign[i] else -i) for i in range(1, nv + 1)) + "\n")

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

    improved = rep_cost < ours_now
    print(f"[{h10}] cost={rep_cost} ours_now={ours_now} ({'IMPROVED' if improved else 'NO_GAIN'})", flush=True)
    print(f"  check2: {r1}", flush=True)
    print(f"  stream_check: {r2} | hash_ok={rh}", flush=True)

    m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
    m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
    assert m1 and m2 and int(m1[1]) == rep_cost and int(m2[1]) == rep_cost and rh == "True", (
        f"Verification failed for {h10}: c1={r1}, c2={r2}, rh={rh}"
    )

    prev_saved = [int(p.rsplit("_", 1)[1].split(".")[0]) for p in glob.glob(f"{BASE}/sols/{h10}_*.sol.xz")]
    if not prev_saved or rep_cost < min(prev_saved):
        sol_xz = f"{BASE}/sols/{h10}_{rep_cost}.sol.xz"
        with open(sol_path, "rb") as f, lzma.open(sol_xz, "wb") as g:
            shutil.copyfileobj(f, g)
        print(f"  BANKED SOL: {sol_xz}", flush=True)
        if improved:
            win_xz = f"{BASE}/wins/WIN_single-cell-dna-sequencing_{h10}_{rep_cost}.sol.xz"
            shutil.copy(sol_xz, win_xz)
            for old_win in glob.glob(f"{BASE}/wins/WIN_single-cell-dna-sequencing_{h10}_*.sol.xz"):
                if os.path.abspath(old_win) != os.path.abspath(win_xz):
                    os.remove(old_win)
            print(f"  >>> BANKED WIN: {win_xz}", flush=True)
    os.remove(sol_path)
    return rep_cost


if __name__ == "__main__":
    bank_one(sys.argv[1], sys.argv[2])
