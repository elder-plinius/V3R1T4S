#!/usr/bin/env python3
"""Reconstruct, verify with check2 + stream_check.py + gbdc.wcnfhash, and bank best DNA solution."""
import glob, json, lzma, os, re, shutil, subprocess, sys

BASE = "WORKSPACE/scans/2026-12-14-charlie-xai-dna"
DNA_INST = "WORKSPACE/scans/2026-12-14-andy-dna-bin/inst"
R28 = "WORKSPACE/scans/2026-12-14-charlie-R2-R8"
PY = "WORKSPACE/.venv-research/bin/python"

def bank_one(h10, out_txt):
    meta = json.load(open(f"{BASE}/tools/dna_{h10}_meta.json"))
    nv, N, M, bar, TRI_START, neg_pairs = meta["nv"], meta["N"], meta["M"], meta["bar"], meta["TRI_START"], meta["neg_pairs"]
    lines = open(out_txt).read().splitlines()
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
            if B[c][m]: mask |= (1 << c)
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

    sol_path = f"{BASE}/work/{h10}_{rep_cost}.sol"
    with open(sol_path, "w") as f:
        f.write(" ".join(str(i if assign[i] else -i) for i in range(1, nv + 1)) + "\n")

    inst = glob.glob(f"{DNA_INST}/{h10}*.wcnf.xz")[0]
    r1 = subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{R28}/code/check2", sol_path], capture_output=True, text=True).stdout.strip()
    r2 = subprocess.run([PY, "-I", f"{R28}/code/stream_check.py", inst, sol_path], capture_output=True, text=True).stdout.strip()
    rh = subprocess.run([PY, "-I", "-c", f"import gbdc, os; print(gbdc.wcnfhash('{inst}') == os.path.basename('{inst}')[:-8])"], capture_output=True, text=True).stdout.strip()
    print(f"[{h10}] cost={rep_cost} bar={bar} ({'WIN' if rep_cost < bar else 'MISS'})")
    print("  check2:", r1)
    print("  stream_check:", r2, "hash_ok=" + rh)
    m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
    m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
    assert m1 and m2 and int(m1[1]) == rep_cost and int(m2[1]) == rep_cost and rh == "True"

    prev_saved = [int(p.rsplit("_", 1)[1].split(".")[0]) for p in glob.glob(f"{BASE}/sols/{h10}_*.sol.xz")]
    if not prev_saved or rep_cost < min(prev_saved):
        sol_xz = f"{BASE}/sols/{h10}_{rep_cost}.sol.xz"
        with open(sol_path, "rb") as f, lzma.open(sol_xz, "wb") as g:
            shutil.copyfileobj(f, g)
        print("  BANKED SOL:", sol_xz)
        if rep_cost < bar:
            win_xz = f"{BASE}/wins/WIN_single-cell-dna-sequencing_{h10}_{rep_cost}.sol.xz"
            shutil.copy(sol_xz, win_xz)
            print("  >>> BANKED WIN:", win_xz)
    os.remove(sol_path)

if __name__ == "__main__":
    bank_one(sys.argv[1], sys.argv[2])
PY
