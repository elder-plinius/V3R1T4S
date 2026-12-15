#!/usr/bin/env python3
"""Decode XAI-Mindset instance + saved win, verify 1:1 round-trip, and run full margin-widening per-class LNS + clean CP-SAT."""
import ctypes, glob, itertools, json, lzma, os, random, re, resource, shutil, subprocess, sys, time
from collections import defaultdict
from ortools.sat.python import cp_model
from pysat.solvers import Solver

BASE = "WORKSPACE/scans/2026-12-14-charlie-xai-dna"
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
    return tuple(0 if mp.get(j, 0) == -1 else (1 if mp.get(j, 0) == +1 else 2) for j in range(F))

def covers(r_lits, vec):
    for j, sgn in r_lits:
        if vec[j] != (1 if sgn == +1 else 0):
            return False
    return True

def extract_and_verify(h10, saved_sol_xz):
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    hards = []; softs = set(); nv = 0
    with lzma.open(inst, "rt") as f:
        top = None
        for ln in f:
            s = ln.strip()
            if not s or s[0] == "c": continue
            if s[0] == "p":
                t = s.split(); nv = int(t[2])
                if len(t) >= 5: top = int(t[4])
                continue
            toks = s.split(); lits = [int(x) for x in toks[1:-1]]
            for x in lits: nv = max(nv, abs(x))
            is_h = (toks[0] == "h") or (top is not None and int(toks[0]) >= top)
            if is_h: hards.append(lits)
            else: softs.add(abs(lits[0]))

    pos_lit = {}; neg_lit = {}; soft_to_rf = {}
    for c in hards:
        if len(c) == 3 and c[0] in softs and c[1] > 0:
            sk = c[1]
            if c[2] < 0: pos_lit[sk] = c[0]
            else: neg_lit[sk] = c[0]

    rule_blocks = [[-x for x in c] for c in hards if len(c) > 20 and all(x < 0 and (-x) in pos_lit for x in c)]
    K = len(rule_blocks)
    F = len(rule_blocks[0])
    assert all(len(b) == F for b in rule_blocks)

    for r, blk in enumerate(rule_blocks):
        for j, sk in enumerate(blk):
            soft_to_rf[pos_lit[sk]] = (r, j, +1)
            soft_to_rf[neg_lit[sk]] = (r, j, -1)

    cov_to_forbid = defaultdict(list)
    for c in hards:
        if len(c) == 2 and c[0] < 0 and c[1] < 0 and (-c[1]) in soft_to_rf:
            cov_to_forbid[-c[0]].append(soft_to_rf[-c[1]])

    cov_cls = [c for c in hards if 1 <= len(c) <= 30 and all(x > 0 and x in cov_to_forbid for x in c)]
    classes = []
    seen_cls_keys = {}
    for c in cov_cls:
        rs = tuple(sorted({cov_to_forbid[cv][0][0] for cv in c}))
        if rs not in seen_cls_keys:
            seen_cls_keys[rs] = len(classes)
            classes.append({"rules": list(rs), "pos_vecs": []})
        vec = [0] * F
        cv0 = c[0]
        for r_v, f_j, sgn in cov_to_forbid[cv0]:
            vec[f_j] = 1 if sgn == -1 else 0
        assert len(cov_to_forbid[cv0]) == F
        classes[seen_cls_keys[rs]]["pos_vecs"].append(vec)

    assert len(classes) >= 2
    neg_ex_cls = [c for c in hards if len(c) == F and all(x > 0 and x in soft_to_rf for x in c)]
    for cl_i, cl in enumerate(classes):
        cl["neg_vecs"] = [v for cj, cl2 in enumerate(classes) if cj != cl_i for v in cl2["pos_vecs"]]
    assert sum(len(cl["rules"]) * len(cl["neg_vecs"]) for cl in classes) == len(neg_ex_cls)

    val = {}
    for tok in (lzma.open(saved_sol_xz, "rt") if saved_sol_xz.endswith(".xz") else open(saved_sol_xz)).read().split():
        x = int(tok); val[abs(x)] = (x > 0)
    saved_rules = []
    for r in range(K):
        lits = []
        for j, sk in enumerate(rule_blocks[r]):
            if val[pos_lit[sk]]: lits.append((j, +1))
            elif val[neg_lit[sk]]: lits.append((j, -1))
        saved_rules.append(lits)

    tot_lits = sum(len(r) for r in saved_rules)
    for cl_i, cl in enumerate(classes):
        r_indices = cl["rules"]
        for xv in cl["pos_vecs"]:
            assert any(all(xv[j] == (1 if sgn == +1 else 0) for j, sgn in saved_rules[r]) for r in r_indices)
        for xv in cl["neg_vecs"]:
            for r in r_indices:
                assert any(xv[j] != (1 if sgn == +1 else 0) for j, sgn in saved_rules[r])
        cl["saved_cost"] = sum(len(saved_rules[r]) for r in r_indices)
        cl["saved_rules"] = [saved_rules[r] for r in r_indices]

    print(f"[{h10}] K={K} F={F} C={len(classes)} start={tot_lits}", flush=True)
    return {"h10": h10, "nv": nv, "K": K, "F": F, "rule_blocks": rule_blocks, "pos_lit": pos_lit, "neg_lit": neg_lit, "classes": classes, "inst": inst, "hards": hards}

def verify_and_bank(data, cl_rules, bar, total_cost, is_rt_test=False):
    h10, F, inst = data["h10"], data["F"], data["inst"]
    rule_blocks, pos_lit, neg_lit = data["rule_blocks"], data["pos_lit"], data["neg_lit"]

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

    with Solver(name="cadical195", bootstrap_with=data["hards"]) as s:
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
                rh = subprocess.run([PY, "-I", "-c", f"import gbdc, os; print(gbdc.wcnfhash('{inst}') == os.path.basename('{inst}')[:-8])"], capture_output=True, text=True).stdout.strip()
                print(f"  [CHECK {h10} cost={total_cost}] check2={r1} | stream={r2} | hash_ok={rh}", flush=True)
                m1 = re.search(r"broken 0 .*cost (\d+) VALID", r1)
                m2 = re.search(r"broken 0 .*cost (\d+) VALID", r2)
                assert m1 and m2 and int(m1[1]) == total_cost and int(m2[1]) == total_cost and rh == "True"
                if not is_rt_test:
                    sol_xz = f"{BASE}/sols/{h10}_{total_cost}.sol.xz"
                    with open(sol_p, "rb") as f, lzma.open(sol_xz, "wb") as g:
                        shutil.copyfileobj(f, g)
                    if total_cost < bar:
                        win_xz = f"{BASE}/wins/WIN_xai-mindset_{h10}_{total_cost}.sol.xz"
                        shutil.copy(sol_xz, win_xz)
                        print(f"  >>> WIN BANKED: {win_xz} <<<", flush=True)
                os.remove(sol_p)
                return True
    print(f"  WARNING: CaDiCaL completion returned UNSAT for {h10} cost={total_cost}!", flush=True)
    return False

def solve_subset_cpsat(pos_vecs, neg_vecs, F, warm_rules, time_limit, threads=6, seed=1):
    k = len(warm_rules)
    if not pos_vecs:
        return [list(r) for r in warm_rules], sum(len(r) for r in warm_rules), "OPTIMAL"

    all_v = pos_vecs + neg_vecs
    col_map = {}
    active_feats = []
    for j in range(F):
        col = tuple(v[j] for v in all_v)
        if len(set(col)) <= 1:
            continue
        if col not in col_map:
            col_map[col] = j
            active_feats.append(j)
    Fa = len(active_feats)

    warm_mapped = []
    for r in warm_rules:
        seen = {}
        for j, sgn in r:
            col = tuple(v[j] for v in all_v)
            if col not in col_map: continue
            rj = col_map[col]
            if rj not in seen: seen[rj] = sgn
        warm_mapped.append(sorted(seen.items()))

    m = cp_model.CpModel()
    p = [[m.NewBoolVar("") for _ in range(Fa)] for _ in range(k)]
    n = [[m.NewBoolVar("") for _ in range(Fa)] for _ in range(k)]

    for r in range(k):
        for j_idx in range(Fa):
            m.AddBoolOr([p[r][j_idx].Not(), n[r][j_idx].Not()])
        m.AddBoolOr([p[r][j_idx] for j_idx in range(Fa)] + [n[r][j_idx] for j_idx in range(Fa)])

    if k == 1:
        for e in pos_vecs:
            for j_idx, j in enumerate(active_feats):
                if e[j] == 0: m.Add(p[0][j_idx] == 0)
                else: m.Add(n[0][j_idx] == 0)
    else:
        for e in pos_vecs:
            cov = [m.NewBoolVar("") for _ in range(k)]
            m.AddBoolOr(cov)
            for r in range(k):
                for j_idx, j in enumerate(active_feats):
                    if e[j] == 0: m.AddImplication(cov[r], p[r][j_idx].Not())
                    else: m.AddImplication(cov[r], n[r][j_idx].Not())

    for q in neg_vecs:
        for r in range(k):
            m.AddBoolOr([n[r][j_idx] if q[j] == 1 else p[r][j_idx] for j_idx, j in enumerate(active_feats)])

    m.Minimize(sum(p[r][j_idx] + n[r][j_idx] for r in range(k) for j_idx in range(Fa)))

    for r in range(k):
        mp = dict(warm_mapped[r])
        for j_idx, j in enumerate(active_feats):
            s = mp.get(j, 0)
            m.AddHint(p[r][j_idx], 1 if s == +1 else 0)
            m.AddHint(n[r][j_idx], 1 if s == -1 else 0)

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = time_limit
    sv.parameters.num_search_workers = threads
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
        return out_rules, sum(len(r) for r in out_rules), sname
    return [list(r) for r in warm_rules], sum(len(r) for r in warm_rules), sname

def run_widen(h10, bar, prior_win_xz, max_full_secs=240.0):
    data = extract_and_verify(h10, prior_win_xz)
    F = data["F"]
    cl_rules = [list(cl["saved_rules"]) for cl in data["classes"]]
    best_tot = sum(sum(len(r) for r in rs) for rs in cl_rules)
    # Mandatory 1:1 round-trip check
    assert verify_and_bank(data, cl_rules, bar, best_tot, is_rt_test=True)

    def checkpoint():
        nonlocal best_tot
        tot = sum(sum(len(r) for r in rs) for rs in cl_rules)
        if tot < best_tot:
            best_tot = tot
            assert verify_and_bank(data, cl_rules, bar, best_tot, is_rt_test=False)

    # 1. 1-rule exact MHS polish
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        for r in range(K):
            other_cov = {i for r2 in range(K) if r2 != r for i, v in enumerate(cl["pos_vecs"]) if covers(cl_rules[ci][r2], v)}
            p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
            new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r]], 10.0, threads=6)
            if nc < len(cl_rules[ci][r]):
                print(f"  [1-rule C{ci} r{r}] {len(cl_rules[ci][r])} -> {nc} ({st})", flush=True)
                cl_rules[ci][r] = new_rs[0]
                checkpoint()

    # 2. Exhaustive 2-rule LNS
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        for r1, r2 in itertools.combinations(range(K), 2):
            other_cov = {i for r3 in range(K) if r3 not in (r1, r2) for i, v in enumerate(cl["pos_vecs"]) if covers(cl_rules[ci][r3], v)}
            p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
            cur2 = len(cl_rules[ci][r1]) + len(cl_rules[ci][r2])
            new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r1], cl_rules[ci][r2]], 20.0, threads=6, seed=11)
            if nc < cur2:
                print(f"  [2-rule C{ci} ({r1},{r2}) p_rem={len(p_rem)}] {cur2} -> {nc} ({st})", flush=True)
                cl_rules[ci][r1], cl_rules[ci][r2] = new_rs[0], new_rs[1]
                checkpoint()

    # 3. 3-rule LNS (for classes with K > 4) + full-class clean 6w CP-SAT for BOTH classes (no early stop on < bar!)
    opt_classes = 0
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        if K > 4:
            triples = list(itertools.combinations(range(K), 3))
            random.Random(42).shuffle(triples)
            for r1, r2, r3 in triples[:10]:
                other_cov = {i for r4 in range(K) if r4 not in (r1, r2, r3) for i, v in enumerate(cl["pos_vecs"]) if covers(cl_rules[ci][r4], v)}
                p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
                cur3 = len(cl_rules[ci][r1]) + len(cl_rules[ci][r2]) + len(cl_rules[ci][r3])
                new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r1], cl_rules[ci][r2], cl_rules[ci][r3]], 30.0, threads=6, seed=31)
                if nc < cur3:
                    print(f"  [3-rule C{ci} ({r1},{r2},{r3})] {cur3} -> {nc} ({st})", flush=True)
                    cl_rules[ci][r1], cl_rules[ci][r2], cl_rules[ci][r3] = new_rs[0], new_rs[1], new_rs[2]
                    checkpoint()
        cur_c = sum(len(r) for r in cl_rules[ci])
        new_rs, nc, st = solve_subset_cpsat(cl["pos_vecs"], cl["neg_vecs"], F, cl_rules[ci], max_full_secs, threads=6, seed=42)
        print(f"  [Full-class C{ci} K={K}] {cur_c} -> {nc} ({st})", flush=True)
        if nc < cur_c:
            cl_rules[ci] = new_rs
            checkpoint()
        if st == "OPTIMAL":
            opt_classes += 1

    print(f"=== DONE {h10}: final={best_tot} (bar={bar}) opt_classes={opt_classes}/{len(data['classes'])} ===", flush=True)

if __name__ == "__main__":
    run_widen(sys.argv[1], int(sys.argv[2]), sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 240.0)
PY
