#!/usr/bin/env python3
"""Reconstruct full 269,181-var solution from work/dblp_giant_best.txt and verify/bank via r9_bank."""
import os
import resource
import sys
import numpy as np

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-R9-finish"
WORK = f"{BASE}/work"
sys.path.insert(0, f"{BASE}/tools")
import r9_bank


def reconstruct_and_bank(best_txt=f"{WORK}/dblp_giant_best.txt", map_npz=f"{WORK}/dblp_map.npz"):
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    d = np.load(map_npz)
    nv = int(d["nv"])
    giant_orig = d["giant_orig_nodes"]
    small_s_orig = d["small_S_orig_nodes"]
    small_opt_cost = int(d["small_opt_cost"])

    vals = [int(x) for x in open(best_txt).read().split()]
    assert vals[0] == small_opt_cost, f"Mismatch small_opt_cost {vals[0]} != {small_opt_cost}"
    giant_idxs = vals[1:]
    orig_s = set(int(x) for x in small_s_orig) | {int(giant_orig[i]) for i in giant_idxs}
    total_cost = len(orig_s)

    cur = r9_bank.best_saved_cost("c11072a5d2")
    if cur is not None and total_cost >= cur:
        print(f"[reconstruct] cost={total_cost} >= saved {cur}, skipping bank.")
        return total_cost

    sol_tmp = f"{WORK}/c110_rec_{total_cost}_{os.getpid()}.sol"
    try:
        with open(sol_tmp, "w") as f:
            f.write(" ".join(str(v if v in orig_s else -v) for v in range(1, nv + 1)) + "\n")
        r9_bank.verify_and_bank("c11072a5d2", total_cost, sol_tmp)
    finally:
        if os.path.exists(sol_tmp):
            os.remove(sol_tmp)
    return total_cost


if __name__ == "__main__":
    reconstruct_and_bank()
