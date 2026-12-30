#!/usr/bin/env python3
"""Isolated HiGHS subprocess helper (avoids libhighs.so ABI clash with OR-Tools in the same process).
Modes:
  highs_helper.py lever1 <in.npz> <out.json> <out_sol_bits.npy> <workers> <milp_secs> <highs_log>
  highs_helper.py bipartite <in.npz> <out.json> <out_bits.npy>
"""
import json
import resource
import sys
import time

import highspy
import numpy as np

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def build_csr(row_inds, col_inds, vals, n_rows):
    order = np.argsort(row_inds, kind="mergesort")
    r_arr = np.asarray(row_inds, dtype=np.int32)[order]
    c_arr = np.asarray(col_inds, dtype=np.int32)[order]
    v_arr = np.asarray(vals, dtype=np.float64)[order]
    starts = np.zeros(n_rows + 1, dtype=np.int32)
    counts = np.bincount(r_arr, minlength=n_rows)
    np.cumsum(counts, out=starts[1:])
    return starts[:-1], c_arr, v_arr


def mode_lever1(in_npz, out_json, out_bits_npy, workers, milp_secs, highs_log):
    data = np.load(in_npz)
    k = int(data["k"])
    total_w = int(data["total_w"])
    c_obj = data["c_obj"]
    row_inds = data["row_inds"]
    col_inds = data["col_inds"]
    vals = data["vals"]
    n_rows = int(data["n_rows"])
    init_bits = data["init_bits"]
    starts, c_arr, v_arr = build_csr(row_inds, col_inds, vals, n_rows)
    row_lbs = np.full(n_rows, -highspy.kHighsInf, dtype=np.float64)
    row_ubs = np.ones(n_rows, dtype=np.float64)

    # 1) LP relaxation (1t, 60s)
    t_lp = time.time()
    hlp = highspy.Highs()
    hlp.setOptionValue("threads", 1)
    hlp.setOptionValue("output_flag", False)
    hlp.setOptionValue("time_limit", 60.0)
    hlp.addCols(k, c_obj, np.zeros(k), np.ones(k), 0,
                np.array([], dtype=np.int32), np.array([], dtype=np.int32), np.array([], dtype=np.float64))
    hlp.addRows(n_rows, row_lbs, row_ubs, len(v_arr), starts, c_arr, v_arr)
    hlp.run()
    lp_st = hlp.modelStatusToString(hlp.getModelStatus())
    lp_cost_lb = None
    frac_cnt = 0
    hot_idx = []
    if lp_st == "Optimal":
        lp_ub_w = -float(hlp.getInfoValue("objective_function_value")[1])
        lp_cost_lb = total_w - lp_ub_w
        sol_lp = hlp.getSolution().col_value
        for i in range(k):
            xv = sol_lp[i]
            if 0.05 < xv < 0.95:
                frac_cnt += 1
                hot_idx.append(i)
            elif xv > 0.2 and init_bits[i] < 0.5:
                hot_idx.append(i)
    lp_dt = time.time() - t_lp
    print(f"L1_LP status={lp_st} lp_cost_lb={lp_cost_lb} frac_cnt={frac_cnt} hotspots={len(hot_idx)} dt={lp_dt:.1f}s", flush=True)
    del hlp

    # 2) Full Clique-Compressed HiGHS MILP (warm-started)
    h = highspy.Highs()
    h.setOptionValue("threads", workers)
    h.setOptionValue("time_limit", float(milp_secs))
    h.setOptionValue("mip_abs_gap", 0.99)
    h.setOptionValue("mip_rel_gap", 0.0)
    h.setOptionValue("log_to_console", False)
    h.setOptionValue("log_file", highs_log)
    h.setOptionValue("random_seed", 20261227)
    h.addCols(k, c_obj, np.zeros(k), np.ones(k), 0,
              np.array([], dtype=np.int32), np.array([], dtype=np.int32), np.array([], dtype=np.float64))
    h.changeColsIntegrality(k, np.arange(k, dtype=np.int32),
                            np.full(k, highspy.HighsVarType.kInteger, dtype=np.int32))
    h.addRows(n_rows, row_lbs, row_ubs, len(v_arr), starts, c_arr, v_arr)
    hs = highspy.HighsSolution()
    hs.col_value = init_bits.astype(np.float64)
    h.setSolution(hs)

    t_m = time.time()
    h.run()
    ms = h.getModelStatus()
    ms_str = h.modelStatusToString(ms)
    info = h.getInfo()
    dual_w = -float(info.mip_dual_bound)
    dual_cost_lb = (total_w - dual_w) if abs(info.mip_dual_bound) < 1e20 else None
    has_inc = (info.primal_solution_status == highspy.kSolutionStatusFeasible) or (ms == highspy.HighsModelStatus.kOptimal)
    is_opt = (ms == highspy.HighsModelStatus.kOptimal)
    wrote = False
    if has_inc and abs(info.objective_function_value) < 1e20:
        sol_m = np.array(h.getSolution().col_value, dtype=np.float64)
        bits = (sol_m >= 0.5).astype(np.uint8)
        np.save(out_bits_npy, bits)
        wrote = True

    res = {
        "lp_status": lp_st,
        "lp_cost_lb": round(lp_cost_lb, 2) if lp_cost_lb is not None else None,
        "frac_cnt": frac_cnt,
        "hot_idx": hot_idx,
        "milp_status": ms_str,
        "milp_is_opt": bool(is_opt),
        "milp_cost_lb": round(dual_cost_lb, 2) if dual_cost_lb is not None else None,
        "milp_nodes": int(info.mip_node_count),
        "wrote": wrote,
        "dt": round(time.time() - t_m, 2),
    }
    with open(out_json, "w") as f:
        json.dump(res, f)
    print(f"L1_MILP_DONE status={ms_str} is_opt={is_opt} cost_lb={res['milp_cost_lb']} nodes={res['milp_nodes']} wrote={wrote} dt={res['dt']:.1f}s", flush=True)


def mode_bipartite(in_npz, out_json, out_bits_npy):
    data = np.load(in_npz)
    k = int(data["k"])
    c_obj = data["c_obj"]
    row_inds = data["row_inds"]
    col_inds = data["col_inds"]
    vals = data["vals"]
    n_rows = int(data["n_rows"])
    starts, c_arr, v_arr = build_csr(row_inds, col_inds, vals, n_rows)

    h = highspy.Highs()
    h.setOptionValue("threads", 1)
    h.setOptionValue("output_flag", False)
    h.setOptionValue("time_limit", 30.0)
    h.addCols(k, c_obj, np.zeros(k), np.ones(k), 0,
              np.array([], dtype=np.int32), np.array([], dtype=np.int32), np.array([], dtype=np.float64))
    h.addRows(n_rows, np.full(n_rows, -highspy.kHighsInf), np.ones(n_rows),
              len(v_arr), starts, c_arr, v_arr)
    h.run()
    st = h.modelStatusToString(h.getModelStatus())
    ok = (st == "Optimal")
    if ok:
        sol = np.array(h.getSolution().col_value, dtype=np.float64)
        np.save(out_bits_npy, (sol >= 0.5).astype(np.uint8))
    with open(out_json, "w") as f:
        json.dump({"status": st, "ok": ok}, f)


def main():
    mode = sys.argv[1]
    if mode == "lever1":
        mode_lever1(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), float(sys.argv[6]), sys.argv[7])
    elif mode == "bipartite":
        mode_bipartite(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        raise ValueError(f"Unknown mode: {mode}")


if __name__ == "__main__":
    main()
