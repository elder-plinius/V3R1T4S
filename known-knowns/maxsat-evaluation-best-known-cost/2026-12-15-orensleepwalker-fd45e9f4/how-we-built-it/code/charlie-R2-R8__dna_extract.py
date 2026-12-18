#!/usr/bin/env python3
"""Stream-extract a Single-Cell DNA WCNF into compact binary/text data for dna_phylo_solver, and verify exact 1:1 round-trip against saved .sol."""
import glob, json, lzma, os, subprocess, sys

BASE = "WORKSPACE/scans/2026-12-14-charlie-R2-R8"
CH = "WORKSPACE/scans/2026-12-03-maxsat-charlie"
PY = "WORKSPACE/.venv-research/bin/python"

def extract_one(h10, N, M, saved_sol, verify_roundtrip=True):
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    NM = N * M
    TRI_START = NM + 1
    TRI_END = NM + 3 * (M * (M - 1) // 2)
    neg_pairs = []      # (mat_var, neg_var)
    neg_to_mat = {}
    softs = {}          # mat_var -> (w, obs_val)

    # First verify our formula on first cell (cells 0..N-1 have identical structure)
    raw_softs = []

    with lzma.open(inst, "rt") as f:
        top = None
        nv = 0
        for ln in f:
            s = ln.strip()
            if not s or s[0] == "c": continue
            if s[0] == "p":
                t = s.split()
                nv = int(t[2]); top = int(t[4]); continue
            toks = s.split()
            w = int(toks[0])
            lits = [int(x) for x in toks[1:-1]]
            if w < top:
                raw_softs.append((w, lits[0]))
            elif len(lits) == 2:
                if lits[0] > 0 and lits[1] > 0:
                    a, b = lits[0], lits[1]
                    if a <= NM and b > TRI_END:
                        neg_pairs.append((a, b))
                        neg_to_mat[b] = a

    for w, v in raw_softs:
        if v <= NM:
            softs[v] = (w, 1)
        else:
            softs[neg_to_mat[v]] = (w, 0)

    print(f"[{h10}] nv={nv} N={N} M={M} softs={len(softs)} neg_pairs={len(neg_pairs)}")
    # Save compact matrix problem file for C++
    c0 = [[0] * M for _ in range(N)]
    c1 = [[0] * M for _ in range(N)]
    for v, (w, obs) in softs.items():
        c = (v - 1) // M
        m = (v - 1) % M
        if obs == 1:
            c0[c][m] = w
        else:
            c1[c][m] = w

    # Decode saved_sol into matrix B and canonical parent[1..M] tree!
    val = {}
    for tok in open(saved_sol).read().split():
        x = int(tok); val[abs(x)] = (x > 0)
    B = [[1 if val[c * M + m + 1] else 0 for m in range(M)] for c in range(N)]

    # Verify B is conflict-free! And construct Gusfield canonical tree over mutations 1..M (0=root)
    col_cells = [set(c for c in range(N) if B[c][m]) for m in range(M)]
    # Sort mutations by descending support size (break ties by id)
    order = sorted(range(M), key=lambda m: (-len(col_cells[m]), m))
    parent = [0] * (M + 1)  # 1-indexed mutations (node = m+1)
    conflicts = 0
    for idx, m in enumerate(order):
        if not col_cells[m]:
            parent[m + 1] = 0
            continue
        p = 0
        # Find smallest superset placed before idx
        for j in range(idx - 1, -1, -1):
            mp = order[j]
            if col_cells[m].issubset(col_cells[mp]):
                p = mp + 1
                break
        parent[m + 1] = p
        # Check no partial overlap with any placed column
        for j in range(idx):
            mp = order[j]
            inter = col_cells[m] & col_cells[mp]
            if inter and not col_cells[m].issubset(col_cells[mp]):
                conflicts += 1
    print(f"  saved_sol conflicts={conflicts} non_empty_cols={sum(1 for s in col_cells if s)}/{M}")

    prob_path = f"{BASE}/tools/dna_{h10}.txt"
    with open(prob_path, "w") as out:
        out.write(f"{N} {M}\n")
        for m in range(M):
            out.write(f"{parent[m + 1]}" + ("\n" if m + 1 == M else " "))
        for c in range(N):
            for m in range(M):
                if c0[c][m] or c1[c][m]:
                    out.write(f"{c} {m} {c0[c][m]} {c1[c][m]}\n")

    json.dump({"nv": nv, "N": N, "M": M, "TRI_START": TRI_START, "neg_pairs": neg_pairs},
              open(f"{BASE}/tools/dna_{h10}_meta.json", "w"))

    if verify_roundtrip:
        reconstructed = reconstruct_sol(h10, B, nv, N, M, TRI_START, neg_pairs, f"{BASE}/tools/dna_{h10}_rt.sol")
        r1 = subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{BASE}/code/check2", reconstructed], capture_output=True, text=True).stdout.strip()
        r2 = subprocess.run([PY, "-I", f"{BASE}/code/stream_check.py", inst, reconstructed], capture_output=True, text=True).stdout.strip()
        print("  check2:", r1)
        print("  stream_check:", r2)

def reconstruct_sol(h10, B, nv, N, M, TRI_START, neg_pairs, out_path):
    assign = [False] * (nv + 1)
    for c in range(N):
        base = c * M + 1
        for m in range(M):
            assign[base + m] = bool(B[c][m])
    # Compute pair indicators: (j1, j2) -> 3 vars: (0,1), (1,0), (1,1)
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
            assign[idx] = bool((~m1) & m2)      # (False, True) = (0, 1)
            assign[idx + 1] = bool(m1 & (~m2))  # (True, False) = (1, 0)
            assign[idx + 2] = bool(m1 & m2)     # (True, True)  = (1, 1)
            idx += 3
    for a, b in neg_pairs:
        assign[b] = not assign[a]
    with open(out_path, "w") as f:
        f.write(" ".join(str(i if assign[i] else -i) for i in range(1, nv + 1)) + "\n")
    return out_path

if __name__ == "__main__":
    h = sys.argv[1]
    specs = {
        "fcb898bbb6": (500, 100, f"{CH}/wins/WIN_single-cell-dna-sequencing_fcb898bbb6_944870895419373.sol"),
        "ebbfbaaa32": (500, 100, f"{CH}/wins/WIN_single-cell-dna-sequencing_ebbfbaaa32_654600555779814.sol"),
        "8fb439367e": (300, 300, f"{CH}/wins/WIN_single-cell-dna-sequencing_8fb439367e_2047740209821782.sol"),
        "b136c5b771": (300, 300, f"{CH}/wins/WIN_single-cell-dna-sequencing_b136c5b771_3147461898148226.sol"),
    }
    N, M, s = specs[h]
    extract_one(h, N, M, s, verify_roundtrip=(len(sys.argv) < 3 or sys.argv[2] != "no"))
PY
