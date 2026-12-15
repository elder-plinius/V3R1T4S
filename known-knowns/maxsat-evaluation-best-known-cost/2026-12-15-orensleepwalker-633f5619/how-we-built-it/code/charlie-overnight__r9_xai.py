#!/usr/bin/env python3
"""Phase 3 (Bin R9): Direct Clean Per-Class XAI Rule-Set Solver (1R/2R/3R LNS + Warm & Unhinted Full-Class CP-SAT)."""
import ctypes
import glob
import itertools
import json
import lzma
import os
import random
import resource
import sys
import time
from collections import defaultdict

from ortools.sat.python import cp_model
from pysat.solvers import Solver

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-overnight"
CH = f"{WS}/scans/2026-12-03-maxsat-charlie"
WORK = f"{BASE}/work"
LOG = f"{BASE}/logs/r9_xai.log"

sys.path.insert(0, f"{BASE}/tools")
import overnight_bank

try:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    ctypes.CDLL(None).prctl(4, 0, 0, 0, 0)
except Exception:
    pass


def log(msg):
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def canon_key(r_lits, F):
    mp = dict(r_lits)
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


def extract_xai(h10, saved_sol_path):
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    hards = []
    softs = set()
    nv = 0
    with lzma.open(inst, "rt") as f:
        top = None
        for ln in f:
            s = ln.strip()
            if not s or s[0] == "c":
                continue
            if s[0] == "p":
                t = s.split()
                nv = int(t[2])
                top = int(t[4])
                continue
            toks = s.split()
            lits = [int(x) for x in toks[1:-1]]
            if int(toks[0]) < top:
                softs.add(abs(lits[0]))
            else:
                hards.append(lits)

    pos_lit, neg_lit, soft_to_rf = {}, {}, {}
    for c in hards:
        if len(c) == 3 and c[0] in softs and c[1] > 0:
            sk = c[1]
            if c[2] < 0:
                pos_lit[sk] = c[0]
            else:
                neg_lit[sk] = c[0]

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

    cov_cls = [c for c in hards if 2 <= len(c) <= 15 and all(x > 0 and x in cov_to_forbid for x in c)]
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

    assert len(classes) == 2
    for cl_i, cl in enumerate(classes):
        cl["neg_vecs"] = classes[1 - cl_i]["pos_vecs"]

    val = {}
    if saved_sol_path.endswith(".xz"):
        toks = lzma.open(saved_sol_path, "rt").read().split()
    else:
        toks = open(saved_sol_path, "r").read().split()
    for tok in toks:
        if tok in ("v", "s"):
            continue
        try:
            x = int(tok)
        except ValueError:
            continue
        val[abs(x)] = (x > 0)
    saved_rules = []
    for r in range(K):
        lits = []
        for j, sk in enumerate(rule_blocks[r]):
            if val[pos_lit[sk]]:
                lits.append((j, +1))
            elif val[neg_lit[sk]]:
                lits.append((j, -1))
        saved_rules.append(lits)

    for cl_i, cl in enumerate(classes):
        r_indices = cl["rules"]
        for xv in cl["pos_vecs"]:
            assert any(all(xv[j] == (1 if sgn == +1 else 0) for j, sgn in saved_rules[r]) for r in r_indices)
        for xv in cl["neg_vecs"]:
            for r in r_indices:
                assert any(xv[j] != (1 if sgn == +1 else 0) for j, sgn in saved_rules[r])
        cl["saved_cost"] = sum(len(saved_rules[r]) for r in r_indices)
        cl["saved_rules"] = [saved_rules[r] for r in r_indices]

    return {
        "h10": h10,
        "nv": nv,
        "K": K,
        "F": F,
        "hards": hards,
        "rule_blocks": rule_blocks,
        "pos_lit": pos_lit,
        "neg_lit": neg_lit,
        "classes": classes,
    }


def solve_subset_cpsat(pos_vecs, neg_vecs, F, warm_rules, time_limit, threads=6, seed=1, use_hint=True):
    k = len(warm_rules)
    if not pos_vecs:
        return [list(r) for r in warm_rules], sum(len(r) for r in warm_rules), "TRIVIAL"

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
    col_to_rep = {col: j for col, j in col_map.items()}
    Fa = len(active_feats)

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
        m.AddBoolOr([p[r][j_idx] for j_idx in range(Fa)] + [n[r][j_idx] for j_idx in range(Fa)])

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

    for q in neg_vecs:
        for r in range(k):
            lits = [n[r][j_idx] if q[j] == 1 else p[r][j_idx] for j_idx, j in enumerate(active_feats)]
            m.AddBoolOr(lits)

    obj = sum(p[r][j_idx] + n[r][j_idx] for r in range(k) for j_idx in range(Fa))
    m.Minimize(obj)

    if use_hint:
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
                if sv.Value(p[r][j_idx]):
                    rl.append((j, +1))
                elif sv.Value(n[r][j_idx]):
                    rl.append((j, -1))
            out_rules.append(rl)
        return out_rules, sum(len(r) for r in out_rules), sname
    return [list(r) for r in warm_rules], sum(len(r) for r in warm_rules), sname


def complete_and_bank(data, cl_rules, total_cost):
    h10 = data["h10"]
    F = data["F"]
    rule_blocks = data["rule_blocks"]
    pos_lit = data["pos_lit"]
    neg_lit = data["neg_lit"]

    def rule_to_assumps(rule_idx, lits_list):
        lit_map = dict(lits_list)
        ass = []
        for j, sk in enumerate(rule_blocks[rule_idx]):
            pl, nl = pos_lit[sk], neg_lit[sk]
            if j in lit_map:
                if lit_map[j] == +1:
                    ass.extend([pl, -nl, -sk])
                else:
                    ass.extend([-pl, nl, -sk])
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
                sol_p = f"{WORK}/{h10}_{total_cost}_{os.getpid()}.sol"
                try:
                    open(sol_p, "w").write(" ".join(map(str, m)) + "\n")
                    overnight_bank.verify_and_bank(h10, total_cost, sol_p)
                    return True
                finally:
                    if os.path.exists(sol_p):
                        os.remove(sol_p)
    log(f"  WARNING: CaDiCaL returned UNSAT for {h10} cost={total_cost}")
    return False


def solve_xai_row(h10, warm_path, budget_secs, extra_rules_pair=None):
    bar = overnight_bank.ROW_META[h10][1]
    t0 = time.time()
    data = extract_xai(h10, warm_path)
    F = data["F"]
    cl_rules = [list(cl["saved_rules"]) for cl in data["classes"]]
    # Allow transferring strictly better rules from twin (88a7c40956 <-> c621bcb28b) if valid on this instance!
    if extra_rules_pair is not None:
        for ci, cl in enumerate(data["classes"]):
            cand = extra_rules_pair[ci]
            if sum(len(r) for r in cand) < sum(len(r) for r in cl_rules[ci]):
                # Verify validity on this instance's pos_vecs and neg_vecs
                ok_pos = all(any(covers(r, v) for r in cand) for v in cl["pos_vecs"])
                ok_neg = all(not covers(r, q) for r in cand for q in cl["neg_vecs"])
                if ok_pos and ok_neg:
                    cl_rules[ci] = [list(r) for r in cand]
                    log(f"  [{h10}] Transferred better C{ci} rules (cost={sum(len(r) for r in cand)})")

    best_tot = sum(sum(len(r) for r in rs) for rs in cl_rules)
    complete_and_bank(data, cl_rules, best_tot)
    log(f"=== XAI {h10}: start={best_tot} bar={bar} (C0: K={len(cl_rules[0])} c={sum(len(r) for r in cl_rules[0])}, C1: K={len(cl_rules[1])} c={sum(len(r) for r in cl_rules[1])}) ===")

    def ckpt():
        nonlocal best_tot
        tot = sum(sum(len(r) for r in rs) for rs in cl_rules)
        if tot < best_tot:
            if complete_and_bank(data, cl_rules, tot):
                best_tot = tot
        return best_tot < bar

    class_opt = [False, False]

    # Stage A: 1-rule exact MHS polish
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        for r in range(K):
            other_cov = {i for r2 in range(K) if r2 != r for i, v in enumerate(cl["pos_vecs"]) if covers(cl_rules[ci][r2], v)}
            p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
            new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r]], 15.0, threads=6)
            if nc < len(cl_rules[ci][r]):
                log(f"  [1R C{ci} r{r}] {len(cl_rules[ci][r])} -> {nc} ({st})")
                cl_rules[ci][r] = new_rs[0]
                if ckpt():
                    return cl_rules, best_tot

    # Stage B: 2-rule exact LNS
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        for r1, r2 in itertools.combinations(range(K), 2):
            if time.time() - t0 > budget_secs * 0.45:
                break
            other_cov = {i for r3 in range(K) if r3 not in (r1, r2) for i, v in enumerate(cl["pos_vecs"]) if covers(cl_rules[ci][r3], v)}
            p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
            cur2 = len(cl_rules[ci][r1]) + len(cl_rules[ci][r2])
            new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r1], cl_rules[ci][r2]], 25.0, threads=6, seed=11)
            if nc < cur2:
                log(f"  [2R C{ci} ({r1},{r2})] {cur2} -> {nc} ({st})")
                cl_rules[ci][r1], cl_rules[ci][r2] = new_rs[0], new_rs[1]
                if ckpt():
                    return cl_rules, best_tot

    # Stage C: Warm + Unhinted Full-Class CP-SAT + 3R LNS
    for ci, cl in enumerate(data["classes"]):
        K = len(cl["rules"])
        if time.time() - t0 > budget_secs * 0.9:
            break
        if K >= 5:
            triples = list(itertools.combinations(range(K), 3))
            random.Random(42).shuffle(triples)
            for r1, r2, r3 in triples[:10]:
                if time.time() - t0 > budget_secs * 0.72:
                    break
                other_cov = {i for r4 in range(K) if r4 not in (r1, r2, r3) for i, v in enumerate(cl["pos_vecs"]) if covers(cl_rules[ci][r4], v)}
                p_rem = [v for i, v in enumerate(cl["pos_vecs"]) if i not in other_cov]
                cur3 = sum(len(cl_rules[ci][x]) for x in (r1, r2, r3))
                new_rs, nc, st = solve_subset_cpsat(p_rem, cl["neg_vecs"], F, [cl_rules[ci][r1], cl_rules[ci][r2], cl_rules[ci][r3]], 35.0, threads=6, seed=31)
                if nc < cur3:
                    log(f"  [3R C{ci} ({r1},{r2},{r3})] {cur3} -> {nc} ({st})")
                    cl_rules[ci][r1], cl_rules[ci][r2], cl_rules[ci][r3] = new_rs
                    if ckpt():
                        return cl_rules, best_tot

        for use_hint, tag, frac in ((True, "WARM-FULL", 0.5), (False, "COLD-FULL", 0.5)):
            rem = max(30.0, min(240.0, (budget_secs - (time.time() - t0)) * frac))
            if time.time() - t0 > budget_secs - 20:
                break
            cur_c = sum(len(r) for r in cl_rules[ci])
            new_rs, nc, st = solve_subset_cpsat(
                cl["pos_vecs"], cl["neg_vecs"], F, cl_rules[ci], rem, threads=6, seed=42 + (0 if use_hint else 99), use_hint=use_hint
            )
            log(f"  [{tag} C{ci} K={K}] cur={cur_c} -> nc={nc} ({st})")
            if nc < cur_c:
                cl_rules[ci] = new_rs
                if ckpt():
                    return cl_rules, best_tot
            if st == "OPTIMAL":
                class_opt[ci] = True
                break

    log(f"=== XAI DONE {h10}: best={best_tot} bar={bar} class_opt={class_opt} dt={time.time()-t0:.1f}s ===")
    return cl_rules, best_tot


def main():
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    # Run diabetes (2228134d6a), bupa (88a7c40956), and liver-disorder (c621bcb28b) in order
    r9_xai_jobs = [
        ("2228134d6a", f"{CH}/wins/WIN_xai-mindset_2228134d6a_520.sol", 900.0),
        ("88a7c40956", f"{CH}/wins/WIN_xai-mindset_88a7c40956_263.sol", 900.0),
        ("c621bcb28b", f"{WS}/scans/2026-12-14-andy-claims5/xai-twins/c621bcb28be51e6c470a28e1c8dab829.sol.xz", 600.0),
    ]
    twin_rules = None
    for h10, warm_p, secs in r9_xai_jobs:
        if overnight_bank.is_won(h10) and twin_rules is None:
            continue
        rem = overnight_bank.SOLVER_DEADLINE_UTC - time.time()
        if rem < 90:
            log(f"[{h10}] Skipping — near SOLVER_DEADLINE_UTC ({rem:.1f}s)")
            break
        eff = min(secs, rem - 45.0)
        extra = twin_rules if h10 == "c621bcb28b" else None
        cl_rules, _ = solve_xai_row(h10, warm_p, eff, extra_rules_pair=extra)
        if h10 == "88a7c40956":
            twin_rules = cl_rules


if __name__ == "__main__":
    main()
