#!/usr/bin/env python3
"""Stage 3: Deep kernelized CP-SAT + SCIP Clique MIP (separate subprocesses) if still tied at 25426."""
import os
import resource
import sys
import time

import numpy as np

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-Tk"
RMW = f"{WS}/scans/2026-12-14-charlie-railway-mwds"
WORK = f"{BASE}/work"

sys.path.insert(0, f"{RMW}/tools")
sys.path.insert(0, f"{BASE}/tools")
import rail_bank
import tk_bank

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def run_cpsat_kernel(budget=900.0):
    from ortools.sat.python import cp_model
    t0 = time.time()
    d = dict(np.load(f"{WORK}/4c_kernel.npz"))
    kn = len(d["kernel_nodes"])
    forced = set(int(x) for x in d["forced_IS"])
    k_nodes = d["kernel_nodes"]
    k_off, k_adj = d["k_off"], d["k_adj"]
    cq_off, cq_flat = d["cq_off"], d["cq_flat"]
    n_soft = int(d["n_soft"])

    cur_verts = set(rail_bank.read_is(f"{WORK}/4c_best.is"))
    warm_k = [i for i, v in enumerate(k_nodes) if int(v) in cur_verts]
    print(f"[STAGE3 CP-SAT] kn={kn} cliques={len(cq_off)-1} forced={len(forced)} warm_k={len(warm_k)} total_warm={len(forced)+len(warm_k)}", flush=True)

    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in range(kn)]
    wset = set(warm_k)
    for i in range(kn):
        m.AddHint(x[i], 1 if i in wset else 0)

    covered = set()
    for ci in range(len(cq_off) - 1):
        cq = cq_flat[cq_off[ci] : cq_off[ci + 1]].tolist()
        m.AddAtMostOne([x[i] for i in cq])
        if len(cq) <= 12:
            for a in range(len(cq)):
                for b in range(a + 1, len(cq)):
                    u, v = cq[a], cq[b]
                    covered.add((u, v) if u < v else (v, u))

    for u in range(kn):
        for p in range(k_off[u], k_off[u + 1]):
            v = int(k_adj[p])
            if u < v and (u, v) not in covered:
                m.AddBoolOr([x[u].Not(), x[v].Not()])

    obj = sum(x)
    m.Add(obj >= len(warm_k))
    m.Maximize(obj)

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.best = len(warm_k)
        def on_solution_callback(self):
            v = int(round(self.ObjectiveValue()))
            if v > self.best:
                self.best = v
                full_I = sorted(forced | {int(k_nodes[i]) for i in range(kn) if self.Value(x[i]) == 1})
                is_p = f"{WORK}/4c_best.is"
                with open(is_p, "w") as f:
                    f.write(f"{len(full_I)}\n" + " ".join(map(str, full_I)) + "\n")
                c = tk_bank.bank_is(is_p, f"{WORK}/rail_4c1825b8c1")
                print(f"  [STAGE3 CP-SAT t={time.time()-t0:.1f}s] NEW BEST |IS|={len(full_I)} cost={c} bound={self.BestObjectiveBound()}", flush=True)

    sv = cp_model.CpSolver()
    sv.parameters.num_search_workers = 6
    sv.parameters.max_time_in_seconds = budget
    cb = CB()
    st = sv.Solve(m, cb)
    print(f"[STAGE3 CP-SAT DONE] status={sv.StatusName(st)} bound={sv.BestObjectiveBound()} dt={time.time()-t0:.1f}s", flush=True)


def run_scip_kernel(budget=600.0):
    from pyscipopt import Model, quicksum
    t0 = time.time()
    d = dict(np.load(f"{WORK}/4c_kernel.npz"))
    kn = len(d["kernel_nodes"])
    forced = set(int(x) for x in d["forced_IS"])
    k_nodes = d["kernel_nodes"]
    k_off, k_adj = d["k_off"], d["k_adj"]
    cq_off, cq_flat = d["cq_off"], d["cq_flat"]
    cur_verts = set(rail_bank.read_is(f"{WORK}/4c_best.is"))
    warm_k = [i for i, v in enumerate(k_nodes) if int(v) in cur_verts]
    print(f"[STAGE3 SCIP] kn={kn} cliques={len(cq_off)-1} warm_k={len(warm_k)}", flush=True)

    m = Model("rail_tk")
    m.setParam("limits/time", budget)
    m.setParam("parallel/maxnthreads", 4)
    m.setParam("limits/absgap", 0.99)
    x = [m.addVar(vtype="B") for _ in range(kn)]
    covered = set()
    for ci in range(len(cq_off) - 1):
        cq = cq_flat[cq_off[ci] : cq_off[ci + 1]].tolist()
        m.addCons(quicksum(x[i] for i in cq) <= 1)
        if len(cq) <= 12:
            for a in range(len(cq)):
                for b in range(a + 1, len(cq)):
                    u, v = cq[a], cq[b]
                    covered.add((u, v) if u < v else (v, u))
    for u in range(kn):
        for p in range(k_off[u], k_off[u + 1]):
            v = int(k_adj[p])
            if u < v and (u, v) not in covered:
                m.addCons(x[u] + x[v] <= 1)
    m.addCons(quicksum(x) >= len(warm_k) + 1)
    m.setObjective(quicksum(x), "maximize")
    m.optimize()
    print(f"[STAGE3 SCIP DONE] status={m.getStatus()} nsols={m.getNSols()} db={m.getDualbound()} dt={time.time()-t0:.1f}s", flush=True)
    if m.getNSols() > 0:
        sol = m.getBestSol()
        full_I = sorted(forced | {int(k_nodes[i]) for i in range(kn) if m.getSolVal(sol, x[i]) > 0.5})
        is_p = f"{WORK}/4c_best.is"
        with open(is_p, "w") as f:
            f.write(f"{len(full_I)}\n" + " ".join(map(str, full_I)) + "\n")
        tk_bank.bank_is(is_p, f"{WORK}/rail_4c1825b8c1")


if __name__ == "__main__":
    if sys.argv[1] == "cpsat":
        run_cpsat_kernel(float(sys.argv[2]) if len(sys.argv) >= 3 else 900.0)
    else:
        run_scip_kernel(float(sys.argv[2]) if len(sys.argv) >= 3 else 600.0)
