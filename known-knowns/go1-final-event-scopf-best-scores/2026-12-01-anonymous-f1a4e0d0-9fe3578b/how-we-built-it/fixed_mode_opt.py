#!/usr/bin/env python3
"""Exact Fixed-Mode Extensive-Form SCOPF Polish + Alternating Outer Iterations on Scenario 55.
Warm-started from Run 56's Scenario 55 solution. Evaluates every candidate with untouched
official tools/GO1-Evaluation/evaluation.py on both RT and OF.
"""
import os, sys, time, json, lzma, tempfile, contextlib, io
import numpy as np
import casadi as ca

if not hasattr(np, "float_"):
    np.float_ = np.float64

ROOT = "."
sys.path.insert(0, os.path.join(ROOT, "tools", "GO1-Evaluation"))
sys.path.insert(0, os.path.join(ROOT, "runs", "2026-11-29-2335", "attempts", "evaluator-first", "code"))
sys.path.insert(0, os.path.join(ROOT, "runs", "2026-11-29-2335", "attempts", "optimizer", "code"))

import evaluation
import go1
import scopf
import ctgsolver

RT55 = os.path.join(ROOT, "runs", "2026-11-29-2335", "work", "Challenge_1_Final_Real-Time", "Network_03R-200", "scenario_55")
OF55 = os.path.join(ROOT, "runs", "2026-11-29-2335", "work", "Challenge_1_Final_Offline", "Network_03O-200", "scenario_55")
INIT_S1 = os.path.join(ROOT, "runs", "2026-11-29-2335", "claim", "object", "solution1.txt")
INIT_S2 = os.path.join(ROOT, "runs", "2026-11-29-2335", "claim", "object", "solution2.txt")


def eval_official(case_dir, s1, s2):
    with tempfile.TemporaryDirectory() as td:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            res = evaluation.run(
                os.path.join(case_dir, "case.raw"),
                os.path.join(case_dir, "case.rop"),
                os.path.join(case_dir, "case.con"),
                os.path.join(case_dir, "case.inl"),
                sol1_name=s1, sol2_name=s2,
                summary_name=os.path.join(td, "sum.csv"),
                detail_name=os.path.join(td, "det.csv"),
            )
        return tuple(float(x) if hasattr(x, "item") else x for x in res)


def write_sol_prec(D, base, ctgs, p1, p2, nd=12):
    s = D["sbase"]
    fmt = f"%.{nd}f"
    with open(p1, "w") as f:
        f.write("--bus section\ni, v(p.u.), theta(deg), b(MVAR at v = 1 p.u.)\n")
        for b in range(len(D["bus_id"])):
            f.write(f"%d, {fmt}, {fmt}, {fmt}\n" % (
                D["bus_id"][b], base["v"][b], np.degrees(base["th"][b]), base["bcs"][b] * s))
        f.write("--generator section\ni, id, p(MW), q(MVAR)\n")
        for g in range(len(D["gen_id"])):
            f.write(f"%d, '%s', {fmt}, {fmt}\n" % (
                D["gen_busnum"][g], D["gen_id"][g], base["pg"][g] * s, base["qg"][g] * s))
    with open(p2, "w") as f:
        for kk, (lab, _, _) in enumerate(D["K"]):
            c = ctgs[kk]
            f.write("--contingency\nlabel\n'%s'\n" % lab)
            f.write("--bus section\ni, v(p.u.), theta(deg), b(MVAR at v = 1 p.u.)\n")
            for b in range(len(D["bus_id"])):
                f.write(f"%d, {fmt}, {fmt}, {fmt}\n" % (
                    D["bus_id"][b], c["v"][b], np.degrees(c["th"][b]), c["bcs"][b] * s))
            f.write("--generator section\ni, id, p(MW), q(MVAR)\n")
            for g in range(len(D["gen_id"])):
                f.write(f"%d, '%s', {fmt}, {fmt}\n" % (
                    D["gen_busnum"][g], D["gen_id"][g], c["pg"][g] * s, c["qg"][g] * s))
            f.write(f"--delta section\ndelta(MW)\n{fmt}\n" % (c["delta"] * s))


def fixed_mode_extensive_scopf(D, N, base_init, ctgs_init, ext_list, dv_trust=None, tol=1e-10, max_iter=3000):
    """Build and solve an exact fixed-mode extensive-form SCOPF NLP warm-started at (base_init, ctgs_init).
    Each contingency kk in ext_list freezes its PV/PQ switching mode and active-power clipping mode
    to match ctgs_init[kk] (with exact complementarity constraints: zero relaxation gap!).
    """
    s = D["sbase"]
    nb, ng = N.nb, N.ng
    act = D["gen_stat"] == 1
    P = scopf.NLP()
    v = ca.SX.sym("v", nb)
    th = ca.SX.sym("th", nb)
    bcs = ca.SX.sym("bcs", nb)
    pg = ca.SX.sym("pg", ng)
    qg = ca.SX.sym("qg", ng)

    ref = int(np.argmax(np.where(act, D["pmax"], 0)))
    refbus = int(D["gen_bus"][ref])
    v0 = np.clip(base_init["v"], D["vmin"], D["vmax"])
    th0 = base_init["th"] - base_init["th"][refbus]
    b0 = np.clip(base_init["bcs"], D["bcs_min"], D["bcs_max"])
    plo = np.array([max(D["pmin"][g], D["cost_x"][g][0]) if act[g] else 0.0 for g in range(ng)])
    phi = np.array([min(D["pmax"][g], D["cost_x"][g][-1]) if act[g] else 0.0 for g in range(ng)])
    qlo = np.where(act, D["qmin"], 0.0)
    qhi = np.where(act, D["qmax"], 0.0)
    p0 = np.clip(base_init["pg"], plo, phi)
    q0 = np.clip(base_init["qg"], qlo, qhi)

    vlb = D["vmin"].copy()
    vub = D["vmax"].copy()
    if dv_trust is not None:
        vlb = np.maximum(vlb, v0 - dv_trust)
        vub = np.minimum(vub, v0 + dv_trust)

    thlb = np.full(nb, -ca.inf)
    thub = np.full(nb, ca.inf)
    thlb[refbus] = thub[refbus] = 0.0

    P.var(v, vlb, vub, v0)
    P.var(th, thlb, thub, th0)
    P.var(bcs, D["bcs_min"], D["bcs_max"], b0)
    P.var(pg, plo, phi, p0)
    P.var(qg, qlo, qhi, q0)

    L, T = D["L"], D["T"]
    lon = (L["st"] == 1).astype(float)
    ton = (T["st"] == 1).astype(float)
    scopf.cost_epi(P, D, pg, act)
    scopf.add_case(P, N, "b", v, th, bcs, pg, qg, lon, ton, L["rate"], T["rate"], 0.5)

    nK = len(D["K"])
    ctg_slices = []
    for kk in ext_list:
        lab, typ, el = D["K"][kk]
        actk = act.copy()
        lk = lon.copy()
        tk = ton.copy()
        if typ == "G":
            actk[el] = False
        elif typ == "L":
            lk[el] = 0.0
        else:
            tk[el] = 0.0

        c0 = ctgs_init[kk]
        vk = ca.SX.sym(f"v{kk}", nb)
        thk = ca.SX.sym(f"t{kk}", nb)
        bk = ca.SX.sym(f"b{kk}", nb)
        qk = ca.SX.sym(f"q{kk}", ng)
        dk = ca.SX.sym(f"d{kk}", 1)

        vk0 = np.clip(c0["v"], D["evmin"], D["evmax"])
        thk0 = c0["th"] - c0["th"][refbus]
        bk0 = np.clip(c0["bcs"], D["bcs_min"], D["bcs_max"])
        qlo_k = np.where(actk, D["qmin"], 0.0).copy()
        qhi_k = np.where(actk, D["qmax"], 0.0).copy()
        qk0 = np.clip(c0["qg"], qlo_k, qhi_k)
        dk0 = float(c0["delta"])

        # Determine exact PV/PQ mode from c0 vs base_init
        ia = np.where(actk)[0]
        gens_at = {}
        for g in ia:
            gens_at.setdefault(int(D["gen_bus"][g]), []).append(int(g))

        # Apply exact PV/PQ constraints per generator bus
        # Note: if bus voltage vk0 < v0 - 1e-7 -> all gens at bus at qmax and vk <= v
        #       if bus voltage vk0 > v0 + 1e-7 -> all gens at bus at qmin and vk >= v
        #       otherwise -> vk == v (PV mode)
        pv_buses = []
        pq_hi_buses = []  # v_k <= v, q_k = qmax
        pq_lo_buses = []  # v_k >= v, q_k = qmin
        for b, gl in sorted(gens_at.items()):
            dv = vk0[b] - v0[b]
            if dv < -1e-7 and all(D["qmax"][g] - qk0[g] < 1e-5 for g in gl):
                pq_hi_buses.append(b)
                for g in gl:
                    qlo_k[g] = qhi_k[g] = D["qmax"][g]
                    qk0[g] = D["qmax"][g]
            elif dv > 1e-7 and all(qk0[g] - D["qmin"][g] < 1e-5 for g in gl):
                pq_lo_buses.append(b)
                for g in gl:
                    qlo_k[g] = qhi_k[g] = D["qmin"][g]
                    qk0[g] = D["qmin"][g]
            else:
                pv_buses.append(b)

        # Active power clipping mode from c0['delta']
        part = actk & (D["alpha"] > 0)
        tgt0 = p0 + D["alpha"] * dk0
        pgk_exprs = []
        free_g, up_g, dn_g = [], [], []
        for g in range(ng):
            if not actk[g]:
                pgk_exprs.append(ca.SX(0.0))
            elif not part[g]:
                pgk_exprs.append(pg[g])
            else:
                if tgt0[g] >= D["pmax"][g] - 1e-8:
                    pgk_exprs.append(ca.SX(float(D["pmax"][g])))
                    up_g.append(g)
                elif tgt0[g] <= D["pmin"][g] + 1e-8:
                    pgk_exprs.append(ca.SX(float(D["pmin"][g])))
                    dn_g.append(g)
                else:
                    pgk_exprs.append(pg[g] + float(D["alpha"][g]) * dk)
                    free_g.append(g)
        pgk = ca.vertcat(*pgk_exprs)

        off0 = sum(e.shape[0] for e in P.x)
        P.var(vk, D["evmin"], D["evmax"], vk0)
        P.var(thk, thlb, thub, thk0)
        P.var(bk, D["bcs_min"], D["bcs_max"], bk0)
        P.var(qk, qlo_k, qhi_k, qk0)
        P.var(dk, [-ca.inf], [ca.inf], [dk0])
        ctg_slices.append((kk, off0, actk, part))

        if pv_buses:
            P.con(vk[pv_buses] - v[pv_buses], 0.0, 0.0)
        if pq_hi_buses:
            P.con(vk[pq_hi_buses] - v[pq_hi_buses], -ca.inf, 0.0)
        if pq_lo_buses:
            P.con(vk[pq_lo_buses] - v[pq_lo_buses], 0.0, ca.inf)

        if free_g:
            P.con(pg[free_g] + ca.DM(D["alpha"][free_g]) * dk, D["pmin"][free_g], D["pmax"][free_g])
        if up_g:
            P.con(pg[up_g] + ca.DM(D["alpha"][up_g]) * dk, D["pmax"][up_g], ca.inf)
        if dn_g:
            P.con(pg[dn_g] + ca.DM(D["alpha"][dn_g]) * dk, -ca.inf, D["pmin"][dn_g])

        scopf.add_case(P, N, f"k{kk}", vk, thk, bk, pgk, qk, lk, tk, L["ratec"], T["ratec"], 0.5 / nK)

    opts = {
        "ipopt.tol": tol,
        "ipopt.acceptable_tol": 1e-8,
        "ipopt.max_iter": max_iter,
        "ipopt.mu_init": 1e-4,
    }
    x, f, st = scopf.solve(P, opts=opts)
    off = 0
    base_new = {}
    for nm, n in (("v", nb), ("th", nb), ("bcs", nb), ("pg", ng), ("qg", ng)):
        base_new[nm] = x[off:off + n]
        off += n

    # Extract warm contingency solutions for modelled contingencies
    ctg_warm = {}
    for kk, off0, actk, part in ctg_slices:
        vks = x[off0:off0 + nb]
        ths = x[off0 + nb:off0 + 2 * nb]
        bks = x[off0 + 2 * nb:off0 + 3 * nb]
        qks = x[off0 + 3 * nb:off0 + 3 * nb + ng]
        dval = float(x[off0 + 3 * nb + ng])
        pgk_v = np.where(actk, base_new["pg"], 0.0)
        pgk_v = np.where(part, np.clip(base_new["pg"] + D["alpha"] * dval, D["pmin"], D["pmax"]), pgk_v)
        ctg_warm[kk] = dict(v=vks, th=ths, bcs=bks, qg=qks, pg=pgk_v, delta=dval)
    return base_new, ctg_warm, f, st


def main():
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.time()

    D = go1.read_case(RT55)
    N = scopf.Net(D)
    C = ctgsolver.CtgSolver(D, N)

    base_cur, ctgs_cur = go1.read_solution(D, INIT_S1, INIT_S2)
    E0 = go1.evaluate(D, base_cur, ctgs_cur)
    r0 = eval_official(RT55, INIT_S1, INIT_S2)
    print(f"START (Run 56): go1={E0['obj']:.9f} official_RT={r0[0]:.9f} cost={r0[1]:.6f} pen={r0[2]:.6f} infeas={r0[5]}", flush=True)

    best_obj = r0[0]
    best_base = base_cur
    best_ctgs = ctgs_cur

    # Initial ext: all contingencies with raw penalty > 0.1 + Run 56's ext set
    run56_ext = [16, 39, 40, 41, 45, 56, 69, 74, 75, 76, 77, 78, 85]
    top_pen = [int(k) for k in np.argsort(-E0["pen_ctg"]) if E0["pen_ctg"][k] > 0.1]
    ext = sorted(set(run56_ext) | set(top_pen))
    print(f"Initial ext ({len(ext)} contingencies): {ext}", flush=True)

    # Outer rounds: fixed-mode exact extensive-form SCOPF
    for rnd, (dv_tr, label) in enumerate([
        (0.02, "fixed_mode_r0_tr002"),
        (None, "fixed_mode_r1_free"),
        (None, "fixed_mode_r2_free"),
    ]):
        tr0 = time.time()
        print(f"\n--- Round {rnd} ({label}): ext={len(ext)}, dv_trust={dv_tr} ---", flush=True)
        base_new, ctg_warm, f_ext, st = fixed_mode_extensive_scopf(D, N, best_base, best_ctgs, ext, dv_trust=dv_tr)
        print(f"  extensive NLP: status={st} f_ext={f_ext:.6f} ({time.time()-tr0:.1f}s)", flush=True)
        if st not in ("Solve_Succeeded", "Solved_To_Acceptable_Level"):
            print("  skipping round due to NLP status", flush=True)
            continue

        # Sweep all 100 contingencies: for modelled contingencies use warm start, for others warm from best_ctgs[kk]
        ctgs_new = []
        n_improved_ctg = 0
        for kk in range(len(D["K"])):
            # Use warm-solved modelled contingency if feasible, else re-solve with CtgSolver
            if kk in ctg_warm:
                # Check if ctg_warm[kk] is already feasible & optimal, AND also try CtgSolver to see if mode switch lowers pen
                cw = ctg_warm[kk]
                c_sol, pen_sol, comp_sol, st2, _ = C.solve(base_new, kk)
                # Evaluate both cw and c_sol individually via go1
                E_w = go1.evaluate(D, base_new, [cw if j == kk else best_ctgs[j] for j in range(len(D["K"]))])
                E_s = go1.evaluate(D, base_new, [c_sol if j == kk else best_ctgs[j] for j in range(len(D["K"]))])
                if E_s["pen_ctg"][kk] < E_w["pen_ctg"][kk] - 1e-6 and E_s["feasible"]:
                    ctgs_new.append(c_sol)
                else:
                    ctgs_new.append(cw)
            else:
                c_sol, pen_sol, comp_sol, st2, _ = C.solve(base_new, kk)
                ctgs_new.append(c_sol)

        E_new = go1.evaluate(D, base_new, ctgs_new)
        s1_tmp = os.path.join(out_dir, f"{label}_sol1.txt")
        s2_tmp = os.path.join(out_dir, f"{label}_sol2.txt")
        write_sol_prec(D, base_new, ctgs_new, s1_tmp, s2_tmp, nd=12)
        rr = eval_official(RT55, s1_tmp, s2_tmp)
        ro = eval_official(OF55, s1_tmp, s2_tmp)
        print(f"  round {rnd} official RT={rr[0]:.9f} OF={ro[0]:.9f} cost={rr[1]:.6f} pen={rr[2]:.6f} max_nonobj={rr[4]:.3e} infeas={rr[5]}/{ro[5]} ({time.time()-tr0:.1f}s)", flush=True)

        # Check newly binding contingencies
        pk = E_new["pen_ctg"]
        worst = [int(k) for k in np.argsort(-pk) if pk[k] > 0.5]
        print(f"  top 8 ctg pens: " + ", ".join(f"{k}:{pk[k]:.2f}" for k in np.argsort(-pk)[:8]), flush=True)
        ext = sorted(set(ext) | set(worst[:12]))

        if rr[5] == 0 and ro[5] == 0 and rr[0] < best_obj - 1e-6:
            best_obj = rr[0]
            best_base = base_new
            best_ctgs = ctgs_new
            write_sol_prec(D, best_base, best_ctgs, os.path.join(out_dir, "best_solution1.txt"), os.path.join(out_dir, "best_solution2.txt"), nd=12)
            print(f"  *** NEW BEST (nd=12): {best_obj:.9f} (gain vs Run 56: {r0[0] - best_obj:+.6f} USD/h) ***", flush=True)

    # Test 13, 14, 15 decimal formatting on best solution + xz -9 size
    print("\n=== PRECISION & XZ SIZE CHECK ON BEST SOLUTION ===", flush=True)
    for nd in (12, 13, 14, 15):
        p1 = os.path.join(out_dir, f"best_d{nd}_sol1.txt")
        p2 = os.path.join(out_dir, f"best_d{nd}_sol2.txt")
        write_sol_prec(D, best_base, best_ctgs, p1, p2, nd=nd)
        rr = eval_official(RT55, p1, p2)
        ro = eval_official(OF55, p1, p2)
        xz_sz = len(lzma.compress(open(p2, "rb").read(), preset=9))
        print(f"  nd={nd}: RT={rr[0]:.9f} OF={ro[0]:.9f} infeas={rr[5]}/{ro[5]} max_nonobj={rr[4]:.3e} sol2_xz9={xz_sz} (<1MB:{xz_sz<1_000_000})", flush=True)

    print(f"\nDONE optimizer total={time.time()-t0:.1f}s best_nd12={best_obj:.9f}", flush=True)


if __name__ == "__main__":
    main()
