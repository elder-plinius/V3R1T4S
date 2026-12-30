import os, resource, sys, time
sys.path.insert(0, "WORKSPACE/scans/2026-12-03-maxsat-scout/code")
import wcnf_check as W

ip, meth, sec_s, out_sol, threads_s = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
hint_sol = sys.argv[6] if len(sys.argv) > 6 else None
SEC = float(sec_s)
THREADS = int(threads_s)
try:
    default_mb = 12500 if THREADS >= 4 else 4000
    mb = int(os.environ.get("MAXSAT_MEM_MB", str(default_mb)))
    resource.setrlimit(resource.RLIMIT_AS, (mb * 1024 * 1024, mb * 1024 * 1024))
except Exception:
    pass
import ctypes
ctypes.CDLL(None).prctl(4, 0, 0, 0, 0)  # PR_SET_DUMPABLE=0: WSL's dump handler ignores RLIMIT_CORE=0
try:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))  # no crash dumps (Andy 2026-12-11: 40 GB of dumps on C)
except Exception:
    pass
t0 = time.time()
hard, soft, nv = W.load(ip)

def save_sol(vals):
    tmp = out_sol + ".tmp"
    with open(tmp, "w") as f:
        f.write(" ".join(str(v if vals[v] else -v) for v in range(1, nv + 1)) + "\n")
    os.replace(tmp, out_sol)

if meth == "rc2_cd3":
    from pysat.formula import WCNF
    from pysat.examples.rc2 import RC2Stratified
    w = WCNF()
    for cl in hard:
        w.append(cl)
    for wt, cl in soft:
        w.append(cl, weight=wt)
    with RC2Stratified(w, solver="cadical300", adapt=True, exhaust=True, minz=True) as r:
        m = r.compute()
        if m is None:
            print("STATUS UNSAT", flush=True)
            sys.exit(0)
        vals = {abs(x): (x > 0) for x in m}
        for v in range(1, nv + 1):
            vals.setdefault(v, False)
        save_sol(vals)
        print(f"STATUS OPTIMUM {r.cost} {time.time()-t0:.2f}", flush=True)

elif meth == "cpsat":
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    x = [None] + [m.NewBoolVar("") for _ in range(nv)]
    lit = lambda l: x[l] if l > 0 else x[-l].Not()
    for cl in hard:
        m.AddBoolOr([lit(l) for l in cl])
    obj_vars, obj_weights = [], []
    for wt, cl in soft:
        if len(cl) == 1:
            obj_vars.append(lit(-cl[0]))
            obj_weights.append(int(wt))
        else:
            r = m.NewBoolVar("")
            m.AddBoolOr([lit(l) for l in cl] + [r])
            obj_vars.append(r)
            obj_weights.append(int(wt))
    m.Minimize(cp_model.LinearExpr.WeightedSum(obj_vars, obj_weights))
    if hint_sol and os.path.exists(hint_sol):
        hint_vals = W.read_assignment(hint_sol, nv)
        for v, b in hint_vals.items():
            if 1 <= v <= nv:
                m.AddHint(x[v], 1 if b else 0)
    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.best = None
            self.last_t = 0.0
        def on_solution_callback(self):
            o = int(round(self.ObjectiveValue()))
            if self.best is None or o < self.best:
                self.best = o
                self.last_t = time.time() - t0
                save_sol({v: bool(self.Value(x[v])) for v in range(1, nv + 1)})
    sv = cp_model.CpSolver()
    del hard, soft; import gc; gc.collect(); ctypes.CDLL(None).malloc_trim(0)  # free the Python copy before solving
    sv.parameters.max_time_in_seconds = SEC
    sv.parameters.num_workers = THREADS
    sv.parameters.random_seed = int(os.environ.get("CPSAT_SEED", "1"))
    cb = CB()
    st = sv.Solve(m, cb)
    sname = sv.StatusName(st)
    try:
        lb = int(round(sv.BestObjectiveBound()))
    except Exception:
        lb = None
    lb_s = f" lb={lb}" if lb is not None else ""
    if cb.best is None:
        print(f"STATUS NONE {sname} {time.time()-t0:.2f}{lb_s}", flush=True)
    elif sname == "OPTIMAL":
        print(f"STATUS OPTIMUM {cb.best} {time.time()-t0:.2f}{lb_s} last_impr={cb.last_t:.1f}", flush=True)
    else:
        print(f"STATUS FEAS {cb.best} {sname} {time.time()-t0:.2f}{lb_s} last_impr={cb.last_t:.1f}", flush=True)

elif meth == "highs":
    import highspy
    h = highspy.Highs()
    h.setOptionValue("output_flag", False)
    h.setOptionValue("time_limit", SEC)
    h.setOptionValue("threads", THREADS)
    # Variables: 0..nv-1 binary x_1..x_nv, plus relaxation vars for non-unit soft clauses
    non_unit_idx = []
    for idx, (wt, cl) in enumerate(soft):
        if len(cl) > 1:
            non_unit_idx.append(idx)
    n_rel = len(non_unit_idx)
    n_tot = nv + n_rel
    inf = highspy.kHighsInf
    costs = [0.0] * n_tot
    offset = 0.0
    rel_map = {}
    for k, idx in enumerate(non_unit_idx):
        rel_map[idx] = nv + k
    for idx, (wt, cl) in enumerate(soft):
        if len(cl) == 1:
            l = cl[0]
            v = abs(l) - 1
            # Falsified if l>0 and x=0 (cost wt*(1-x)), or l<0 and x=1 (cost wt*x)
            if l > 0:
                offset += wt
                costs[v] -= wt
            else:
                costs[v] += wt
        else:
            costs[rel_map[idx]] += wt
    for i in range(n_tot):
        h.addVar(0.0, 1.0)
        h.changeColCost(i, costs[i])
        h.changeColIntegrality(i, highspy.HighsVarType.kInteger)
    def add_clause(cl, extra_var=None):
        inds, vals = [], []
        rhs = 1.0
        seen = {}
        for l in cl:
            v = abs(l) - 1
            s = 1.0 if l > 0 else -1.0
            if v in seen:
                if seen[v] != s:
                    return  # tautology
            else:
                seen[v] = s
        for v, s in seen.items():
            inds.append(v)
            vals.append(s)
            if s < 0:
                rhs -= 1.0
        if extra_var is not None:
            inds.append(extra_var)
            vals.append(1.0)
        h.addRow(rhs, inf, len(inds), inds, vals)
    for cl in hard:
        add_clause(cl)
    for idx, (wt, cl) in enumerate(soft):
        if len(cl) > 1:
            add_clause(cl, extra_var=rel_map[idx])
    h.run()
    ms = h.getModelStatus()
    sol = h.getSolution()
    if sol.value_valid and len(sol.col_value) >= nv:
        vals = {v: (sol.col_value[v - 1] > 0.5) for v in range(1, nv + 1)}
        bad, c_exact = W.cost(hard, soft, vals)
        if bad == 0:
            save_sol(vals)
            if ms == highspy.HighsModelStatus.kOptimal:
                print(f"STATUS OPTIMUM {c_exact} {time.time()-t0:.2f}", flush=True)
            else:
                print(f"STATUS FEAS {c_exact} {ms} {time.time()-t0:.2f}", flush=True)
            sys.exit(0)
    print(f"STATUS NONE {ms} {time.time()-t0:.2f}", flush=True)
