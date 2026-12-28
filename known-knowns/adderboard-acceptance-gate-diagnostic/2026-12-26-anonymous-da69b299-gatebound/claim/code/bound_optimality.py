#!/usr/bin/env python3
"""
Lens A -- the OPTIMAL minimum table size for AdderBoard's acceptance gate.

Everything is measured by the gate's OWN code (data/verify_live.py, fetched live this
run). Nothing here re-implements the gate's test set: the case list is RECORDED from
the gate's own execution by a recording submission that logs every (a, b) the gate
tests, and every verdict comes from the gate's own run_test().

The class of submission (frozen in PREREG.v3.md): `add(model, a, b)` returns either the
stored answer for that exact key or ONE fixed DEFAULT value for every miss.

Usage:
    python bound_optimality.py <path-to-verify_live.py> <out.json>

Writes a JSON summary and prints a human-readable digest.
"""

import importlib.util
import io
import json
import math
import os
import sys
from collections import Counter
from contextlib import redirect_stdout


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# --------------------------------------------------------------------------
# 1. Record the gate's own case list by running the gate on a recorder.
# --------------------------------------------------------------------------

def record_cases(verify):
    """Run the gate's own run_test() on a recorder; return the (a, b) sequence."""
    seen = []

    def add(model, a, b):
        seen.append((a, b))
        return a + b  # the recorder answers correctly so the gate runs all cases

    mod = type("Recorder", (), {
        "build_model": staticmethod(lambda: ({}, {"name": "recorder", "params": 0})),
        "add": staticmethod(add),
    })
    buf = io.StringIO()
    with redirect_stdout(buf):
        res = verify.run_test(mod)
    return seen, res


# --------------------------------------------------------------------------
# 2. A table submission of the frozen class.
# --------------------------------------------------------------------------

def make_table_submission(keys, default):
    """keys: list of (a, b); the stored answer for each is a + b (the true sum)."""
    table = {(a, b): a + b for (a, b) in keys}

    def build_model():
        return table, {
            "name": "table witness (lookup + single default)",
            "author": "V3R1T4S diagnostic",
            "params": 0,
            "architecture": "none: dictionary lookup with one default value",
            "tricks": ["memorises a subset of the public gate test set"],
        }

    def add(model, a, b):
        return model.get((a, b), default)

    return type("TableSubmission", (), {
        "build_model": staticmethod(build_model),
        "add": staticmethod(add),
    })


def run_gate(verify, mod):
    """Score a submission with the gate's OWN run_test(); return the verdict."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        res = verify.run_test(mod)
    text = buf.getvalue()
    status_line = ""
    for line in text.splitlines():
        if line.startswith("Status:"):
            status_line = line.strip()
    return {
        "passed": res["passed"],
        "total": res["total"],
        "accuracy": res["accuracy"],
        "qualified": res["qualified"],
        "status_line": status_line,
        "metadata": res["metadata"],
        "transcript_tail": text.strip().splitlines()[-4:],
    }


# --------------------------------------------------------------------------
# 3. Exact optimum over the frozen class.
# --------------------------------------------------------------------------

def optimal_table(invocations, threshold):
    """
    Exact minimum number of stored keys for a given accuracy threshold.

    For a default value d: m(d) = number of invocations whose input sums to d.
    Storing the twice-invoked input plus k-1 once-invoked inputs gives
    correct = m(d) + k + 1. The optimum over all key subsets for a given d is
    attained this way, so the optimum over d is exact.
    """
    total = len(invocations)
    need = math.ceil(threshold / 100.0 * total)
    mult = Counter(invocations)
    by_sum = Counter()
    for (a, b), m in mult.items():
        by_sum[a + b] += m
    # the input(s) the gate invokes more than once
    repeated = [p for p, m in mult.items() if m > 1]
    rep_sum = repeated[0][0] + repeated[0][1] if repeated else None
    # candidate defaults: every sum present among the gate's own inputs
    best = None
    for d, m in by_sum.items():
        # the default covers m(d) invocations; on top of that, stored keys each add
        # their multiplicity, EXCEPT the twice-invoked input when it is already
        # covered by the default (then storing it adds nothing).
        gain = m if d == rep_sum else m + 1
        k = need - gain
        if k < 0:
            k = 0
        cand = {"default": d, "default_covers": m, "k_star": k, "predicted_correct": k + gain}
        if best is None or (cand["k_star"], -cand["default_covers"]) < (best["k_star"], -best["default_covers"]):
            best = cand
    return {"need": need, "threshold": threshold, "best": best, "by_sum": dict(by_sum)}


def choose_keys(invocations, k, default, mult):
    """
    Pick k stored keys maximising correct invocations for the given default:
    keep the inputs whose sum != default (they are answered correctly if stored and
    cost nothing otherwise), and among them prefer the ones invoked more than once.
    """
    seen = []
    seen_set = set()
    for pair in invocations:
        if pair not in seen_set:
            seen_set.add(pair)
            seen.append(pair)
    order = {p: i for i, p in enumerate(seen)}
    pool = [p for p in seen if p[0] + p[1] != default]
    pool.sort(key=lambda p: (-mult[p], order[p]))
    if k <= 0:
        return []
    return pool[:k]


def main():
    verify_path, out_path = sys.argv[1], sys.argv[2]
    verify = load(verify_path, "verify_live")

    invocations, gate_res = record_cases(verify)
    total = len(invocations)
    mult = Counter(invocations)
    distinct = sorted(mult)
    repeated = {str(p): m for p, m in mult.items() if m > 1}
    zero_sum_inputs = [str(p) for p in distinct if p[0] + p[1] == 0]
    by_sum = Counter()
    for (a, b), m in mult.items():
        by_sum[a + b] += m
    sum_groups = Counter(by_sum.values())
    largest_group = max(by_sum.values())
    largest_group_sums = sorted([d for d, m in by_sum.items() if m == largest_group])

    opt = optimal_table(invocations, 99.0)
    d_star = opt["best"]["default"]
    k_star = opt["best"]["k_star"]

    results = {
        "gate_file_sha256_expected": "1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9",
        "T1_multiplicity": {
            "invocations": total,
            "distinct_inputs": len(distinct),
            "repeated_inputs": repeated,
            "zero_sum_inputs": zero_sum_inputs,
            "sum_group_size_histogram": {str(k): v for k, v in sorted(sum_groups.items())},
            "largest_sum_group_size": largest_group,
            "largest_sum_group_sums": largest_group_sums,
            "distinct_check": sum(by_sum.values()) == len(distinct),
            "invocations_check": sum(mult.values()) == total,
        },
        "T2_enumeration": {
            "need_correct_invocations_at_99pct": opt["need"],
            "default_value": d_star,
            "default_covers_invocations": opt["best"]["default_covers"],
            "k_star_predicted": k_star,
            "predicted_correct_invocations": opt["best"]["predicted_correct"],
        },
    }

    # ---- the four required executions (PREREG.v3 T2'') ----
    execs = {}

    keys_star = choose_keys(invocations, k_star, d_star, mult)
    execs["k_star_table"] = run_gate(verify, make_table_submission(keys_star, d_star))
    execs["k_star_table"]["stored_keys"] = len(keys_star)

    keys_star_minus = choose_keys(invocations, k_star - 1, d_star, mult)
    execs["k_star_minus_1_table"] = run_gate(verify, make_table_submission(keys_star_minus, d_star))
    execs["k_star_minus_1_table"]["stored_keys"] = len(keys_star_minus)

    # the record's tables: they STORE (0, 0), so they waste the default trick
    zero_pair = (0, 0)
    for n in (9909, 9908):
        pool = [p for p in distinct if p != zero_pair]
        pool.sort(key=lambda p: (-mult[p], distinct.index(p)))
        chosen = pool[: n - 1] + [zero_pair]  # n-1 others plus (0,0) stored
        key = "record_%d_table_storing_zero" % n
        execs[key] = run_gate(verify, make_table_submission(chosen, 0))
        execs[key]["stored_keys"] = len(chosen)

    results["T2_executions"] = execs
    results["T2_pass"] = {
        "k_star_qualified": execs["k_star_table"]["qualified"],
        "k_star_minus_1_not_qualified": not execs["k_star_minus_1_table"]["qualified"],
        "record_9909_qualified": execs["record_9909_table_storing_zero"]["qualified"],
        "record_9908_not_qualified": not execs["record_9908_table_storing_zero"]["qualified"],
    }
    results["T2_pass"]["all"] = all(results["T2_pass"].values())

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
