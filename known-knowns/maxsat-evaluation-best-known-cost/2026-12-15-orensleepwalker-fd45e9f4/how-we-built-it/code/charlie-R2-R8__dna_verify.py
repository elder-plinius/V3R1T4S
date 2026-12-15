#!/usr/bin/env python3
"""Stream-decode a 3-gamete Perfect Phylogeny DNA WCNF and verify 1:1 round-trip on saved .sol."""
import glob, json, lzma, os, subprocess, sys
from collections import defaultdict

BASE = "WORKSPACE/scans/2026-12-14-charlie-R2-R8"
CH = "WORKSPACE/scans/2026-12-03-maxsat-charlie"
PY = "WORKSPACE/.venv-research/bin/python"

def inspect_and_verify(h10, sol_path):
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    neg_of = {}      # x -> aux (~x) via binary [x, aux], [-x, -aux]
    tri_vars = {}    # (j1, j2) -> [b11, b01, b10]
    tri_pairs = {}   # var -> (lit1, lit2, sign_triplet)
    softs = {}       # var -> (w, orig_val_is_1)
    max_mat_var = 0
    stride = None
    top = None
    nv = 0

    with lzma.open(inst, "rt") as f:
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
                assert len(lits) == 1 and lits[0] > 0
                v = lits[0]
                if v in neg_of:
                    # soft is on ~x -> observed matrix entry was 0 (penalty w if flipped to 1)
                    softs[neg_of[v]] = (w, 0)
                else:
                    # soft is on x -> observed matrix entry was 1 (penalty w if flipped to 0)
                    softs[v] = (w, 1)
            elif len(lits) == 2:
                a, b = abs(lits[0]), abs(lits[1])
                neg_of[a] = b; neg_of[b] = a
            elif len(lits) == 3:
                if all(x < 0 for x in lits):
                    # [-b11, -b01, -b10]
                    pass
                else:
                    # Wait: examine exact order of vars for pair (j1, j2) in cell 0 or first occurrence!
                    x1, x2, aux = lits
                    if aux > max_mat_var: max_mat_var = max(max_mat_var, abs(x1), abs(x2))
                    if aux not in tri_pairs:
                        # sign pattern: (-x1,-x2,+aux) => both 1 -> b11
                        # (+x1,-x2,+aux) => x1=0,x2=1 -> b01
                        # (-x1,+x2,+aux) => x1=1,x2=0 -> b10
                        tri_pairs[aux] = (abs(x1), abs(x2), (x1 < 0, x2 < 0))
    print(f"=== {h10}: nv={nv} softs={len(softs)} neg_pairs={len(neg_of)//2} tri_aux={len(tri_pairs)} ===")
    # Determine M (mutations) and N (cells) from max tri_var or first cell
    first_aux = sorted(tri_pairs.keys())[:6]
    for a in first_aux:
        print("  aux", a, tri_pairs[a])

    # Load saved .sol
    val = {}
    for tok in open(sol_path).read().split():
        x = int(tok); val[abs(x)] = (x > 0)

    # Check if every aux var and neg var in saved .sol matches exact formula!
    bad_neg = sum(1 for a, b in neg_of.items() if val[a] == val[b])
    print("  bad_neg in saved sol:", bad_neg)

    # Infer (c1, c2) columns and N cells
    # Actually just inspect first 10 tri_pairs and check cost of softs directly!
    s_cost = 0
    for mv, (w, obs) in softs.items():
        if val[mv] != bool(obs):
            s_cost += w
    print(f"  recomputed soft cost from mat vars only: {s_cost}")

inspect_and_verify("fcb898bbb6", f"{CH}/wins/WIN_single-cell-dna-sequencing_fcb898bbb6_944870895419373.sol")
inspect_and_verify("8fb439367e", f"{CH}/wins/WIN_single-cell-dna-sequencing_8fb439367e_2047740209821782.sol")
PY
