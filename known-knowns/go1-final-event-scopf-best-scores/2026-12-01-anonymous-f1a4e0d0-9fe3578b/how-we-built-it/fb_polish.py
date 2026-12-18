#!/usr/bin/env python3
"""far-import lens: Best-of-Pool per-contingency complementarity polish using
smoothed Fischer-Burmeister (FB) and Chen-Harker-Kanzow-Smale (CHKS) complementarity
from unilateral contact mechanics, warm-started from the best Scenario 55 solution.
Verifies every improvement with untouched official tools/GO1-Evaluation/evaluation.py.
"""
import os, sys, time, lzma, tempfile, contextlib, io
import numpy as np
import casadi as ca

if not hasattr(np, "float_"):
    np.float_ = np.float64

ROOT = "."
sys.path.insert(0, os.path.join(ROOT, "tools", "GO1-Evaluation"))
sys.path.insert(0, os.path.join(ROOT, "runs", "2026-11-29-2335", "attempts", "evaluator-first", "code"))
sys.path.insert(0, os.path.join(ROOT, "runs", "2026-11-29-2335", "attempts", "optimizer", "code"))
sys.path.insert(0, os.path.join(ROOT, "runs", "2026-12-01-1136", "attempts", "optimizer", "code"))

import evaluation, go1, scopf, ctgsolver, fixed_mode_opt

RT55 = os.path.join(ROOT, "runs", "2026-11-29-2335", "work", "Challenge_1_Final_Real-Time", "Network_03R-200", "scenario_55")
OF55 = os.path.join(ROOT, "runs", "2026-11-29-2335", "work", "Challenge_1_Final_Offline", "Network_03O-200", "scenario_55")


def build_smooth_solvers(C, D, N, kind="fb", eps_list=(1e-2, 1e-4, 1e-6)):
    nb, ng, ngb = C.nb, C.ng, C.ngb
    P = C.P
    x = ca.vertcat(*P.x)
    g = ca.vertcat(*P.g)
    q = x[3 * nb:3 * nb + ng]
    i_dp = 3 * nb + ng + 1
    dp = x[i_dp:i_dp + ngb]
    dmn = x[i_dp + ngb:i_dp + 2 * ngb]
    ip = C.i_pgk
    pk = x[ip:ip + ng]
    sp = x[ip + ng:ip + 2 * ng]
    sm = x[ip + 2 * ng:ip + 3 * ng]
    gm_ = C.p_sym[nb + ng + N.nl + N.nt: nb + 2 * ng + N.nl + N.nt]
    mf = C.p_sym[nb + 2 * ng + N.nl + N.nt: nb + 3 * ng + N.nl + N.nt]
    pos = {b: m for m, b in enumerate(C.gb)}
    solvers = {}
    for idx, eps in enumerate(eps_list):
        if kind == "fb":
            phi = lambda a, b, e=eps: a + b - ca.sqrt(a**2 + b**2 + e**2)
        else:
            # Chen-Harker-Kanzow-Smale (CHKS) smoothing
            phi = lambda a, b, e=eps: a + b - ca.sqrt((a - b)**2 + 4 * e**2)
        rows = []
        for gi in np.where(C.act)[0]:
            m = pos[int(D["gen_bus"][gi])]
            rows += [
                gm_[gi] * phi(dmn[m], D["qmax"][gi] - q[gi]),
                gm_[gi] * phi(dp[m], q[gi] - D["qmin"][gi]),
                mf[gi] * phi(sp[gi], D["pmax"][gi] - pk[gi]),
                mf[gi] * phi(sm[gi], pk[gi] - D["pmin"][gi]),
            ]
        G = ca.vertcat(g, *rows)
        o = {
            "ipopt.print_level": 0, "print_time": 0, "ipopt.max_iter": 2000,
            "ipopt.tol": 1e-10, "ipopt.acceptable_tol": 1e-8,
            "ipopt.mu_strategy": "adaptive", "ipopt.bound_relax_factor": 0.0,
            "ipopt.honor_original_bounds": "yes",
        }
        solvers[eps] = (ca.nlpsol(f"{kind}_{idx}", "ipopt", {"x": x, "f": C.pen_f, "g": G, "p": C.p_sym}, o), len(rows))
    return solvers


def pack_ctg_x0(C, D, base, c_init, lbx, ubx, actk, part):
    nb, ng, ngb = C.nb, C.ng, C.ngb
    q0 = 3 * nb
    i_dp = q0 + ng + 1
    i_dm = i_dp + ngb
    ip = C.i_pgk
    x0 = np.zeros(len(C.lbx0))
    x0[:nb] = np.clip(c_init["v"], D["evmin"], D["evmax"])
    x0[nb:2 * nb] = c_init["th"] - c_init["th"][C.refbus]
    x0[2 * nb:3 * nb] = np.clip(c_init["bcs"], D["bcs_min"], D["bcs_max"])
    x0[q0:q0 + ng] = np.clip(c_init["qg"], lbx[q0:q0 + ng], ubx[q0:q0 + ng])
    x0[q0 + ng] = float(c_init["delta"])
    for m, b in enumerate(C.gb):
        dv = x0[b] - base["v"][b]
        if dv > 0:
            x0[i_dp + m] = dv
        else:
            x0[i_dm + m] = -dv
    x0[ip:ip + ng] = np.clip(c_init["pg"], lbx[ip:ip + ng], ubx[ip:ip + ng])
    return x0


def run_smooth(C, D, base, kk, solvers, eps_list, c_init=None, delta_shift=0.0):
    nb, ng = C.nb, C.ng
    q0 = 3 * nb
    ip = C.i_pgk
    L, T = D["L"], D["T"]
    _, typ, el = D["K"][kk]
    actk = C.act.copy()
    lm = (L["st"] == 1).astype(float)
    tm = (T["st"] == 1).astype(float)
    if typ == "G":
        actk[el] = False
    elif typ == "L":
        lm[el] = 0.0
    else:
        tm[el] = 0.0
    lbx = C.lbx0.copy()
    ubx = C.ubx0.copy()
    lbx[q0:q0 + ng] = np.where(actk, D["qmin"], 0)
    ubx[q0:q0 + ng] = np.where(actk, D["qmax"], 0)
    lbx[ip:ip + ng] = np.where(actk, D["pmin"], 0)
    ubx[ip:ip + ng] = np.where(actk, D["pmax"], 0)
    part = actk & (D["alpha"] > 0)
    ubx[ip + ng:ip + 2 * ng] = np.where(part, np.inf, 0)
    ubx[ip + 2 * ng:ip + 3 * ng] = np.where(part, np.inf, 0)
    pvec = np.concatenate([base["v"], base["pg"], lm, tm, actk.astype(float), part.astype(float), 0 * part, 0 * part, [0.0]])

    if c_init is not None:
        xx = pack_ctg_x0(C, D, base, c_init, lbx, ubx, actk, part)
    else:
        xx = np.zeros(len(C.lbx0))
        xx[:nb] = np.clip(base["v"], D["evmin"], D["evmax"])
        xx[nb:2 * nb] = base["th"] - base["th"][C.refbus]
        xx[2 * nb:3 * nb] = base["bcs"]
        xx[q0:q0 + ng] = np.clip(base["qg"], lbx[q0:q0 + ng], ubx[q0:q0 + ng])
        xx[ip:ip + ng] = np.where(actk, base["pg"], 0)
    xx[q0 + ng] += delta_shift

    for eps in eps_list:
        S, nr = solvers[eps]
        r = S(x0=xx, lbx=lbx, ubx=ubx, lbg=np.concatenate([C.lbg0, np.zeros(nr)]), ubg=np.concatenate([C.ubg0, np.zeros(nr)]), p=pvec)
        xx = np.array(r["x"]).ravel()
    xp, stp = C.polish(xx, lbx, ubx, pvec, actk, part)
    dval = float(xp[q0 + ng])
    vks = xp[:nb]
    ths = xp[nb:2 * nb]
    bks = xp[2 * nb:3 * nb]
    qks = xp[q0:q0 + ng]
    pgk = np.where(actk, base["pg"], 0.0)
    pgk = np.where(part, np.clip(base["pg"] + D["alpha"] * dval, D["pmin"], D["pmax"]), pgk)
    return dict(v=vks, th=ths, bcs=bks, qg=qks, pg=pgk, delta=dval), stp


def main():
    s1_in, s2_in, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.time()
    D = go1.read_case(RT55)
    N = scopf.Net(D)
    C = ctgsolver.CtgSolver(D, N)

    base, ctgs = go1.read_solution(D, s1_in, s2_in)
    r_init = fixed_mode_opt.eval_official(RT55, s1_in, s2_in)
    E0 = go1.evaluate(D, base, ctgs)
    print(f"INPUT: official RT={r_init[0]:.9f} cost={r_init[1]:.6f} pen={r_init[2]:.6f} infeas={r_init[5]}", flush=True)

    fb_solvers = build_smooth_solvers(C, D, N, kind="fb", eps_list=(1e-3, 1e-5))
    chks_solvers = build_smooth_solvers(C, D, N, kind="chks", eps_list=(1e-3, 1e-5))

    # Target all contingencies with raw penalty > 1.0
    pk0 = E0["pen_ctg"]
    targets = [int(k) for k in np.argsort(-pk0) if pk0[k] > 1.0]
    print(f"Polishing {len(targets)} nonzero-penalty contingencies: {targets}", flush=True)

    ctgs_best = [dict(c) for c in ctgs]
    total_raw_saved = 0.0
    for kk in targets:
        lab = D["K"][kk][0]
        best_p = pk0[kk]
        best_src = "input"
        cands = [
            ("chks_warm", chks_solvers, (1e-3, 1e-5), ctgs[kk], 0.0),
            ("fb_warm", fb_solvers, (1e-3, 1e-5), ctgs[kk], 0.0),
            ("chks_cold", chks_solvers, (1e-3, 1e-5), None, 0.0),
        ]
        if best_p > 1000.0:
            cands.append(("chks_dplus", chks_solvers, (1e-3, 1e-5), ctgs[kk], 0.3))
            cands.append(("chks_dminus", chks_solvers, (1e-3, 1e-5), ctgs[kk], -0.3))
        for name, solv, epsl, cini, dsh in cands:
            c_try, stp = run_smooth(C, D, base, kk, solv, epsl, c_init=cini, delta_shift=dsh)
            E_try = go1.evaluate(D, base, [c_try if j == kk else ctgs_best[j] for j in range(len(D["K"]))])
            p_try = E_try["pen_ctg"][kk]
            if E_try["feasible"] and p_try < best_p - 1e-5:
                saved = best_p - p_try
                best_p = p_try
                ctgs_best[kk] = c_try
                best_src = name
        diff_raw = pk0[kk] - best_p
        total_raw_saved += diff_raw
        print(f"  ctg {kk:3d} ({lab:16s}): {pk0[kk]:9.4f} -> {best_p:9.4f} (saved {diff_raw:+8.4f} raw, {0.5/len(D['K'])*diff_raw:+.6f} w; via {best_src})", flush=True)

    # Test nd=12, 13, 14 precision and official evaluation on RT and OF
    for nd in (12, 13, 14):
        p1 = os.path.join(out_dir, f"polished_d{nd}_sol1.txt")
        p2 = os.path.join(out_dir, f"polished_d{nd}_sol2.txt")
        fixed_mode_opt.write_sol_prec(D, base, ctgs_best, p1, p2, nd=nd)
        rr = fixed_mode_opt.eval_official(RT55, p1, p2)
        ro = fixed_mode_opt.eval_official(OF55, p1, p2)
        xz_sz = len(lzma.compress(open(p2, "rb").read(), preset=9))
        print(f"POLISHED nd={nd}: RT={rr[0]:.9f} OF={ro[0]:.9f} cost={rr[1]:.6f} pen={rr[2]:.6f} max_nonobj={rr[4]:.3e} infeas={rr[5]}/{ro[5]} xz9={xz_sz} (<1MB:{xz_sz<1_000_000})", flush=True)
    print(f"DONE far-import total={time.time()-t0:.1f}s total_raw_saved={total_raw_saved:.4f}", flush=True)


if __name__ == "__main__":
    main()
