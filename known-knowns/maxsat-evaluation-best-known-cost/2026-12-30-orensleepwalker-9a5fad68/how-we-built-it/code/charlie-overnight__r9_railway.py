#!/usr/bin/env python3
"""Phase 3 (Bin R9): Direct HiGHS Clique MIP (skipping unpresolved LP) + C++ ARW MIS + Clique CP-SAT for 4c1825b8c1."""
import glob
import os
import resource
import shutil
import struct
import subprocess
import sys
import time

import highspy
import numpy as np

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-overnight"
RMW = f"{WS}/scans/2026-12-14-charlie-railway-mwds"
CH = f"{WS}/scans/2026-12-03-maxsat-charlie"
PY = f"{WS}/.venv-research/bin/python"
WORK = f"{BASE}/work"
LOG = f"{BASE}/logs/r9_4c1825b8c1.log"

RAIL_EXTRACT = f"{RMW}/tools/rail_extract"
RAIL_MIS = f"{RMW}/tools/rail_mis_solver"
WARM_SOL = f"{CH}/wins/WIN_railway-timetabling_4c1825b8c1_25436.sol"

sys.path.insert(0, f"{BASE}/tools")
sys.path.insert(0, f"{RMW}/tools")
import overnight_bank
import rail_bank


def log(msg):
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def bank_is_overnight(h10, is_path, prefix):
    aux_path = f"{prefix}_aux.bin"
    csr_path = f"{prefix}.csr"
    n_soft, n_vars, aux_pos = rail_bank.load_aux(aux_path)
    verts = rail_bank.read_is(is_path)
    rail_bank.verify_is_on_csr(csr_path, verts)
    cost = n_soft - len(verts)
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

    sol_tmp = f"{WORK}/{h10}_{cost}_{os.getpid()}.sol"
    try:
        with open(sol_tmp, "w") as f:
            f.write(" ".join(str(i if assign[i] else -i) for i in range(1, n_vars + 1)) + "\n")
        overnight_bank.verify_and_bank(h10, cost, sol_tmp)
        return cost
    finally:
        if os.path.exists(sol_tmp):
            os.remove(sol_tmp)


def solve_highs_direct_mip(prefix, warm_is, out_is, time_lim=900.0, threads=6):
    t0 = time.time()
    with open(f"{prefix}_cliques.bin", "rb") as f:
        n_soft, nc = struct.unpack("<IQ", f.read(12))
        cliques = []
        for _ in range(nc):
            (k,) = struct.unpack("<I", f.read(4))
            cliques.append(struct.unpack(f"<{k}I", f.read(4 * k)))
    log(f"[4c1825b8c1] Direct HiGHS Clique MIP: n_soft={n_soft} cliques={nc} limit={time_lim:.0f}s")

    h = highspy.Highs()
    h.setOptionValue("output_flag", True)
    h.setOptionValue("log_to_console", True)
    h.setOptionValue("threads", min(threads, 6))
    h.setOptionValue("time_limit", float(time_lim))
    h.setOptionValue("mip_feasibility_tolerance", 1e-7)
    h.setOptionValue("mip_rel_gap", 0.0)
    h.setOptionValue("mip_abs_gap", 0.99)
    h.changeObjectiveSense(highspy.ObjSense.kMaximize)

    inf = highspy.kHighsInf
    h.addVars(n_soft, np.zeros(n_soft, dtype=np.float64), np.ones(n_soft, dtype=np.float64))
    cols = np.arange(n_soft, dtype=np.int32)
    h.changeColsCost(n_soft, cols, np.ones(n_soft, dtype=np.float64))
    h.changeColsIntegrality(n_soft, cols, np.full(n_soft, highspy.HighsVarType.kInteger, dtype=np.int32))

    starts = np.zeros(nc, dtype=np.int32)
    tot_nz = 0
    for i, cq in enumerate(cliques):
        starts[i] = tot_nz
        tot_nz += len(cq)
    indices = np.empty(tot_nz, dtype=np.int32)
    pos = 0
    for cq in cliques:
        k = len(cq)
        indices[pos : pos + k] = cq
        pos += k
    h.addRows(
        nc,
        np.full(nc, -inf, dtype=np.float64),
        np.ones(nc, dtype=np.float64),
        tot_nz,
        starts,
        indices,
        np.ones(tot_nz, dtype=np.float64),
    )

    warm = rail_bank.read_is(warm_is)
    sol_vec = np.zeros(n_soft, dtype=np.float64)
    sol_vec[warm] = 1.0
    sol = highspy.HighsSolution()
    sol.col_value = sol_vec
    h.setSolution(sol)

    h.run()
    info = h.getInfo()
    st = h.modelStatusToString(h.getModelStatus())
    ub = info.mip_dual_bound
    ub_int = int(ub + 1e-7) if ub < 1e15 else n_soft
    best_obj = info.objective_function_value
    lb_cost = n_soft - ub_int
    log(f"[4c1825b8c1] HiGHS DONE status={st} best_IS={best_obj:.1f} cost={n_soft - int(round(best_obj))} dual_bound={ub:.4f} (lb_cost>={lb_cost}) dt={time.time()-t0:.1f}s")
    cv = h.getSolution().col_value
    verts = [i for i, v in enumerate(cv) if v > 0.5]
    if verts:
        with open(out_is, "w") as f:
            f.write(f"{len(verts)}\n" + " ".join(map(str, verts)) + "\n")
    return st, lb_cost, n_soft - len(verts)


def main():
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h10 = "4c1825b8c1"
    bar = overnight_bank.ROW_META[h10][1]
    prefix = f"{WORK}/rail_{h10}"
    warm_is = f"{WORK}/{h10}_warm.is"
    best_is = f"{WORK}/{h10}_best.is"
    mip_is = f"{WORK}/{h10}_mip.is"
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]

    try:
        log(f"Extracting {h10} ({inst})...")
        subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, RAIL_EXTRACT, prefix], check=True)
        n_soft, n_vars, _ = rail_bank.load_aux(f"{prefix}_aux.bin")
        verts = []
        with open(WARM_SOL, "r") as f:
            for tok in f.read().split():
                x = int(tok)
                if 1 <= x <= n_soft:
                    verts.append(x - 1)
        verts.sort()
        rail_bank.verify_is_on_csr(f"{prefix}.csr", verts)
        with open(warm_is, "w") as f:
            f.write(f"{len(verts)}\n" + " ".join(map(str, verts)) + "\n")
        shutil.copy(warm_is, best_is)
        best_c = bank_is_overnight(h10, best_is, prefix)
        log(f"[{h10}] Init verified cost={best_c} (bar={bar})")

        # Stage 1: Direct HiGHS Clique MIP (skipping unpresolved initial LP)
        rem = overnight_bank.SOLVER_DEADLINE_UTC - time.time()
        if best_c >= bar and rem > 120:
            tlim = min(900.0, rem - 60.0)
            st, lb_cost, mip_c = solve_highs_direct_mip(prefix, best_is, mip_is, time_lim=tlim, threads=6)
            if os.path.exists(mip_is):
                c_m = bank_is_overnight(h10, mip_is, prefix)
                if c_m < best_c:
                    best_c = c_m
                    shutil.copy(mip_is, best_is)
            if "Optimal" in st and best_c >= bar:
                log(f"[{h10}] PROVEN OPTIMAL at {best_c} (tie/miss vs {bar})! Stopping.")
                return 0

        # Stage 2: 6 parallel C++ ARW MIS restarts (120s) if still un-won
        rem = overnight_bank.SOLVER_DEADLINE_UTC - time.time()
        if best_c >= bar and rem > 150:
            log(f"[{h10}] Stage 2: 6x rail_mis_solver (120s)")
            procs = []
            outs = []
            for k in range(6):
                out_k = f"{WORK}/{h10}_mis{k}.is"
                outs.append(out_k)
                procs.append(subprocess.Popen([RAIL_MIS, f"{prefix}.csr", out_k, "120", str(9101 + k), best_is]))
            for p in procs:
                p.wait()
            for out_k in outs:
                if os.path.exists(out_k):
                    c_k = bank_is_overnight(h10, out_k, prefix)
                    if c_k < best_c:
                        best_c = c_k
                        shutil.copy(out_k, best_is)
                    os.remove(out_k)

        # Stage 3: Full Clique CP-SAT in separate process (ortools isolation) if still un-won
        rem = overnight_bank.SOLVER_DEADLINE_UTC - time.time()
        if best_c >= bar and rem > 120:
            tlim_cp = min(480.0, rem - 60.0)
            cp_is = f"{WORK}/{h10}_cpsat.is"
            log(f"[{h10}] Stage 3: 6w Clique CP-SAT ({tlim_cp:.0f}s)")
            cp_code = f"""
import struct, resource
from ortools.sat.python import cp_model
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
with open('{prefix}_cliques.bin', 'rb') as f:
    n_soft, nc = struct.unpack('<IQ', f.read(12))
    cliques = [struct.unpack(f'<{{k}}I', f.read(4*k)) for (k,) in (struct.unpack('<I', f.read(4)) for _ in range(nc))]
warm = [int(x) for x in open('{best_is}').read().split()[1:]]
wset = set(warm)
m = cp_model.CpModel()
xs = [m.new_bool_var('') for _ in range(n_soft)]
for i in range(n_soft):
    m.add_hint(xs[i], 1 if i in wset else 0)
for cq in cliques:
    m.add_at_most_one([xs[v] for v in cq])
obj = sum(xs)
m.add(obj >= len(warm))
m.maximize(obj)
s = cp_model.CpSolver()
s.parameters.num_search_workers = 6
s.parameters.max_time_in_seconds = {tlim_cp}
st = s.solve(m)
print(f'[4c CP-SAT] status={{s.status_name(st)}} obj={{s.objective_value if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None}} bound={{s.best_objective_bound}}', flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    vs = [i for i in range(n_soft) if s.value(xs[i]) == 1]
    with open('{cp_is}', 'w') as fo:
        fo.write(f'{{len(vs)}}\\n' + ' '.join(map(str, vs)) + '\\n')
"""
            pr = subprocess.run([PY, "-u", "-c", cp_code], capture_output=True, text=True, timeout=int(tlim_cp) + 60)
            for ln in pr.stdout.splitlines():
                log(f"  {ln}")
            if os.path.exists(cp_is):
                c_cp = bank_is_overnight(h10, cp_is, prefix)
                if c_cp < best_c:
                    best_c = c_cp
                os.remove(cp_is)

        log(f"=== COMPLETE {h10}: final best={best_c} bar={bar} ({'WIN!' if best_c < bar else 'NO_WIN'}) ===")
    finally:
        for fp in glob.glob(f"{WORK}/rail_{h10}*") + glob.glob(f"{WORK}/{h10}_*"):
            if os.path.exists(fp):
                os.remove(fp)


if __name__ == "__main__":
    main()
