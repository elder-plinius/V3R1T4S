#!/usr/bin/env python3
"""Decode XAI-Mindset DNF/CNF WCNF into independent Class A and Class B rule-set problems, and verify 1:1 CaDiCaL round-trip."""
import glob, json, lzma, os, re, subprocess, sys
from collections import defaultdict
from pysat.solvers import Solver

BASE = "WORKSPACE/scans/2026-12-14-charlie-R2-R3-followup"
R28 = "WORKSPACE/scans/2026-12-14-charlie-R2-R8"
CH = "WORKSPACE/scans/2026-12-03-maxsat-charlie"
PY = "WORKSPACE/.venv-research/bin/python"

def extract_xai(h10, saved_sol_xz):
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]
    hards = []; softs = set(); nv = 0
    with lzma.open(inst, "rt") as f:
        top = None
        for ln in f:
            s = ln.strip()
            if not s or s[0] == "c": continue
            if s[0] == "p": t = s.split(); nv = int(t[2]); top = int(t[4]); continue
            toks = s.split(); lits = [int(x) for x in toks[1:-1]]
            if int(toks[0]) < top: softs.add(abs(lits[0]))
            else: hards.append(lits)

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

    # Binary clauses touching cov_vars: [-cov, -soft_lit]
    cov_to_forbid = defaultdict(list)
    for c in hards:
        if len(c) == 2 and c[0] < 0 and c[1] < 0 and (-c[1]) in soft_to_rf:
            cov_to_forbid[-c[0]].append(soft_to_rf[-c[1]])

    cov_cls = [c for c in hards if 2 <= len(c) <= 15 and all(x > 0 and x in cov_to_forbid for x in c)]
    # Partition rules into classes by connected components of cov_cls!
    classes = []
    seen_cls_keys = {}
    for c in cov_cls:
        rs = tuple(sorted({cov_to_forbid[cv][0][0] for cv in c}))
        if rs not in seen_cls_keys:
            seen_cls_keys[rs] = len(classes)
            classes.append({"rules": list(rs), "pos_vecs": []})
        vec = [0] * F
        cv0 = c[0]
        # Verify all cov vars in c give same binary vector!
        for r_v, f_j, sgn in cov_to_forbid[cv0]:
            # If rule chooses `sgn`, example is NOT covered -> example value is OPPOSITE of sgn!
            # sgn == +1 means pos_lit forbidden -> example feature == 0; sgn == -1 means neg_lit forbidden -> example feature == 1!
            vec[f_j] = 1 if sgn == -1 else 0
        assert len(cov_to_forbid[cv0]) == F, f"expected {F}, got {len(cov_to_forbid[cv0])}"
        classes[seen_cls_keys[rs]]["pos_vecs"].append(vec)

    assert len(classes) == 2, f"expected 2 classes, got {len(classes)}"
    # Negative examples for class 0 = positive examples of class 1, and vice versa!
    # Verify against neg_ex_cls in WCNF!
    neg_ex_cls = [c for c in hards if len(c) == F and all(x > 0 and x in soft_to_rf for x in c)]
    cls_rule_sets = [set(cl["rules"]) for cl in classes]
    for cl_i, cl in enumerate(classes):
        other_pos = classes[1 - cl_i]["pos_vecs"]
        cl["neg_vecs"] = other_pos
    assert sum(len(cl["rules"]) * len(cl["neg_vecs"]) for cl in classes) == len(neg_ex_cls)

    # Extract saved solution rules
    val = {}
    for tok in lzma.open(saved_sol_xz, "rt").read().split():
        x = int(tok); val[abs(x)] = (x > 0)
    saved_rules = []
    for r in range(K):
        lits = []
        for j, sk in enumerate(rule_blocks[r]):
            if val[pos_lit[sk]]: lits.append((j, +1))
            elif val[neg_lit[sk]]: lits.append((j, -1))
        saved_rules.append(lits)

    # Verify saved_rules on pos_vecs and neg_vecs
    tot_lits = sum(len(r) for r in saved_rules)
    for cl_i, cl in enumerate(classes):
        r_indices = cl["rules"]
        for xv in cl["pos_vecs"]:
            cov = False
            for r in r_indices:
                if all(xv[j] == (1 if sgn == +1 else 0) for j, sgn in saved_rules[r]):
                    cov = True; break
            assert cov, f"pos uncovered in class {cl_i}"
        for xv in cl["neg_vecs"]:
            for r in r_indices:
                excl = any(xv[j] != (1 if sgn == +1 else 0) for j, sgn in saved_rules[r])
                assert excl, f"neg NOT excluded by rule {r} in class {cl_i}"
        cl["saved_cost"] = sum(len(saved_rules[r]) for r in r_indices)
        cl["saved_rules"] = [saved_rules[r] for r in r_indices]

    print(f"[{h10}] K={K} F={F} tot_lits={tot_lits} | C0: K={len(classes[0]['rules'])}, pos={len(classes[0]['pos_vecs'])}, cost={classes[0]['saved_cost']} | C1: K={len(classes[1]['rules'])}, pos={len(classes[1]['pos_vecs'])}, cost={classes[1]['saved_cost']}")

    # Verify CaDiCaL completion with sorted rule literals vs reverse order!
    data = {
        "h10": h10, "nv": nv, "K": K, "F": F,
        "rule_blocks": rule_blocks,
        "pos_lit": {str(k): v for k, v in pos_lit.items()},
        "neg_lit": {str(k): v for k, v in neg_lit.items()},
        "classes": classes,
    }
    json.dump(data, open(f"{BASE}/tools/xai_{h10}.json", "w"))

    # Test CaDiCaL assumption completion!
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
        # Test original order and reversed order (detect symmetry breaking convention!)
        for label, order_fn in [("orig", lambda rs: rs), ("rev", lambda rs: list(reversed(rs)))]:
            ass = []
            for cl in classes:
                rs = order_fn(cl["saved_rules"])
                for r_idx, r_lits in zip(cl["rules"], rs):
                    ass.extend(rule_to_assumps(r_idx, r_lits))
            ok = s.solve(assumptions=ass)
            print(f"  CaDiCaL completion ({label} rule order): SAT={ok}")
            if ok and label == "orig":
                m = s.get_model()
                sol_p = f"{BASE}/tools/xai_{h10}_rt.sol"
                open(sol_p, "w").write(" ".join(map(str, m)) + "\n")
                r1 = subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, f"{R28}/code/check2", sol_p], capture_output=True, text=True).stdout.strip()
                r2 = subprocess.run([PY, "-I", f"{R28}/code/stream_check.py", inst, sol_p], capture_output=True, text=True).stdout.strip()
                print("    check2:", r1)
                print("    stream_check:", r2)

if __name__ == "__main__":
    extract_xai("a5ca62b61a", f"{R28}/sols/a5ca62b61a_139.sol.xz")
    extract_xai("e48e53446c", f"{R28}/sols/e48e53446c_374.sol.xz")