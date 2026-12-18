#!/usr/bin/env python3
"""Direct Clean Per-Class Rule-Set Optimizer (1-rule MHS + 2-rule/3-rule Exact LNS + Clean Full-Class CP-SAT) for XAI-Mindset."""
import ctypes, glob, itertools, json, lzma, os, random, re, resource, shutil, subprocess, sys, time
from ortools.sat.python import cp_model
from pysat.solvers import Solver

BASE = "WORKSPACE/scans/2026-12-14-charlie-R2-R3-followup"
R28 = "WORKSPACE/scans/2026-12-14-charlie-R2-R8"
CH = "WORKSPACE/scans/2026-12-03-maxsat-charlie"
PY = "WORKSPACE/.venv-research/bin/python"

try:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    ctypes.CDLL(None).prctl(4, 0, 0, 0, 0)
except Exception:
    pass

def canon_key(r_lits, F):
    mp = dict(r_lits)
    # In WCNF saved solutions: neg(-1) < pos(+1) < skip(0) lexicographically across features 0..F-1
    code = []
    for j in range(F):
        s = mp.get(j, 0)
        code.append(0 if s == -1 else (1 if s == +1 else 2))
    return tuple(code)

def covers(r_lits, vec):
    for j, sgn in r_lits:
        if vec[j] != (1 if sgn == +1 else 0):
            return False
    return True

def solve_subset_cpsat(pos_vecs, neg_vecs, F, warm_rules, time_limit, threads=6, seed=1):
    """Exact CP-SAT for a small k-rule subset covering pos_vecs and excluding neg_vecs (no symmetry breaking)."""
    k = len(warm_rules)
    if not pos_vecs:
        return [list(r) for r in warm_rules], sum(len(r) for r in warm_rules), "TRIVIAL"

    # Compress identical/duplicate features over pos_vecs + neg_vecs (exact, 1 literal per active lit)
    all_v = pos_vecs + neg_vecs
    col_map = {}
    active_feats = []
    for j in range(F):
        col = tuple(v[j] for v in all_v)
        if len(set(col)) <= 1:
            continue  # constant feature over this subset can never help exclude neg while keeping pos!
        if col not in col_map:
            col_map[col] = j
            active_feats.append(j)
    # Keep any feature used in warm_rules (mapped to its canonical representative in active_feats!)
    col_to_rep = {col: j for col, j in col_map.items()}
    feat_to_idx = {j: idx for idx, j in enumerate(active_feats)}
    Fa = len(active_feats)

    # Remap warm_rules onto active_feats representatives (deduplicate if two identical feats were used)
    warm_mapped = []
    for r in warm_rules:
        seen = {}
        for j, sgn in r:
            col = tuple(v[j] for v in all_v)
            if col not in col_to_rep:
                continue
            rj = col_to_rep[col]
            if rj not in seen:
                seen[rj] = sgn
        warm_mapped.append(sorted(seen.items()))

    m = cp_model.CpModel()
    p = [[m.NewBoolVar("") for _ in range(Fa)] for _ in range(k)]
    n = [[m.NewBoolVar("") for _ in range(Fa)] for _ in range(k)]

    for r in range(k):
        for j_idx in range(Fa):
            m.AddBoolOr([p[r][j_idx].Not(), n[r][j_idx].Not()])
        # Non-empty rule (at least 1 literal) so it cannot trivially cover all negatives
        m.AddBoolOr([p[r][j_idx] for j_idx in range(Fa)] + [n[r][j_idx] for j_idx in range(Fa)])

    # Positive examples: covered by at least one rule r
    if k == 1:
        for e in pos_vecs:
            for j_idx, j in enumerate(active_feats):
                if e[j] == 0:
                    m.Add(p[0][j_idx] == 0)
                else:
                    m.Add(n[0][j_idx] == 0)
    else:
        for e in pos_vecs:
            cov = [m.NewBoolVar("") for _ in range(k)]
            m.AddBoolOr(cov)
            for r in range(k):
                for j_idx, j in enumerate(active_feats):
                    if e[j] == 0:
                        m.AddImplication(cov[r], p[r][j_idx].Not())
                    else:
                        m.AddImplication(cov[r], n[r][j_idx].Not())

    # Negative examples: excluded by EVERY rule r (at least one mismatched literal)
    for q in neg_vecs:
        for r in range(k):
            lits = [n[r][j_idx] if q[j] == 1 else p[r][j_idx] for j_idx, j in enumerate(active_feats)]
            m.AddBoolOr(lits)

    obj = sum(p[r][j_idx] + n[r][j_idx] for r in range(k) for j_idx in range(Fa))
    m.Minimize(obj)

    # Add valid warm hints (only if feasible on this subset)
    for r in range(k):
        mp = dict(warm_mapped[r])
        for j_idx, j in enumerate(active_feats):
            s = mp.get(j, 0)
            m.AddHint(p[r][j_idx], 1 if s == +1 else 0)
            m.AddHint(n[r][j_idx], 1 if s == -1 else 0)

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = time_limit
    sv.parameters.num_workers = threads
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    sname = sv.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out_rules = []
        for r in range(k):
            rl = []
            for j_idx, j in enumerate(active_feats):
                if sv.Value(p[r][j_idx]): rl.append((j, +1))
                elif sv.Value(n[r][j_idx]): rl.append((j, -1))
            out_rules.append(rl)
        cost = sum(len(r) for r in out_rules)
        return out_rules, cost, sname
    return [list(r) for r in warm_rules], sum(len(r) for r in warm_rules), sname

def verify_and_bank(data, cl_rules, bar, total_cost):
    h10 = data["h10"]
    F = data["F"]
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    hards = []
    with lzma.open(inst, "rt") as f:
        top = None
        for ln in f:
            s = ln.strip()
            if not s or s[0] == "c": continue
            if s[0] == "p": top = int(s.split()[4]); continue
            toks = s.split()
            if int(toks[0]) >= top:
                hards.append([int(x) for x in toks[1:-1]])

    rule_blocks = data["rule_blocks"]
    pos_lit = {int(k): v for k, v in data["pos_lit"].items()}
    neg_lit = {int(k): v for k, v in data["neg_lit"].items()}

    def rule_to_assumps(rule_idx, lits_list):
        lit_map = dict(lits_list)
        ass = []
        for j, sk in enumerate(rule_blocks[rule_idx]):
            pl, nl = pos_lit[sk], neg_lit[sk]
            if j in lit_map:
                if lit_map[j] == +1: ass.extend([pl, -nl, -sk])
                else: ass.extend([-pl, nl, -sk])
            else:
                ass.extend([-pl, -nl, sk])
        return ass

    with Solver(name="cadical195", bootstrap_with=hards) as s:
        # Sort each class's rules by canonical key (try ascending, fallback reverse if needed)
        for rev in (False, True):
            ass = []
            for ci, cl in enumerate(data["classes"]):
                sorted_rs = sorted(cl_rules[ci], key=lambda r: canon_key(r, F), reverse=rev)
                for r_idx, rl in zip(cl["rules"], sorted_rs):
                    ass.extend(rule_to_assumps(r_idx, rl))
            if s.solve(assumptions=ass):
                m = s.get_model()
                sol_p = f"{BASE}/work/{h10}_{total_cost}.sol"
                open(sol_p, "w").write(" ".join(map(str, m)) + "\n")
                r1 = subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{R28}/code/check2", sol_p], capture_output=True, text=True).stdout.strip()
                r2 = subprocess.run([PY, "-I", f"{R28}/code/stream_check.py", inst, sol_p], capture_output=True, text=True).stdout.strip()
                print(f"  [BANK {h10} cost={total_cost}] check2: {r1}", flush=True)
                print(f"  [BANK {h10} cost={total_cost}] stream_check: {r2}", flush=True)
                m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
                m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
                assert m1 and m2 and int(m1[1]) == total_cost and int(m2[1]) == total_cost
                sol_xz = f"{BASE}/sols/{h10}_{total_cost}.sol.xz"
                with open(sol_p, "rb") as f, lzma.open(sol_xz, "wb") as g:
                    shutil.copyfileobj(f, g)
                os.remove(sol_p)
                if total_cost < bar:
                    win_xz = f"{BASE}/wins/WIN_xai-mindset_{h10}_{total_cost}.sol.xz"
                    shutil.copy(sol_xz, win_xz)
                    print(f"  >>> WIN BANKED: {win_xz} <<<", flush=True)
                return True
    print(f"  WARNING: CaDiCaL completion returned UNSAT for {h10} cost={total_cost}!", flush=True)
    return False

def run_instance(h10, bar, budget_secs):
    t0 = time.time()
    data = json.load(open(f"{BASE}/tools/xai_{h10}.json"))
    F = data["F"]
    cl_rules = [list(cl["saved_rules"]) for cl in data["classes"]]
    cl_costs = [sum(len(r) for r in rs) for rs in cl_rules]
    best_tot = sum(cl_costs)
    print(f"\n=== XAI DIRECT SOLVER START: {h10} bar={bar} start_cost={best_tot} (C0={cl_costs[0]}, C1={cl_costs[1]}) ===", flush=True)

    # First verify canon_key ordering on shuffled saved_rules with CaDiCaL!
    # Quick sanity: ensure sorting doesn't break anything
    def checkpoint_if_better():
        nonlocal best_tot
        tot = sum(sum(len(r) for r in rs) for rs in cl_rules)
        if tot < best_tot:
            best_tot = tot
            ok = verify_and_bank(data, cl_rules, bar, best_tot)
            assert ok, "CaDiCaL completion failed"
        return best_tot < bar

    # Stage A: 1-rule exact MHS polish on every rule
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        for r in range(K):
            other_cov = set()
            for r2 in range(K):
                if r2 == r: continue
                for i, v in enumerate(cl["pos_vecs"]):
                    if covers(cl_rules[ci][r2], v): other_cov.add(i)
            p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
            new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r]], 10.0, threads=6)
            if nc < len(cl_rules[ci][r]):
                print(f"  [1-rule C{ci} r{r}] {len(cl_rules[ci][r])} -> {nc} ({st})", flush=True)
                cl_rules[ci][r] = new_rs[0]
                if checkpoint_if_better(): return

    # Stage B: Exact 2-rule LNS over all pairs
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        for r1, r2 in itertools.combinations(range(K), 2):
            if time.time() - t0 > budget_secs * 0.55: break
            other_cov = set()
            for r3 in range(K):
                if r3 in (r1, r2): continue
                for i, v in enumerate(cl["pos_vecs"]):
                    if covers(cl_rules[ci][r3], v): other_cov.add(i)
            p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
            cur2 = len(cl_rules[ci][r1]) + len(cl_rules[ci][r2])
            new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r1], cl_rules[ci][r2]], 25.0, threads=6, seed=11)
            print(f"  [2-rule C{ci} ({r1},{r2}) p_rem={len(p_rem)}] {cur2} -> {nc} ({st})", flush=True)
            if nc < cur2:
                cl_rules[ci][r1], cl_rules[ci][r2] = new_rs[0], new_rs[1]
                if checkpoint_if_better(): return

    # Stage C: 3-rule LNS / full-class clean CP-SAT!
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        if time.time() - t0 > budget_secs * 0.9: break
        if K <= 4:
            # Clean full-class exact CP-SAT (zero symmetry breaking!)
            rem_t = max(60.0, min(300.0, budget_secs - (time.time() - t0)))
            cur_c = sum(len(r) for r in cl_rules[ci])
            new_rs, nc, st = solve_subset_cpsat(cl["pos_vecs"], cl["neg_vecs"], F, cl_rules[ci], rem_t, threads=6, seed=23)
            print(f"  [Full-class C{ci} K={K}] {cur_c} -> {nc} ({st})", flush=True)
            if nc < cur_c:
                cl_rules[ci] = new_rs
                if checkpoint_if_better(): return
        else:
            # 3-rule LNS samples then full class
            triples = list(itertools.combinations(range(K), 3))
            random.Random(42).shuffle(triples)
            for r1, r2, r3 in triples[:10]:
                if time.time() - t0 > budget_secs * 0.85: break
                other_cov = set()
                for r4 in range(K):
                    if r4 in (r1, r2, r3): continue
                    for i, v in enumerate(cl["pos_vecs"]):
                        if covers(cl_rules[ci][r4], v): other_cov.add(i)
                p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
                cur3 = len(cl_rules[ci][r1]) + len(cl_rules[ci][r2]) + len(cl_rules[ci][r3])
                new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r1], cl_rules[ci][r2], cl_rules[ci][r3]], 45.0, threads=6, seed=31)
                print(f"  [3-rule C{ci} ({r1},{r2},{r3}) p_rem={len(p_rem)}] {cur3} -> {nc} ({st})", flush=True)
                if nc < cur3:
                    cl_rules[ci][r1], cl_rules[ci][r2], cl_rules[ci][r3] = new_rs[0], new_rs[1], new_rs[2]
                    if checkpoint_if_better(): return
            # Finally clean full-class CP-SAT
            rem_t = max(60.0, min(240.0, budget_secs - (time.time() - t0)))
            cur_c = sum(len(r) for r in cl_rules[ci])
            new_rs, nc, st = solve_subset_cpsat(cl["pos_vecs"], cl["neg_vecs"], F, cl_rules[ci], rem_t, threads=6, seed=42)
            print(f"  [Full-class C{ci} K={K}] {cur_c} -> {nc} ({st})", flush=True)
            if nc < cur_c:
                cl_rules[ci] = new_rs
                if checkpoint_if_better(): return

if __name__ == "__main__":
    h = sys.argv[1]
    bar = int(sys.argv[2])
    secs = float(sys.argv[3])
    run_instance(h, bar, secs)
PY
