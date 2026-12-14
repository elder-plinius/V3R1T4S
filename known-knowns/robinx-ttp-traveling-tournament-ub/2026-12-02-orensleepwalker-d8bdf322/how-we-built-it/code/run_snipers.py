"""
Option 2 Targeted Sniper Campaign (`LINE10` +2, `CIRC38` +26, `LINE28` +62)
(`scans/2026-11-28-ttp-charlie/run_snipers.py`)

100% Fresh Starts (ZERO record XMLs read until final dual verification):
  1. LINE10 (n=10, UB=302): 60s 6-core ttsa_v4 melt -> 300s full-league warm-started exact 1D CP-SAT
     -> 300s bounded-cost (travel <= 300) exact 1D CP-SAT feasibility hunt!
  2. CIRC38 (n=38, UB=11170): 1400s 6-core ttsa_v4 targeting sh={2,3,4} (incl. seed 810011!)
     -> 300s CP-SAT polish!
  3. LINE28 (n=28, UB=5860): Staggered P_3 + Phase-2 QAP -> 1200s 6-core slow-anneal ttsa_classic
     (beta=0.9995, maxC=8000) -> 240s CP-SAT polish!
"""
from concurrent.futures import ThreadPoolExecutor
import datetime
import json
import os
import random
import resource
import subprocess
import sys
import time
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import staggered_p3 as sp3  # noqa: E402

TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
TTSA_CLASSIC = os.path.join(CHARLIE_DIR, "ttsa_classic")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def bank_if_win(name: str, rows, tr: int, ub: int):
    if tr < ub:
        out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{tr}.xml")
        tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
        ver = tio.verify_solution_xml(name, out_xml)
        assert ver["travel"] == tr
        print(
            f"[{now_s()}] *** BANKED WORLD RECORD {name}: {tr} vs {ub} ({tr - ub:+d}, "
            f"{100.0*(tr-ub)/ub:+.2f}%, diff={ver['diff_pct']:.1f}%) | {out_xml} | sha={ver['sha256'][:12]} ***",
            flush=True,
        )
        return True, ver
    return False, None


def solve_full_1d_line10(D, hint_rows=None, ub_cap=None, secs=300.0, workers=6, seed=42):
    """Exact full-league 1D linear CP-SAT for LINE10 (n=10, R=18, 0 fixed games!)."""
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass

    n = 10
    R = 18
    x_c = [D[(0, j)] for j in range(n)]
    mx_x = max(x_c)
    m = cp_model.CpModel()

    g = {}
    for h in range(n):
        for a in range(n):
            if h == a:
                continue
            for s in range(R):
                v = m.NewBoolVar("")
                if hint_rows is not None:
                    m.AddHint(v, 1 if hint_rows[h][s] == a + 1 else 0)
                g[h, a, s] = v

    # 1. Exactly 1 game per team per slot
    for s in range(R):
        for t in range(n):
            lits = [g[t, a, s] for a in range(n) if a != t] + [g[h, t, s] for h in range(n) if h != t]
            m.AddExactlyOne(lits)

    # 2. Every ordered pair (h, a) meets exactly once
    for h in range(n):
        for a in range(n):
            if h != a:
                m.AddExactlyOne([g[h, a, s] for s in range(R)])

    # 3. Hard SE1
    for i in range(n):
        for j in range(i + 1, n):
            for s in range(R - 1):
                m.AddAtMostOne([g[i, j, s], g[j, i, s], g[i, j, s + 1], g[j, i, s + 1]])

    # 4. Hard CA3 + Home indicator
    is_h = {}
    for t in range(n):
        for s in range(R):
            hv = m.NewBoolVar("")
            if hint_rows is not None:
                m.AddHint(hv, 1 if hint_rows[t][s] > 0 else 0)
            m.Add(hv == sum(g[t, a, s] for a in range(n) if a != t))
            is_h[t, s] = hv
        for s0 in range(R - 3):
            w4 = sum(is_h[t, s0 + k] for k in range(4))
            m.Add(w4 >= 1)
            m.Add(w4 <= 3)

    # Light symmetry breaking when no hint: team 0 is HOME in slot 0
    if hint_rows is None:
        m.Add(is_h[0, 0] == 1)

    # 5. Exact linear L1 travel
    obj_terms = []
    for t in range(n):
        pos = [x_c[t]]
        for s in range(R):
            pv = m.NewIntVar(0, mx_x, "")
            if hint_rows is not None:
                cur_c = x_c[t] if hint_rows[t][s] > 0 else x_c[-hint_rows[t][s] - 1]
                m.AddHint(pv, cur_c)
            expr = x_c[t] * is_h[t, s] + sum(x_c[h] * g[h, t, s] for h in range(n) if h != t)
            m.Add(pv == expr)
            pos.append(pv)
        pos.append(x_c[t])
        for idx in range(R + 1):
            dv = m.NewIntVar(0, mx_x, "")
            m.Add(dv >= pos[idx + 1] - pos[idx])
            m.Add(dv >= pos[idx] - pos[idx + 1])
            obj_terms.append(dv)

    tot = sum(obj_terms)
    if ub_cap is not None:
        m.Add(tot <= ub_cap)
    m.Minimize(tot)

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = float(secs)
    sv.parameters.num_workers = int(workers)
    sv.parameters.random_seed = int(seed)
    st = sv.Solve(m)
    st_name = sv.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, None, st_name

    new_rows = [[0] * R for _ in range(n)]
    for (h, a, s), v in g.items():
        if sv.Value(v):
            new_rows[h][s] = a + 1
            new_rows[a][s] = -(h + 1)
    tr = pol.eval_sched_travel(D, new_rows)
    return new_rows, tr, st_name


def sniper_line10(bmap):
    print(f"\n[{now_s()}] === SNIPER 1: LINE10 (n=10, UB=302, ILB=288) ===", flush=True)
    I = tio.TC.load(tio.inst_xml_path("LINE10"))
    D = I["D"]
    ub = bmap["LINE10"]["target_ub"]
    dp = os.path.join(tio.WORK_DIR, "_sn_LINE10.dist")
    tio.write_dist_file("LINE10", dp)

    # Step 1: 60s 6-core ttsa_v4 random melt to get a 304/306 fresh warm start
    def rw(w_i):
        op = os.path.join(tio.WORK_DIR, f"_sn_L10_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_sn_L10_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        subprocess.run([TTSA_V4, dp, "60.0", str(701001 + w_i * 10007), "2", op, jp], check=True)
        return json.load(open(jp)), op, jp

    with ThreadPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(rw, range(6)))
    outs.sort(key=lambda z: z[0]["best"])
    seed_rows = tio.read_sched_file(outs[0][1])
    seed_tr = outs[0][0]["best"]
    print(f"[{now_s()}] [LINE10] 60s ttsa_v4 seed={seed_tr} (all={[z[0]['best'] for z in outs]})", flush=True)
    for _, op, jp in outs:
        for p in (op, jp):
            if os.path.exists(p):
                os.remove(p)
    if os.path.exists(dp):
        os.remove(dp)

    won, _ = bank_if_win("LINE10", seed_rows, seed_tr, ub)
    if won:
        return

    # Step 2: 300s full-league exact 1D CP-SAT warm-started from seed_rows
    r1, tr1, st1 = solve_full_1d_line10(D, hint_rows=seed_rows, ub_cap=None, secs=300.0, workers=6, seed=101)
    print(f"[{now_s()}] [LINE10] Full 1D CP-SAT (warm 300s): tr={tr1} status={st1}", flush=True)
    if r1 is not None:
        won, _ = bank_if_win("LINE10", r1, tr1, ub)
        if won:
            return

    # Step 3: 300s bounded-cost (travel <= 300) exact 1D CP-SAT hunt (no hint, symmetry broken)
    r2, tr2, st2 = solve_full_1d_line10(D, hint_rows=None, ub_cap=300, secs=300.0, workers=6, seed=202)
    print(f"[{now_s()}] [LINE10] Full 1D CP-SAT (bound<=300, 300s): tr={tr2} status={st2}", flush=True)
    if r2 is not None:
        bank_if_win("LINE10", r2, tr2, ub)


def sniper_circ38(bmap):
    print(f"\n[{now_s()}] === SNIPER 2: CIRC38 (n=38, UB=11170, prev best=11196 +26) ===", flush=True)
    bi = bmap["CIRC38"]
    n = bi["n"]
    ub = bi["target_ub"]
    I = tio.TC.load(tio.inst_xml_path("CIRC38"))
    D = I["D"]
    dp = os.path.join(tio.WORK_DIR, "_sn_CIRC38.dist")
    tio.write_dist_file("CIRC38", dp)

    # Build 6 tight-seam fresh sweep seeds: w_i=0,1,2 use cfg_idx=1 (sh=3, incl. exact seed 810011!), w_i=3..5 use cfg=0,2,3
    cfgs = [
        (1, 810011, 10),
        (1, 810999, 10),
        (1, 811777, 11),
        (0, 812555, 10),
        (2, 813333, 10),
        (3, 814111, 10),
    ]
    in_files = []
    for w_i, (ci, sd, md) in enumerate(cfgs):
        sw_rows = rts.build_fresh_sweep_seed("CIRC38", D, n, ci)
        ip = os.path.join(tio.WORK_DIR, f"_sn_C38_in{w_i}.sched")
        tio.write_sched_file(sw_rows, ip)
        in_files.append(ip)

    def rw(w_i):
        ci, sd, md = cfgs[w_i]
        op = os.path.join(tio.WORK_DIR, f"_sn_C38_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_sn_C38_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        subprocess.run([TTSA_V4, dp, "1350.0", str(sd), str(md), op, jp, in_files[w_i]], check=True)
        return json.load(open(jp)), op, jp

    with ThreadPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(rw, range(6)))
    outs.sort(key=lambda z: z[0]["best"])
    bst, bop, _ = outs[0]
    ttsa_best = bst["best"]
    best_rows = tio.read_sched_file(bop)
    print(
        f"[{now_s()}] [CIRC38] 1350s ttsa_v4 best={ttsa_best} (UB={ub}, {ttsa_best - ub:+d}) "
        f"seeds={[z[0]['best'] for z in outs]} last_imp={bst['last_imp_sec']:.0f}s/1350s",
        flush=True,
    )
    pol_rows, _, final_tr = pol.polish_schedule_cpsat("CIRC38", best_rows, total_secs=270.0, workers=6, seed=3838)
    print(f"[{now_s()}] [CIRC38] After 270s CP-SAT: {final_tr} (UB={ub}, {final_tr - ub:+d})", flush=True)
    bank_if_win("CIRC38", pol_rows, final_tr, ub)

    for _, op, jp in outs:
        for p in (op, jp):
            if os.path.exists(p):
                os.remove(p)
    for p in in_files + [dp]:
        if os.path.exists(p):
            os.remove(p)


def sniper_line28(bmap):
    print(f"\n[{now_s()}] === SNIPER 3: LINE28 (n=28, UB=5860, prev P3+v4=5922 +62) ===", flush=True)
    bi = bmap["LINE28"]
    n = bi["n"]
    ub = bi["target_ub"]
    I = tio.TC.load(tio.inst_xml_path("LINE28"))
    D = I["D"]
    dp = os.path.join(tio.WORK_DIR, "_sn_LINE28.dist")
    tio.write_dist_file("LINE28", dp)

    # Build best Staggered P_3 start
    rows0, tr0, ok, vc = sp3.build_staggered_p3(D, n, apex_pos=14, polish_swaphomes=True)
    ip = os.path.join(tio.WORK_DIR, "_sn_L28_in.sched")
    tio.write_sched_file(rows0, ip)
    print(f"[{now_s()}] [LINE28] Staggered P_3 start={tr0} (UB={ub}, {tr0 - ub:+d})", flush=True)

    # 6 slow-anneal ttsa_classic workers (beta=0.9995, maxC=8000) for 1200s!
    t0_mults = [0.10, 0.14, 0.18, 0.24, 0.32, 0.42]

    def rw(w_i):
        op = os.path.join(tio.WORK_DIR, f"_sn_L28_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_sn_L28_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        subprocess.run([TTSA_CLASSIC, dp, "1200.0", str(280001 + w_i * 10007), f"{t0_mults[w_i]:.3f}", op, jp, ip], check=True)
        return json.load(open(jp)), op, jp

    with ThreadPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(rw, range(6)))
    outs.sort(key=lambda z: z[0]["best"])
    bst, bop, _ = outs[0]
    ttsa_best = bst["best"]
    best_rows = tio.read_sched_file(bop)
    print(
        f"[{now_s()}] [LINE28] 1200s slow-classic best={ttsa_best} (UB={ub}, {ttsa_best - ub:+d}) "
        f"seeds={[z[0]['best'] for z in outs]} reheats={bst['reheats']} last_imp={bst['last_imp_sec']:.0f}s/1200s",
        flush=True,
    )
    pol_rows, _, final_tr = pol.polish_schedule_cpsat("LINE28", best_rows, total_secs=240.0, workers=6, seed=2828)
    print(f"[{now_s()}] [LINE28] After 240s CP-SAT: {final_tr} (UB={ub}, {final_tr - ub:+d})", flush=True)
    bank_if_win("LINE28", pol_rows, final_tr, ub)

    for _, op, jp in outs:
        for p in (op, jp):
            if os.path.exists(p):
                os.remove(p)
    for p in (dp, ip):
        if os.path.exists(p):
            os.remove(p)


def main():
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="snipers_opt2", targets=["LINE10", "CIRC38", "LINE28"])
    sniper_line10(bmap)
    sniper_circ38(bmap)
    sniper_line28(bmap)
    tio.log_pid("done", stage="snipers_opt2")
    print(f"\n[{now_s()}] === ALL 3 SNIPER SHOTS COMPLETE ===", flush=True)


if __name__ == "__main__":
    main()
