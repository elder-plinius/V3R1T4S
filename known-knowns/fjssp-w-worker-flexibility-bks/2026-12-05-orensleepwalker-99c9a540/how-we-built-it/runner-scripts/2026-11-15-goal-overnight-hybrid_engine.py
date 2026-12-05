"""Hybrid Multi-Engine Solver for FJSSP-W (9 Remaining Open Instances).
Combines:
1. Iterative Carlier / Edge-Finding Head-Tail Domain Tightening & Linear Carlier Cuts
2. Disjunctive-Graph Tabu Search + Active Gap-Insertion Decoding + Bidirectional Justification
3. 7-Operator Adaptive Critical-Path LNS (ALNS-CPSAT):
   - Op 0: CritEdgeFlip (Guided Tabu Critical-Edge Reversal S[u] >= E[v] + Elite Pool diversification)
   - Op 1: CritWorkerShift (Forced Critical Worker/Machine Reassignment + Elite Pool diversification)
   - Op 2: SlidingWindowCompress (Time-window ruin with total completion time compression)
   - Op 3: CritAndJobRuin (Critical path + tightest jobs + bottleneck jobs)
   - Op 4: BottleneckResourceRuin (Critical path + top bottleneck machines/workers)
   - Op 5: FreeMWFixedOrder (Global worker/machine re-optimization over fixed non-critical DAG order)
   - Op 6: PathRelinkingCrossover (Crossover between distinct schedules in the Elite Pool)
4. Tight Global CP-SAT with Carlier Linear Cuts, Unconditional Intervals, and 100% Complete Hints.

Usage:
  python -I hybrid_engine.py <cell> <instance.fjs> <pr868> <total_seconds> <workers> <seed> <out.json> [mode]
  mode: 'hybrid' (default: ALNS + Tabu + Tight Global), 'alns_only', 'global_only'
"""
import os, sys, json, time, glob, random, heapq, resource
from pathlib import Path

# Enforce 4 GB memory fence
try:
    max_mem = 4 * 1024 * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (max_mem, max_mem))
except Exception:
    pass

PR868_DIR = "WORKSPACE/scans/2026-11-15-pr868-filter"
sys.path.insert(0, os.path.join(PR868_DIR, "attempts/common/code"))
import fjsspw
from ortools.sat.python import cp_model


def compute_heads_tails(J, M, W, jobs, H_ub=None):
    """Compute job-precedence + iterative machine Carlier heads and tails."""
    heads, tails = {}, {}
    for j, ops in enumerate(jobs):
        min_ds = [min(alt.values()) for alt in ops]
        cur = 0
        for o, md in enumerate(min_ds):
            heads[j, o] = cur
            cur += md
        cur = 0
        for o in range(len(ops) - 1, -1, -1):
            tails[j, o] = cur
            cur += min_ds[o]

    # Iterative Carlier edge-finding on fixed-machine operations
    for _ in range(3):
        changed = False
        for m in range(1, M + 1):
            m_ops = [
                (j, o, min(alt.values()))
                for j, ops in enumerate(jobs)
                for o, alt in enumerate(ops)
                if all(mm == m for (mm, ww) in alt)
            ]
            for j, o, d_u in m_ops:
                for A in set(heads[j2, o2] for j2, o2, _ in m_ops):
                    sub_d = sum(
                        d2
                        for j2, o2, d2 in m_ops
                        if (j2, o2) != (j, o)
                        and heads[j2, o2] >= A
                        and (H_ub is None or heads[j, o] + d_u + d2 + tails[j2, o2] > H_ub)
                    )
                    if sub_d > 0 and A + sub_d > heads[j, o]:
                        heads[j, o] = A + sub_d
                        changed = True
                for B in set(tails[j2, o2] for j2, o2, _ in m_ops):
                    sub_d = sum(
                        d2
                        for j2, o2, d2 in m_ops
                        if (j2, o2) != (j, o)
                        and tails[j2, o2] >= B
                        and (H_ub is None or heads[j2, o2] + d2 + d_u + tails[j, o] > H_ub)
                    )
                    if sub_d > 0 and B + sub_d > tails[j, o]:
                        tails[j, o] = B + sub_d
                        changed = True
        if changed:
            for j, ops in enumerate(jobs):
                for o in range(1, len(ops)):
                    min_prev = min(ops[o - 1].values())
                    if heads[j, o - 1] + min_prev > heads[j, o]:
                        heads[j, o] = heads[j, o - 1] + min_prev
                for o in range(len(ops) - 2, -1, -1):
                    min_next = min(ops[o + 1].values())
                    if tails[j, o + 1] + min_next > tails[j, o]:
                        tails[j, o] = tails[j, o + 1] + min_next
        else:
            break
    return heads, tails


def decode_active(J, M, W, jobs, assign, prio):
    """Active gap-insertion schedule builder (guaranteed cycle-free and valid)."""
    job_end = [0] * J
    m_iv = {m: [] for m in range(1, M + 1)}
    w_iv = {w: [] for w in range(1, W + 1)}
    ready = [(prio[(j, 0)], j, 0) for j in range(J)]
    heapq.heapify(ready)
    out_ops = []
    while ready:
        _, j, o = heapq.heappop(ready)
        m, w = assign[(j, o)]
        d = jobs[j][o][(m, w)]
        t = job_end[j]
        busy = sorted(m_iv[m] + w_iv[w])
        for b_s, b_e in busy:
            if b_e <= t:
                continue
            if b_s >= t + d:
                break
            t = b_e
        m_iv[m].append((t, t + d))
        w_iv[w].append((t, t + d))
        job_end[j] = t + d
        out_ops.append([j, o, m, w, t, d])
        if o + 1 < len(jobs[j]):
            heapq.heappush(ready, (prio[(j, o + 1)], j, o + 1))
    return max(job_end), sorted(out_ops)


def justify_schedule(J, M, W, jobs, ops):
    """Bidirectional (Right-Shift then Left-Shift) schedule justification."""
    mk = max(s + d for _, _, _, _, s, d in ops)
    assign = {(j, o): (m, w) for j, o, m, w, s, d in ops}
    # Backward (right-shift) decode on reversed jobs
    job_rev_end = [0] * J
    m_iv = {m: [] for m in range(1, M + 1)}
    w_iv = {w: [] for w in range(1, W + 1)}
    op_map = {(j, o): (m, w, s, d) for j, o, m, w, s, d in ops}
    ready = [(-(op_map[(j, len(jobs[j]) - 1)][2] + op_map[(j, len(jobs[j]) - 1)][3]), j, len(jobs[j]) - 1) for j in range(J)]
    heapq.heapify(ready)
    rev_starts = {}
    while ready:
        _, j, o = heapq.heappop(ready)
        m, w = assign[(j, o)]
        d = jobs[j][o][(m, w)]
        t = job_rev_end[j]
        busy = sorted(m_iv[m] + w_iv[w])
        for b_s, b_e in busy:
            if b_e <= t:
                continue
            if b_s >= t + d:
                break
            t = b_e
        m_iv[m].append((t, t + d))
        w_iv[w].append((t, t + d))
        job_rev_end[j] = t + d
        rev_starts[(j, o)] = mk - (t + d)
        if o - 1 >= 0:
            s_prev, d_prev = op_map[(j, o - 1)][2], op_map[(j, o - 1)][3]
            heapq.heappush(ready, (-(s_prev + d_prev), j, o - 1))
    # Forward (left-shift) decode ordered by right-shifted start times
    prio = {(j, o): (rev_starts[(j, o)], j, o) for (j, o) in assign}
    new_mk, new_ops = decode_active(J, M, W, jobs, assign, prio)
    if new_mk <= mk:
        return new_mk, new_ops
    return mk, ops


def get_dag_analysis(J, M, W, jobs, ops, mk):
    """Compute exact earliest start (es), latest finish (lf), slack, critical ops, and critical disjunctive edges."""
    op_map = {(j, o): (m, w, s, d) for j, o, m, w, s, d in ops}
    m_seq, w_seq = {}, {}
    for j, o, m, w, s, d in ops:
        m_seq.setdefault(m, []).append((s, j, o))
        w_seq.setdefault(w, []).append((s, j, o))
    for m in m_seq:
        m_seq[m].sort()
    for w in w_seq:
        w_seq[w].sort()

    succ = {(j, o): set() for j, o, _, _, _, _ in ops}
    pred = {(j, o): set() for j, o, _, _, _, _ in ops}
    for j in range(J):
        for o in range(len(jobs[j]) - 1):
            succ[(j, o)].add((j, o + 1))
            pred[(j, o + 1)].add((j, o))
    for m, seq in m_seq.items():
        for i in range(len(seq) - 1):
            u, v = (seq[i][1], seq[i][2]), (seq[i + 1][1], seq[i + 1][2])
            succ[u].add(v)
            pred[v].add(u)
    for w, seq in w_seq.items():
        for i in range(len(seq) - 1):
            u, v = (seq[i][1], seq[i][2]), (seq[i + 1][1], seq[i + 1][2])
            succ[u].add(v)
            pred[v].add(u)

    es, lf = {}, {}
    for j, o, m, w, s, d in sorted(ops, key=lambda x: (x[4], x[0], x[1])):
        es[(j, o)] = max([0] + [es[u] + op_map[u][3] for u in pred[(j, o)]])
    for j, o, m, w, s, d in sorted(ops, key=lambda x: (x[4], x[0], x[1]), reverse=True):
        lf[(j, o)] = min([mk] + [lf[v] - op_map[v][3] for v in succ[(j, o)]])

    slack = {k: lf[k] - (es[k] + op_map[k][3]) for k in op_map}
    crit_ops = [k for k, v in slack.items() if v == 0]
    crit_edges = []
    for seq_dict, rtype in ((m_seq, "M"), (w_seq, "W")):
        for r, seq in seq_dict.items():
            for i in range(len(seq) - 1):
                u, v = (seq[i][1], seq[i][2]), (seq[i + 1][1], seq[i + 1][2])
                if slack[u] == 0 and slack[v] == 0 and es[v] == es[u] + op_map[u][3] and u[0] != v[0]:
                    crit_edges.append((rtype, r, u, v))
    return slack, es, lf, m_seq, w_seq, crit_ops, crit_edges


def run_dag_tabu_burst(J, M, W, jobs, start_ops, start_mk, max_seconds=8.0, seed=1):
    """High-speed Disjunctive Graph Tabu Search burst to find improvements or diverse elite schedules."""
    rng = random.Random(seed)
    assign = {(j, o): (m, w) for j, o, m, w, s, d in start_ops}
    m_seq, w_seq = {}, {}
    for j, o, m, w, s, d in sorted(start_ops, key=lambda x: (x[4], x[0], x[1])):
        m_seq.setdefault(m, []).append((j, o))
        w_seq.setdefault(w, []).append((j, o))

    def eval_dag(ass, ms, ws):
        in_deg = {(j, o): 0 for j in range(J) for o in range(len(jobs[j]))}
        succ = {(j, o): [] for j in range(J) for o in range(len(jobs[j]))}
        for j in range(J):
            for o in range(len(jobs[j]) - 1):
                u, v = (j, o), (j, o + 1)
                succ[u].append(v); in_deg[v] += 1
        for m, seq in ms.items():
            for i in range(len(seq) - 1):
                u, v = seq[i], seq[i + 1]
                succ[u].append(v); in_deg[v] += 1
        for w, seq in ws.items():
            for i in range(len(seq) - 1):
                u, v = seq[i], seq[i + 1]
                succ[u].append(v); in_deg[v] += 1
        q = [u for u, d in in_deg.items() if d == 0]
        es = {u: 0 for u in in_deg}
        dur = {u: jobs[u[0]][u[1]][ass[u]] for u in in_deg}
        order = []
        idx = 0
        while idx < len(q):
            u = q[idx]; idx += 1
            order.append(u)
            eu = es[u] + dur[u]
            for v in succ[u]:
                if eu > es[v]:
                    es[v] = eu
                in_deg[v] -= 1
                if in_deg[v] == 0:
                    q.append(v)
        if len(order) < len(in_deg):
            return None, None, None, None
        mk = max(es[u] + dur[u] for u in in_deg)
        lf = {u: mk for u in in_deg}
        for u in reversed(order):
            for v in succ[u]:
                if lf[v] - dur[v] < lf[u]:
                    lf[u] = lf[v] - dur[v]
        return mk, es, lf, dur

    mk, es, lf, dur = eval_dag(assign, m_seq, w_seq)
    if mk is None:
        return start_mk, start_ops, []

    best_mk = mk
    best_ops = start_ops
    diverse_found = []
    tabu = {}
    t0 = time.time()
    step = 0

    while time.time() - t0 < max_seconds:
        step += 1
        crit = {u for u in es if es[u] + dur[u] == lf[u]}
        moves = []
        for m, seq in m_seq.items():
            for i in range(len(seq) - 1):
                u, v = seq[i], seq[i + 1]
                if u in crit and v in crit and es[v] == es[u] + dur[u] and u[0] != v[0]:
                    nm = {k: list(val) for k, val in m_seq.items()}
                    nm[m][i], nm[m][i + 1] = v, u
                    nw = {k: list(val) for k, val in w_seq.items()}
                    w = assign[u][1]
                    if assign[v][1] == w:
                        wi, vi = nw[w].index(u), nw[w].index(v)
                        if wi < vi:
                            nw[w][wi], nw[w][vi] = v, u
                    moves.append((("sm", m, u, v), assign, nm, nw))
        for w, seq in w_seq.items():
            for i in range(len(seq) - 1):
                u, v = seq[i], seq[i + 1]
                if u in crit and v in crit and es[v] == es[u] + dur[u] and u[0] != v[0]:
                    nw = {k: list(val) for k, val in w_seq.items()}
                    nw[w][i], nw[w][i + 1] = v, u
                    nm = {k: list(val) for k, val in m_seq.items()}
                    m = assign[u][0]
                    if assign[v][0] == m:
                        mi, vi = nm[m].index(u), nm[m].index(v)
                        if mi < vi:
                            nm[m][mi], nm[m][vi] = v, u
                    moves.append((("sw", w, u, v), assign, nm, nw))
        for u in crit:
            j, o = u
            cur_m, cur_w = assign[u]
            est_pred = (es[(j, o - 1)] + dur[(j, o - 1)]) if o > 0 else 0
            lft_succ = (lf[(j, o + 1)] - dur[(j, o + 1)]) if o + 1 < len(jobs[j]) else mk
            alts = list(jobs[j][o].items())
            rng.shuffle(alts)
            for (nm_id, nw_id), _ in alts[:5]:
                if (nm_id, nw_id) == (cur_m, cur_w):
                    continue
                na = dict(assign); na[u] = (nm_id, nw_id)
                bm = {k: [x for x in val if x != u] for k, val in m_seq.items()}
                bw = {k: [x for x in val if x != u] for k, val in w_seq.items()}
                ml = bm.get(nm_id, [])
                wl = bw.get(nw_id, [])
                m_pos = [idx for idx in range(len(ml) + 1)
                         if (idx == 0 or es[ml[idx - 1]] < lft_succ) and (idx == len(ml) or es[ml[idx]] + dur[ml[idx]] > est_pred)]
                w_pos = [idx for idx in range(len(wl) + 1)
                         if (idx == 0 or es[wl[idx - 1]] < lft_succ) and (idx == len(wl) or es[wl[idx]] + dur[wl[idx]] > est_pred)]
                for mp in m_pos[:3]:
                    for wp in w_pos[:3]:
                        nms = dict(bm); nms[nm_id] = ml[:mp] + [u] + ml[mp:]
                        nws = dict(bw); nws[nw_id] = wl[:wp] + [u] + wl[wp:]
                        moves.append((("re", u, nm_id, nw_id, mp, wp), na, nms, nws))

        rng.shuffle(moves)
        best_cand = None
        for mkey, na, nm, nw in moves:
            cmk, ces, clf, cdur = eval_dag(na, nm, nw)
            if cmk is None:
                continue
            tkey = mkey[:3]
            if tabu.get(tkey, -1) > step and cmk >= best_mk:
                continue
            if best_cand is None or cmk < best_cand[0]:
                best_cand = (cmk, mkey, na, nm, nw, ces, clf, cdur)
                if cmk < best_mk:
                    break
        if best_cand is None:
            break
        mk, mkey, assign, m_seq, w_seq, es, lf, dur = best_cand
        if mkey[0] in ("sm", "sw"):
            tabu[(mkey[0], mkey[1], mkey[3])] = step + rng.randint(10, 20)
        else:
            tabu[(mkey[0], mkey[1], mkey[2])] = step + rng.randint(10, 20)

        if mk <= start_mk + 1:
            ops_cand = [[j, o, assign[(j, o)][0], assign[(j, o)][1], es[(j, o)], dur[(j, o)]]
                        for j in range(J) for o in range(len(jobs[j]))]
            j_mk, j_ops = justify_schedule(J, M, W, jobs, ops_cand)
            if j_mk < best_mk:
                best_mk = j_mk
                best_ops = j_ops
            if j_mk <= start_mk and len(diverse_found) < 6:
                diverse_found.append((j_mk, j_ops))

    return best_mk, best_ops, diverse_found


def solve_lns_subproblem(J, M, W, jobs, base_ops, base_mk, ruin_set, op_type,
                         forced_edges=None, forbidden_mw=None, window_bounds=None,
                         compress_obj=False, allow_slack=0, secs=12.0, nw=3, seed=1):
    """Build and solve a targeted CP-SAT LNS subproblem around base_ops."""
    H = base_mk + allow_slack
    op_map = {(j, o): (mm, ww, s, d) for j, o, mm, ww, s, d in base_ops}
    slack, es, lf, m_seq, w_seq, crit_ops, crit_edges = get_dag_analysis(J, M, W, jobs, base_ops, base_mk)

    m = cp_model.CpModel()
    mk = m.NewIntVar(0, H, "mk")
    S, D, E, B = {}, {}, {}, {}
    byM, byW = {}, {}

    for j, ops in enumerate(jobs):
        for o, alt in enumerate(ops):
            mm_h, ww_h, s_val, d_val = op_map[(j, o)]
            if (j, o) not in ruin_set:
                if window_bounds is not None:
                    Ta, Tb = window_bounds
                    if s_val + d_val <= Ta:
                        lo, hi = s_val, s_val
                    else:
                        lo = max(0, s_val - 70)
                        hi = min(H - d_val, s_val + 25 + allow_slack)
                else:
                    lo = max(0, es[(j, o)] - 90)
                    hi = min(H - d_val, lf[(j, o)] - d_val + 90 + allow_slack)
                s = m.NewIntVar(lo, hi, "")
                e = m.NewIntVar(lo + d_val, hi + d_val, "")
                if lo != hi:
                    m.Add(e == s + d_val)
                    if lo <= s_val <= hi:
                        m.AddHint(s, s_val)
                        m.AddHint(e, s_val + d_val)
                S[j, o] = s; E[j, o] = e; D[j, o] = d_val
                B[j, o, mm_h, ww_h] = 1
                byM.setdefault(mm_h, []).append(m.NewIntervalVar(s, d_val, e, ""))
                byW.setdefault(ww_h, []).append(m.NewIntervalVar(s, d_val, e, ""))
            else:
                min_d = min(alt.values())
                s = m.NewIntVar(0, H - min_d, "")
                e = m.NewIntVar(min_d, H, "")
                ds = sorted(set(alt.values()))
                d = m.NewIntVarFromDomain(cp_model.Domain.FromValues(ds), "")
                m.Add(e == s + d)
                S[j, o] = s; E[j, o] = e; D[j, o] = d
                if allow_slack == 0 and not forced_edges and not forbidden_mw:
                    m.AddHint(s, s_val); m.AddHint(e, s_val + d_val); m.AddHint(d, d_val)
                lits = []; bm = {}; bw = {}
                for (mm, ww), dur in alt.items():
                    b = m.NewBoolVar("")
                    B[j, o, mm, ww] = b; lits.append(b)
                    bm.setdefault(mm, []).append(b)
                    bw.setdefault(ww, []).append(b)
                    if allow_slack == 0 and not forced_edges and not forbidden_mw:
                        m.AddHint(b, int((mm, ww) == (mm_h, ww_h)))
                m.AddExactlyOne(lits)
                m.Add(d == sum(B[j, o, mm, ww] * dur for (mm, ww), dur in alt.items()))
                if forbidden_mw and (j, o) in forbidden_mw:
                    fm, fw = forbidden_mw[(j, o)]
                    if (j, o, fm, fw) in B and len(lits) > 1:
                        m.Add(B[j, o, fm, fw] == 0)
                for res, grp, by, r_chosen in ((0, bm, byM, mm_h), (1, bw, byW, ww_h)):
                    for r, bs in grp.items():
                        if len(bs) == len(lits):
                            by.setdefault(r, []).append(m.NewIntervalVar(s, d, e, ""))
                        elif len(bs) == 1:
                            by.setdefault(r, []).append(m.NewOptionalIntervalVar(s, d, e, bs[0], ""))
                        else:
                            p = m.NewBoolVar("")
                            m.Add(sum(bs) == p)
                            if allow_slack == 0 and not forced_edges and not forbidden_mw:
                                m.AddHint(p, int(r == r_chosen))
                            by.setdefault(r, []).append(m.NewOptionalIntervalVar(s, d, e, p, ""))
            if o:
                m.Add(s >= E[j, o - 1])
        m.Add(mk >= E[j, len(ops) - 1])

    if op_type == "FreeMWFixedOrder":
        # Anchor relative machine ordering for non-critical pairs
        for m_id, seq in m_seq.items():
            for i in range(len(seq) - 1):
                u, v = (seq[i][1], seq[i][2]), (seq[i + 1][1], seq[i + 1][2])
                if slack[u] > 10 and slack[v] > 10:
                    m.Add(S[v] >= E[u])

    if forced_edges:
        for u, v in forced_edges:
            # Force v BEFORE u!
            m.Add(S[u] >= E[v])

    for lst in byM.values():
        m.AddNoOverlap(lst)
    for lst in byW.values():
        m.AddNoOverlap(lst)

    if compress_obj:
        tot_ends = sum(E[j, len(ops) - 1] for j, ops in enumerate(jobs))
        m.Minimize(mk * 1000 + tot_ends)
    else:
        m.Minimize(mk)

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = nw
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        new_mk = int(sv.Value(mk))
        new_ops = []
        for (j, o), s_var in S.items():
            if (j, o) not in ruin_set:
                mm, ww = op_map[(j, o)][0], op_map[(j, o)][1]
            else:
                (mm, ww), = [(a, b2) for (a, b2) in jobs[j][o] if sv.Value(B[j, o, a, b2])]
            new_ops.append([j, o, mm, ww, int(sv.Value(s_var)), jobs[j][o][(mm, ww)]])
        j_mk, j_ops = justify_schedule(J, M, W, jobs, sorted(new_ops))
        return j_mk, j_ops
    return None, None


def run_tight_global_cpsat(inst_path, J, M, W, jobs, best_ops, best_mk, pr868, on_improve_cb, secs, nw, seed):
    """Run domain-tightened, Carlier-cut, complete-hint global CP-SAT to prove optimality or find deeper BKS."""
    H = best_mk
    heads, tails = compute_heads_tails(J, M, W, jobs, H_ub=H)
    op_map = {(j, o): (mm, ww, s, d) for j, o, mm, ww, s, d in best_ops}

    m = cp_model.CpModel()
    lb_init = max(heads[j, len(ops) - 1] + min(ops[-1].values()) for j, ops in enumerate(jobs))
    mk = m.NewIntVar(lb_init, H, "mk")
    m.AddHint(mk, H)

    S, D, E, B = {}, {}, {}, {}
    byM, byW, ivs = {}, {}, []
    m_op_terms = {r: {} for r in range(1, M + 1)}
    w_loads = {r: [] for r in range(1, W + 1)}

    for j, ops in enumerate(jobs):
        for o, alt in enumerate(ops):
            min_d = min(alt.values())
            lo_s = heads[j, o]
            hi_e = max(lo_s + min_d, H - tails[j, o])
            s = m.NewIntVar(lo_s, hi_e - min_d, "")
            e = m.NewIntVar(lo_s + min_d, hi_e, "")
            ds = sorted(set(alt.values()))
            d = m.NewIntVarFromDomain(cp_model.Domain.FromValues(ds), "")
            m.Add(e == s + d)
            S[j, o] = s; D[j, o] = d; E[j, o] = e

            mm_h, ww_h, s_val, d_val = op_map[(j, o)]
            m.AddHint(s, s_val); m.AddHint(d, d_val); m.AddHint(e, s_val + d_val)

            lits = []; bm = {}; bw = {}
            for (mm, ww), dur in alt.items():
                b = m.NewBoolVar("")
                B[j, o, mm, ww] = b; lits.append(b)
                bm.setdefault(mm, []).append(b)
                bw.setdefault(ww, []).append(b)
                m_op_terms[mm].setdefault((j, o), []).append((dur, b * dur))
                w_loads[ww].append(b * dur)
                m.AddHint(b, int((mm, ww) == (mm_h, ww_h)))
            m.AddExactlyOne(lits)
            m.Add(d == sum(B[j, o, mm, ww] * dur for (mm, ww), dur in alt.items()))

            for res, grp, by, r_chosen in ((0, bm, byM, mm_h), (1, bw, byW, ww_h)):
                for r, bs in grp.items():
                    if len(bs) == len(lits):
                        by.setdefault(r, []).append(m.NewIntervalVar(s, d, e, ""))
                    elif len(bs) == 1:
                        by.setdefault(r, []).append(m.NewOptionalIntervalVar(s, d, e, bs[0], ""))
                    else:
                        p = m.NewBoolVar("")
                        m.Add(sum(bs) == p)
                        m.AddHint(p, int(r == r_chosen))
                        by.setdefault(r, []).append(m.NewOptionalIntervalVar(s, d, e, p, ""))
            ivs.append(m.NewIntervalVar(s, d, e, ""))
            if o:
                m.Add(s >= E[j, o - 1])
        m.Add(mk >= E[j, len(ops) - 1])

    # Add filtered non-dominated Carlier Head-Body-Tail linear cuts per machine
    for r, op_dict in m_op_terms.items():
        if not op_dict:
            continue
        all_terms = [t for pairs in op_dict.values() for _, t in pairs]
        m.Add(mk >= sum(all_terms))
        ops_r = [(j, o, heads[j, o], tails[j, o], max(d for d, _ in pairs), [t for _, t in pairs])
                 for (j, o), pairs in op_dict.items()]
        As = sorted(set(x[2] for x in ops_r))
        Bs = sorted(set(x[3] for x in ops_r))
        seen_subs = set()
        for A in As:
            for B_val in Bs:
                if A == 0 and B_val == 0:
                    continue
                sub = tuple((x[0], x[1]) for x in ops_r if x[2] >= A and x[3] >= B_val)
                if len(sub) >= 2 and sub not in seen_subs:
                    max_load = sum(x[4] for x in ops_r if x[2] >= A and x[3] >= B_val)
                    if A + B_val + max_load >= lb_init:
                        seen_subs.add(sub)
                        sub_terms = [t for x in ops_r if x[2] >= A and x[3] >= B_val for t in x[5]]
                        m.Add(mk >= A + B_val + sum(sub_terms))

    for r, wlist in w_loads.items():
        if wlist:
            m.Add(mk >= sum(wlist))

    for lst in byM.values():
        m.AddNoOverlap(lst)
    for lst in byW.values():
        m.AddNoOverlap(lst)
    m.AddCumulative(ivs, [1] * len(ivs), min(M, W))
    m.Minimize(mk)

    class ImproveCallback(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.best_found_mk = H
            self.best_found_ops = best_ops

        def on_solution_callback(self):
            cur_obj = int(self.ObjectiveValue())
            if cur_obj < self.best_found_mk:
                ops_now = []
                for (j, o), s_var in S.items():
                    (mm, ww), = [(a, b2) for (a, b2) in jobs[j][o] if self.Value(B[j, o, a, b2])]
                    ops_now.append([j, o, mm, ww, int(self.Value(s_var)), jobs[j][o][(mm, ww)]])
                ops_now.sort()
                self.best_found_mk = cur_obj
                self.best_found_ops = ops_now
                on_improve_cb(cur_obj, int(self.BestObjectiveBound()), ops_now)
                if cur_obj < pr868:
                    self.StopSearch()

    cb = ImproveCallback()
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = nw
    sv.parameters.random_seed = seed
    st = sv.Solve(m, cb)
    status_name = sv.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        new_mk = int(sv.ObjectiveValue())
        new_bd = int(sv.BestObjectiveBound())
        if new_mk < cb.best_found_mk:
            new_ops = []
            for (j, o), s_var in S.items():
                (mm, ww), = [(a, b2) for (a, b2) in jobs[j][o] if sv.Value(B[j, o, a, b2])]
                new_ops.append([j, o, mm, ww, int(sv.Value(s_var)), jobs[j][o][(mm, ww)]])
            return status_name, new_mk, new_bd, sorted(new_ops)
        return status_name, cb.best_found_mk, new_bd, cb.best_found_ops
    return status_name, best_mk, lb_init, best_ops


def main():
    cell = sys.argv[1]
    inst_path = sys.argv[2]
    pr868 = int(sys.argv[3])
    total_secs = float(sys.argv[4])
    nw = int(sys.argv[5])
    seed = int(sys.argv[6])
    out_file = sys.argv[7]
    mode = sys.argv[8] if len(sys.argv) > 8 else "hybrid"

    t_start = time.time()
    rng = random.Random(seed)
    J, M, W, jobs = fjsspw.parse(inst_path)
    inst_stem = Path(inst_path).stem

    # Collect all valid historical schedules for this instance to seed the Elite Pool
    elite_pool = []
    seen_sigs = set()
    best_mk = None
    best_ops = None
    best_bd = 0

    scan_dirs = sorted(glob.glob("WORKSPACE/scans/2026-11-15-*"))
    for sdir in scan_dirs:
        p = os.path.join(sdir, "out", f"{inst_stem}.json")
        if os.path.exists(p):
            try:
                d = json.load(open(p))
                if d.get("bound") and d["bound"] > best_bd:
                    best_bd = int(d["bound"])
                chk = d.get("checker", {})
                if chk.get("valid") and d.get("ops"):
                    mk = int(chk["makespan"])
                    ops = d["ops"]
                    sig = tuple((r[0], r[1], r[2], r[3]) for r in sorted(ops))
                    if sig not in seen_sigs:
                        seen_sigs.add(sig)
                        elite_pool.append((mk, ops))
                    if best_mk is None or mk < best_mk:
                        best_mk = mk
                        best_ops = ops
            except Exception:
                continue

    elite_pool.sort(key=lambda x: x[0])
    log_events = []

    def save_progress(status_str, algo_tag):
        ok, mk_chk, err = fjsspw.check(inst_path, {"ops": best_ops})
        res = {
            "cell": cell,
            "instance": inst_stem,
            "pr868": pr868,
            "status": status_str,
            "makespan": best_mk,
            "bound": best_bd,
            "algo": algo_tag,
            "seconds": round(time.time() - t_start, 1),
            "workers": nw,
            "seed": seed,
            "checker": {"valid": ok, "makespan": mk_chk, "errors": err[:5]},
            "ops": best_ops,
            "events": log_events[-15:],
        }
        tmp = out_file + ".part"
        json.dump(res, open(tmp, "w"))
        os.replace(tmp, out_file)
        return ok and mk_chk == best_mk

    # Phase 1: Determine ALNS warmup budget based on mode
    if mode == "carlier_6w":
        alns_budget = min(30.0, total_secs * 0.10)
    elif mode == "global_only":
        alns_budget = 0.0
    elif mode == "alns_only":
        alns_budget = total_secs
    else:
        alns_fraction = 0.70 if best_mk > pr868 else 0.45
        alns_budget = total_secs * alns_fraction

    # Initial Tabu + Justification burst
    if alns_budget > 10:
        t_mk, t_ops, div_list = run_dag_tabu_burst(J, M, W, jobs, best_ops, best_mk, max_seconds=min(8.0, alns_budget * 0.1), seed=seed)
        if t_mk < best_mk:
            ok, mk_c, _ = fjsspw.check(inst_path, {"ops": t_ops})
            if ok and mk_c < best_mk:
                best_mk, best_ops = mk_c, t_ops
                log_events.append(f"DAG-Tabu improved to {best_mk} at {round(time.time()-t_start,1)}s")
                save_progress("FEASIBLE", "DAG-Tabu")
        for d_mk, d_ops in div_list:
            sig = tuple((r[0], r[1], r[2], r[3]) for r in sorted(d_ops))
            if sig not in seen_sigs and len(elite_pool) < 12:
                seen_sigs.add(sig)
                elite_pool.append((d_mk, d_ops))

    op_names = [
        "CritWindowCompress",
        "CritAndJobRuin",
        "CritEdgeFlip",
        "CritWorkerShift",
        "BottleneckResourceRuin",
        "FreeMWFixedOrder",
        "PathRelinkingCrossover",
    ]
    flipped_tabu = set()
    lns_iter = 0

    while (time.time() - t_start) < alns_budget and best_mk >= pr868 and best_bd < pr868:
        rem_alns = alns_budget - (time.time() - t_start)
        if rem_alns < 4.0:
            break
        lns_iter += 1
        op_name = op_names[(lns_iter - 1) % len(op_names)]

        # Pick base schedule (80% best, 20% random elite for basin diversity)
        if len(elite_pool) > 1 and rng.random() < 0.25:
            base_mk, base_ops = rng.choice(elite_pool[:min(6, len(elite_pool))])
        else:
            base_mk, base_ops = best_mk, best_ops

        slack, es, lf, m_seq, w_seq, crit_ops, crit_edges = get_dag_analysis(J, M, W, jobs, base_ops, base_mk)
        all_ops = [(j, o) for j in range(J) for o in range(len(jobs[j]))]
        n_total = len(all_ops)
        step_secs = min(14.0, max(5.0, rem_alns))

        forced_edges = None
        forbidden_mw = None
        window_bounds = None
        compress_obj = False
        allow_slack = 0

        if op_name == "CritWindowCompress":
            # Slide window across schedule
            w_idx = (lns_iter // len(op_names)) % 4
            fracs = [(0.45, 1.0), (0.20, 0.75), (0.0, 0.55), (0.30, 0.90)][w_idx]
            Ta, Tb = int(base_mk * fracs[0]), int(base_mk * fracs[1])
            window_bounds = (Ta, Tb)
            op_map = {(j, o): (mm, ww, s, d) for j, o, mm, ww, s, d in base_ops}
            ruin_set = set(crit_ops) | {k for k, (_, _, s, d) in op_map.items() if s + d > Ta and s < Tb}
            compress_obj = (lns_iter % 2 == 1)

        elif op_name == "CritAndJobRuin":
            op_map = {(j, o): (mm, ww, s, d) for j, o, mm, ww, s, d in base_ops}
            tight_j = [j for j in range(J) if op_map[(j, len(jobs[j]) - 1)][2] + op_map[(j, len(jobs[j]) - 1)][3] >= base_mk - 5]
            other_j = [j for j in range(J) if j not in tight_j]
            k_jobs = max(2, min(4, J // 3))
            chosen_j = set(tight_j[:2] + rng.sample(other_j, min(len(other_j), max(1, k_jobs - len(tight_j[:2])))))
            ruin_set = set(crit_ops) | {(j, o) for j in chosen_j for o in range(len(jobs[j]))}

        elif op_name == "CritEdgeFlip" and crit_edges:
            avail_edges = [e for e in crit_edges if (e[2], e[3]) not in flipped_tabu]
            if not avail_edges:
                flipped_tabu.clear()
                avail_edges = crit_edges
            chosen_e = rng.choice(avail_edges)
            u_flip, v_flip = chosen_e[2], chosen_e[3]
            flipped_tabu.add((u_flip, v_flip))
            forced_edges = [(u_flip, v_flip)]
            # Unfreeze causal neighborhood around u_flip and v_flip
            t_center = es[u_flip]
            op_map = {(j, o): (mm, ww, s, d) for j, o, mm, ww, s, d in base_ops}
            near = sorted(all_ops, key=lambda k: (abs(op_map[k][2] - t_center) + slack[k]))
            ruin_set = set(crit_ops) | set(near[:min(n_total, max(45, n_total // 2))])
            allow_slack = 3

        elif op_name == "CritWorkerShift":
            op_map = {(j, o): (mm, ww, s, d) for j, o, mm, ww, s, d in base_ops}
            flex_crit = [u for u in crit_ops if len(jobs[u[0]][u[1]]) > 1]
            if flex_crit:
                u_shift = rng.choice(flex_crit)
                forbidden_mw = {u_shift: (op_map[u_shift][0], op_map[u_shift][1])}
            low_slack = [k for k, _ in sorted(slack.items(), key=lambda x: x[1])[:min(n_total, max(45, n_total // 2))]]
            ruin_set = set(crit_ops) | set(low_slack)
            allow_slack = 2

        elif op_name == "BottleneckResourceRuin":
            op_map = {(j, o): (mm, ww, s, d) for j, o, mm, ww, s, d in base_ops}
            m_crit_cnt = {}
            w_crit_cnt = {}
            for u in crit_ops:
                mm, ww = op_map[u][0], op_map[u][1]
                m_crit_cnt[mm] = m_crit_cnt.get(mm, 0) + 1
                w_crit_cnt[ww] = w_crit_cnt.get(ww, 0) + 1
            top_m = {m_id for m_id, _ in sorted(m_crit_cnt.items(), key=lambda x: -x[1])[:2]}
            top_w = {w_id for w_id, _ in sorted(w_crit_cnt.items(), key=lambda x: -x[1])[:3]}
            ruin_set = set(crit_ops) | {k for k, (mm, ww, _, _) in op_map.items() if mm in top_m or ww in top_w}
            if len(ruin_set) > int(n_total * 0.7):
                ruin_set = set(list(ruin_set)[:int(n_total * 0.65)])

        elif op_name == "FreeMWFixedOrder":
            low_slack = [k for k, _ in sorted(slack.items(), key=lambda x: x[1])[:min(n_total, int(n_total * 0.65))]]
            ruin_set = set(crit_ops) | set(low_slack)

        else:  # PathRelinkingCrossover
            if len(elite_pool) >= 2:
                _, s1 = elite_pool[0]
                _, s2 = rng.choice(elite_pool[1:])
                m1 = {(j, o): (mm, ww) for j, o, mm, ww, _, _ in s1}
                m2 = {(j, o): (mm, ww) for j, o, mm, ww, _, _ in s2}
                diff_ops = {k for k in m1 if m1[k] != m2[k]}
                low_slack = [k for k, _ in sorted(slack.items(), key=lambda x: x[1])[:35]]
                ruin_set = set(crit_ops) | diff_ops | set(low_slack)
            else:
                low_slack = [k for k, _ in sorted(slack.items(), key=lambda x: x[1])[:50]]
                ruin_set = set(crit_ops) | set(low_slack)

        cand_mk, cand_ops = solve_lns_subproblem(
            J, M, W, jobs, base_ops, base_mk, ruin_set, op_name,
            forced_edges=forced_edges, forbidden_mw=forbidden_mw,
            window_bounds=window_bounds, compress_obj=compress_obj,
            allow_slack=allow_slack, secs=step_secs, nw=nw, seed=seed * 100 + lns_iter
        )

        if cand_ops is not None:
            ok, mk_c, _ = fjsspw.check(inst_path, {"ops": cand_ops})
            if ok:
                sig = tuple((r[0], r[1], r[2], r[3]) for r in sorted(cand_ops))
                if sig not in seen_sigs and mk_c <= best_mk + 2:
                    seen_sigs.add(sig)
                    elite_pool.append((mk_c, cand_ops))
                    elite_pool.sort(key=lambda x: x[0])
                    if len(elite_pool) > 15:
                        elite_pool.pop()
                if mk_c < best_mk:
                    best_mk = mk_c
                    best_ops = cand_ops
                    log_events.append(f"ALNS ({op_name}) iter {lns_iter} improved makespan to {best_mk} at {round(time.time()-t_start,1)}s")
                    save_progress("FEASIBLE", f"ALNS-{op_name}")
                    if best_mk < pr868:
                        break
                elif mk_c == best_mk and compress_obj:
                    best_ops = cand_ops

    # Phase 2: Tight Global CP-SAT with Carlier Linear Cuts & Complete Hint
    rem_total = total_secs - (time.time() - t_start)
    if rem_total > 5.0 and best_mk >= pr868 and best_bd < pr868 and mode != "alns_only":
        def on_global_improve(cur_obj, cur_bd, ops_now):
            nonlocal best_mk, best_bd, best_ops
            ok, mk_c, _ = fjsspw.check(inst_path, {"ops": ops_now})
            if ok and mk_c < best_mk:
                best_mk = mk_c
                best_ops = ops_now
                if cur_bd > best_bd:
                    best_bd = cur_bd
                log_events.append(f"TightGlobal-Carlier callback improved makespan to {best_mk} at {round(time.time()-t_start,1)}s")
                save_progress("FEASIBLE", "TightGlobal-Carlier")

        st_name, g_mk, g_bd, g_ops = run_tight_global_cpsat(
            inst_path, J, M, W, jobs, best_ops, best_mk, pr868, on_global_improve,
            secs=rem_total, nw=nw, seed=seed
        )
        if g_bd > best_bd:
            best_bd = g_bd
            log_events.append(f"TightGlobal-Carlier pushed bound to {best_bd} at {round(time.time()-t_start,1)}s")
        if g_mk < best_mk:
            ok, mk_c, _ = fjsspw.check(inst_path, {"ops": g_ops})
            if ok and mk_c < best_mk:
                best_mk = mk_c
                best_ops = g_ops
                log_events.append(f"TightGlobal-Carlier improved makespan to {best_mk} at {round(time.time()-t_start,1)}s")
        final_status = "OPTIMAL" if (best_bd >= best_mk or st_name == "OPTIMAL") else "FEASIBLE"
        save_progress(final_status, f"Hybrid({mode})")
    else:
        final_status = "OPTIMAL" if best_bd >= best_mk else "FEASIBLE"
        save_progress(final_status, f"Hybrid({mode})")

    out_summary = json.load(open(out_file))
    print(json.dumps({k: v for k, v in out_summary.items() if k != "ops"}), flush=True)


if __name__ == "__main__":
    main()
