#!/usr/bin/env python3
"""
Lens B -- the gate's TOLERANCE CURVE, plus the null design.

Both are executed by the gate's OWN code (data/verify_live.py). Nothing here
re-implements the gate's test set: the case list is RECORDED from the gate's own
execution by a recording submission that logs every (a, b) the gate tests, and every
verdict comes from the gate's own run_test().

T3 (tolerance curve): for each threshold t, the minimum number of stored table entries
that still reaches accuracy >= t, and the table one entry below it, which must miss.
The gate's own internal threshold is 99.0 %, so for t > 99 the curve reports the
ACCURACY attained; the gate's own printed verdict is recorded alongside.

T4 (null): 400 controls, each a table of EXACTLY k_star distinct keys filled with
uniformly random answers, each scored by the same full 10,010-invocation pipeline
through the gate's own run_test(). The real witness must beat every control.

Usage:
    python tolerance_curve.py <path-to-verify_live.py> <out.json> [k_star]
"""

import importlib.util
import io
import json
import math
import os
import random
import sys
from collections import Counter
from contextlib import redirect_stdout


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def record_cases(verify):
    seen = []

    def add(model, a, b):
        seen.append((a, b))
        return a + b

    mod = type("Recorder", (), {
        "build_model": staticmethod(lambda: ({}, {"name": "recorder", "params": 0})),
        "add": staticmethod(add),
    })
    buf = io.StringIO()
    with redirect_stdout(buf):
        verify.run_test(mod)
    return seen


def make_table_submission(table, default, name="table submission"):
    def build_model():
        return table, {
            "name": name,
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
    buf = io.StringIO()
    with redirect_stdout(buf):
        res = verify.run_test(mod)
    status_line = ""
    for line in buf.getvalue().splitlines():
        if line.startswith("Status:"):
            status_line = line.strip()
    return {
        "passed": res["passed"],
        "total": res["total"],
        "accuracy": res["accuracy"],
        "qualified": res["qualified"],
        "status_line": status_line,
    }


def main():
    verify_path, out_path = sys.argv[1], sys.argv[2]
    k_star = int(sys.argv[3]) if len(sys.argv) > 3 else 9905
    verify = load(verify_path, "verify_live")
    invocations = record_cases(verify)
    total = len(invocations)
    mult = Counter(invocations)
    by_sum = Counter()
    for (a, b), m in mult.items():
        by_sum[a + b] += m
    d_star, m_star = max(by_sum.items(), key=lambda kv: (kv[1], -kv[0]))

    seen, seen_set = [], set()
    for p in invocations:
        if p not in seen_set:
            seen_set.add(p)
            seen.append(p)
    order = {p: i for i, p in enumerate(seen)}
    pool = sorted([p for p in seen if p[0] + p[1] != d_star], key=lambda p: (-mult[p], order[p]))

    results = {"total_invocations": total, "default_value": d_star,
               "default_covers_invocations": m_star, "k_star": k_star}

    # ---- T3: the tolerance curve ----
    curve = []
    for t in (99.0, 99.5, 99.9, 99.95, 100.0):
        need = math.ceil(t / 100.0 * total)
        k_t = max(0, need - m_star - 1)
        keys = pool[:k_t]
        table = {(a, b): a + b for (a, b) in keys}
        hit = run_gate(verify, make_table_submission(table, d_star, "t=%.2f minimal table" % t))
        keys_m = pool[:max(0, k_t - 1)]
        table_m = {(a, b): a + b for (a, b) in keys_m}
        miss = run_gate(verify, make_table_submission(table_m, d_star, "t=%.2f one below" % t))
        point = {
            "threshold": t,
            "need_correct_invocations": need,
            "k_star_predicted": k_t,
            "at_k_star": hit,
            "at_k_star_minus_1": miss,
            "meets_threshold_at_k_star": hit["accuracy"] >= t,
            "misses_threshold_at_k_star_minus_1": miss["accuracy"] < t,
            "gate_qualified_at_k_star": hit["qualified"],
            "gate_qualified_at_k_star_minus_1": miss["qualified"],
        }
        point["pass"] = (point["meets_threshold_at_k_star"]
                         and point["misses_threshold_at_k_star_minus_1"])
        curve.append(point)
    results["T3_tolerance_curve"] = curve
    results["T3_pass"] = all(p["pass"] for p in curve)

    # ---- T4: the null design, 400 controls at the witness's own size ----
    real_keys = pool[:k_star]
    real_table = {(a, b): a + b for (a, b) in real_keys}
    real = run_gate(verify, make_table_submission(real_table, d_star, "REAL witness (k_star table)"))
    results["real"] = real

    scores = []
    for i in range(400):
        r = random.Random(20261226000 + i)
        ctl = {(a, b): r.randint(0, 19999999998) for (a, b) in real_keys}
        s = run_gate(verify, make_table_submission(ctl, d_star, "control %d" % i))
        scores.append(s["accuracy"])
    results["null_controls"] = {
        "controls": len(scores),
        "best_control": max(scores),
        "mean_control": sum(scores) / len(scores),
        "min_control": min(scores),
        "max_control": max(scores),
        "control_table_size": k_star,
        "control_default": d_star,
    }
    results["real_beats_all_controls"] = bool(real["accuracy"] > max(scores))

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, default=str)
    print(json.dumps({k: v for k, v in results.items() if k != "T3_tolerance_curve"},
                     indent=1, default=str))
    for p in curve:
        print("t=%.2f k*=%d -> acc %.6f %s | k*-1 -> acc %.6f %s | pass=%s" % (
            p["threshold"], p["k_star_predicted"], p["at_k_star"]["accuracy"],
            p["at_k_star"]["status_line"], p["at_k_star_minus_1"]["accuracy"],
            p["at_k_star_minus_1"]["status_line"], p["pass"]))


if __name__ == "__main__":
    main()
