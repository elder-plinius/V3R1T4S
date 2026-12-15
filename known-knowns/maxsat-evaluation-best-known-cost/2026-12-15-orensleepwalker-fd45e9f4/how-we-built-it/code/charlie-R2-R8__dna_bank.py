#!/usr/bin/env python3
"""Reconstruct full .sol from dna_phylo_v2 output, verify with check2 + stream_check.py, and bank into sols/ and wins/."""
import glob, json, lzma, os, re, shutil, subprocess, sys

BASE = "WORKSPACE/scans/2026-12-14-charlie-R2-R8"
CH = "WORKSPACE/scans/2026-12-03-maxsat-charlie"
PY = "WORKSPACE/.venv-research/bin/python"

def main():
    h10, out_txt = sys.argv[1], sys.argv[2]
    plan = {o["h10"]: o for o in json.load(open(f"{BASE}/plan.json"))}
    o = plan[h10]
    bar = int(o["bar"])
    ours = int(o["ours"])
    meta = json.load(open(f"{BASE}/tools/dna_{h10}_meta.json"))
    nv, N, M, TRI_START, neg_pairs = meta["nv"], meta["N"], meta["M"], meta["TRI_START"], meta["neg_pairs"]

    lines = open(out_txt).read().splitlines()
    rep_cost = int(lines[0].strip())
    parent = [0] + [int(x) for x in lines[1].split()]
    home = [int(x) for x in lines[2].split()]
    assert len(parent) == M + 1 and len(home) == N

    # Build ancestor matrix B[c][m]: cell c has mut m iff m is on path root -> home[c]
    B = [[0] * M for _ in range(N)]
    for c in range(N):
        u = home[c]
        steps = 0
        while u > 0:
            B[c][u - 1] = 1
            u = parent[u]
            steps += 1
            assert steps <= M + 1, "cycle detected"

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
                mask |= (1 << c)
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

    sol_path = f"{BASE}/tools/dna_{h10}_{rep_cost}.sol"
    with open(sol_path, "w") as f:
        f.write(" ".join(str(i if assign[i] else -i) for i in range(1, nv + 1)) + "\n")

    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    r1 = subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{BASE}/code/check2", sol_path], capture_output=True, text=True).stdout.strip()
    r2 = subprocess.run([PY, "-I", f"{BASE}/code/stream_check.py", inst, sol_path], capture_output=True, text=True).stdout.strip()
    print("check2:", r1)
    print("stream_check:", r2)
    m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
    m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
    assert m1 and m2 and int(m1[1]) == rep_cost and int(m2[1]) == rep_cost, "verification mismatch"

    # Check existing best saved
    prev_saved = [int(p.rsplit("_", 1)[1].split(".")[0]) for p in glob.glob(f"{BASE}/sols/{h10}_*.sol.xz")]
    best_prev = min([ours] + prev_saved)
    if rep_cost < best_prev or rep_cost < bar:
        sol_xz = f"{BASE}/sols/{h10}_{rep_cost}.sol.xz"
        with open(sol_path, "rb") as f, lzma.open(sol_xz, "wb") as g:
            shutil.copyfileobj(f, g)
        print("BANKED SOL:", sol_xz)
        if rep_cost < bar:
            win_xz = f"{BASE}/wins/WIN_{o['family']}_{h10}_{rep_cost}.sol.xz"
            shutil.copy(sol_xz, win_xz)
            print("BANKED WIN:", win_xz)
    else:
        print(f"No improvement over {best_prev} (got {rep_cost})")

if __name__ == "__main__":
    main()
PY
