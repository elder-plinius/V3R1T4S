#!/usr/bin/env python3
"""Stage 1: 6x rail_mis_solver (180s) + native 6-thread C++ exact-cluster tk_mis_ls (240s)."""
import os
import resource
import subprocess
import sys
import time

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-Tk"
RMW = f"{WS}/scans/2026-12-14-charlie-railway-mwds"
WORK = f"{BASE}/work"
LOGS = f"{BASE}/logs"
RAIL_MIS = f"{RMW}/tools/rail_mis_solver"
TK_LS = f"{BASE}/tools/tk_mis_ls"

sys.path.insert(0, f"{RMW}/tools")
sys.path.insert(0, f"{BASE}/tools")
import rail_bank
import tk_bank

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def main():
    prefix = f"{WORK}/rail_4c1825b8c1"
    best_is = f"{WORK}/4c_best.is"

    # 1A: 6x rail_mis_solver warm-started from 4c_best.is (180s)
    print(f"=== Stage 1A: 6x rail_mis_solver (180s, cur={tk_bank.best_saved_cost()}) ===", flush=True)
    procs, outs = [], []
    for k in range(6):
        ok = f"{WORK}/4c_rmis_{k}.is"
        outs.append(ok)
        procs.append(subprocess.Popen([RAIL_MIS, f"{prefix}.csr", ok, "180", str(10101 + k), best_is], stdout=open(f"{LOGS}/rmis_{k}.log", "w"), stderr=subprocess.STDOUT))
    try:
        for p in procs:
            p.wait(timeout=220)
    finally:
        for p in procs:
            if p.poll() is None:
                p.kill()
    for ok in outs:
        if os.path.exists(ok):
            verts = rail_bank.read_is(ok)
            cost = tk_bank.bank_is(ok, prefix)
            cur_v = rail_bank.read_is(best_is)
            if len(verts) > len(cur_v):
                with open(best_is, "w") as f:
                    f.write(f"{len(verts)}\n" + " ".join(map(str, verts)) + "\n")
                print(f"  >>> rail_mis_solver improved |IS|={len(verts)} cost={cost}", flush=True)
            os.remove(ok)

    # 1B: 6-thread native C++ tk_mis_ls (240s)
    ls_out = f"{WORK}/4c_tk_ls.is"
    print(f"=== Stage 1B: 6-thread C++ tk_mis_ls (240s, cur={tk_bank.best_saved_cost()}) ===", flush=True)
    subprocess.run([TK_LS, f"{prefix}.csr", best_is, ls_out, "240", "6", "20261215"], check=True)
    if os.path.exists(ls_out):
        verts = rail_bank.read_is(ls_out)
        cost = tk_bank.bank_is(ls_out, prefix)
        cur_v = rail_bank.read_is(best_is)
        if len(verts) > len(cur_v):
            with open(best_is, "w") as f:
                f.write(f"{len(verts)}\n" + " ".join(map(str, verts)) + "\n")
            print(f"  >>> tk_mis_ls improved |IS|={len(verts)} cost={cost}", flush=True)
        os.remove(ls_out)
    print(f"=== Stage 1 COMPLETE: best={tk_bank.best_saved_cost()} (won={tk_bank.is_won()}) ===", flush=True)


if __name__ == "__main__":
    main()
