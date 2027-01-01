#!/usr/bin/env python3
"""Stream-extract older Single-Cell DNA WCNFs and decode warm-start canonical trees from prior .sol files."""
import concurrent.futures
import glob
import json
import lzma
import os
import sys

BASE = "WORKSPACE/scans/2026-12-14-charlie-dna-older"
CH = "WORKSPACE/scans/2026-12-03-maxsat-charlie"

SPECS = {
    "52abf84a0c": (
        300,
        300,
        1618602591778776,
        1618861116452328,
        f"{CH}/wins/WIN_single-cell-dna-sequencing_52abf84a0c_1618602591778776.sol",
    ),
    "259e7a54b9": (
        500,
        100,
        731619153339515,
        732829487196577,
        f"{CH}/wins/WIN_single-cell-dna-sequencing_259e7a54b9_731619153339515.sol",
    ),
}


def extract_one(h10):
    N, M, ours_now, record, prior_sol = SPECS[h10]
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    NM = N * M
    TRI_START = NM + 1
    TRI_END = NM + 3 * (M * (M - 1) // 2)
    neg_pairs = []
    neg_to_mat = {}
    raw_softs = []
    nv = 0
    top = None
    nh = 0
    ns = 0
    first_tri_neg = None

    with lzma.open(inst, "rt") as f:
        for ln in f:
            s = ln.strip()
            if not s or s[0] == "c":
                continue
            if s[0] == "p":
                t = s.split()
                nv = max(nv, int(t[2]))
                if len(t) >= 5:
                    top = int(t[4])
                continue
            toks = s.split()
            lits = [int(x) for x in toks[1:-1]]
            for x in lits:
                ax = abs(x)
                if ax > nv:
                    nv = ax
            is_h = (toks[0] == "h") or (top is not None and int(toks[0]) >= top)
            if not is_h:
                ns += 1
                assert len(lits) == 1, f"{h10}: non-unit soft clause {toks}"
                raw_softs.append((int(toks[0]), lits[0]))
            else:
                nh += 1
                if len(lits) == 2 and lits[0] > 0 and lits[1] > 0:
                    a, b = lits[0], lits[1]
                    if a <= NM and b > TRI_END:
                        neg_pairs.append((a, b))
                        neg_to_mat[b] = a
                elif len(lits) == 3 and first_tri_neg is None and lits[0] < 0 and lits[1] < 0 and lits[2] < 0:
                    first_tri_neg = lits

    assert first_tri_neg == [-(NM + 1), -(NM + 2), -(NM + 3)], f"{h10}: unexpected tri var start {first_tri_neg}"

    c0 = [[0] * M for _ in range(N)]
    c1 = [[0] * M for _ in range(N)]
    for w, lit in raw_softs:
        v = abs(lit)
        if lit > 0:
            if v <= NM:
                c = (v - 1) // M
                m = (v - 1) % M
                c0[c][m] += w
            else:
                mv = neg_to_mat[v]
                c = (mv - 1) // M
                m = (mv - 1) % M
                c1[c][m] += w
        else:
            assert v <= NM, f"{h10}: negative soft lit > NM: {lit}"
            c = (v - 1) // M
            m = (v - 1) % M
            c1[c][m] += w

    # Load prior_sol, construct matrix B[c][m], verify direct matrix cost == ours_now
    val = {}
    with open(prior_sol, "r") as sf:
        for tok in sf.read().split():
            x = int(tok)
            val[abs(x)] = (x > 0)

    B = [[1 if val[c * M + m + 1] else 0 for m in range(M)] for c in range(N)]
    mat_cost = 0
    for c in range(N):
        for m in range(M):
            mat_cost += c1[c][m] if B[c][m] else c0[c][m]
    assert mat_cost == ours_now, f"{h10}: mat_cost {mat_cost} != ours_now {ours_now}"

    # Gusfield canonical parent tree over mutations 1..M (0=root)
    col_cells = [set(c for c in range(N) if B[c][m]) for m in range(M)]
    order = sorted(range(M), key=lambda m: (-len(col_cells[m]), m))
    parent = [0] * (M + 1)
    conflicts = 0
    for idx, m in enumerate(order):
        if not col_cells[m]:
            parent[m + 1] = 0
            continue
        p = 0
        for j in range(idx - 1, -1, -1):
            mp = order[j]
            if col_cells[m].issubset(col_cells[mp]):
                p = mp + 1
                break
        parent[m + 1] = p
        for j in range(idx):
            mp = order[j]
            inter = col_cells[m] & col_cells[mp]
            if inter and not col_cells[m].issubset(col_cells[mp]):
                conflicts += 1
    assert conflicts == 0, f"{h10}: conflicts={conflicts}"

    prob_path = f"{BASE}/tools/dna_{h10}.txt"
    with open(prob_path, "w") as out:
        out.write(f"{N} {M}\n")
        out.write(" ".join(str(parent[m + 1]) for m in range(M)) + "\n")
        for c in range(N):
            for m in range(M):
                if c0[c][m] or c1[c][m]:
                    out.write(f"{c} {m} {c0[c][m]} {c1[c][m]}\n")

    with open(f"{BASE}/tools/dna_{h10}_meta.json", "w") as mf:
        json.dump(
            {
                "h10": h10,
                "nv": nv,
                "N": N,
                "M": M,
                "ours_now": ours_now,
                "record": record,
                "nh": nh,
                "ns": ns,
                "TRI_START": TRI_START,
                "neg_pairs": neg_pairs,
                "inst": inst,
            },
            mf,
        )
    non_empty = sum(1 for s in col_cells if s)
    return (
        f"[{h10}] N={N} M={M} nv={nv} nh={nh} ns={ns} neg_pairs={len(neg_pairs)} "
        f"conflicts={conflicts} mat_cost={mat_cost} ours_now={ours_now} non_empty_cols={non_empty}/{M}"
    )


if __name__ == "__main__":
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(SPECS.keys())
    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as ex:
        for res in ex.map(extract_one, targets):
            print(res, flush=True)
