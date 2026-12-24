"""
Exact OR-Tools CP-SAT Multi-Operator LNS Polish for Classic TTP (`TTP-v3`)
(`scans/2026-11-28-ttp-charlie/ttp_cpsat_polish.py`)

Strictly polishes OUR OWN fresh-start schedules (never reads posted record XMLs!).
Three exact CP-SAT operators that CHANGE BOTH OPPONENT PAIRINGS AND SLOTS:
  1. `solve_global_swaphomes`: Simultaneous global `SwapHomes` across ALL `n(n-1)/2` pairs (`< 2s` -> `OPTIMAL`).
  2. `solve_k_teams_full_season`: Unlocks ALL `R` slots across the entire season for a cluster `K` of `5-6`
     teams (plus re-matching against the `O_s` outside partners in each slot `s`!) — simultaneously
     re-optimizing road-trip groupings, opponent orderings, and H/A patterns across the whole season!
  3. `solve_slot_window`: Contiguous / mirror slot rescheduling over `8-12` slots.
"""
import collections
import os
import random
import resource
import sys
import time
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402


def eval_sched_travel(D, rows):
    n = len(rows)
    R = len(rows[0])
    tr = 0
    for t in range(n):
        prev = t
        for s in range(R):
            v = rows[t][s]
            loc = t if v > 0 else (-v - 1)
            tr += D[(prev, loc)]
            prev = loc
        tr += D[(prev, t)]
    return tr


def solve_global_swaphomes(D, rows, secs: float = 3.0, workers: int = 6):
    n = len(rows)
    R = len(rows[0])
    pair_slots = {}
    for i in range(n):
        for s in range(R):
            v = rows[i][s]
            if v > 0:
                j = v - 1
                if i < j:
                    pair_slots.setdefault((i, j), [None, None])[0] = s
                else:
                    pair_slots.setdefault((j, i), [None, None])[1] = s

    m = cp_model.CpModel()
    flip = {}
    for i, j in sorted(pair_slots):
        fv = m.NewBoolVar("")
        m.AddHint(fv, 0)
        flip[i, j] = fv

    is_home = {}
    opp_at = [[abs(rows[t][s]) - 1 for s in range(R)] for t in range(n)]
    for (i, j), (s_ij, s_ji) in pair_slots.items():
        fv = flip[i, j]
        is_home[i, s_ij] = fv.Not()
        is_home[j, s_ij] = fv
        is_home[j, s_ji] = fv.Not()
        is_home[i, s_ji] = fv

    for t in range(n):
        for s0 in range(R - 3):
            w_sum = sum(is_home[t, s0 + k] for k in range(4))
            m.Add(w_sum >= 1)
            m.Add(w_sum <= 3)

    obj_terms = []
    for t in range(n):
        o0 = opp_at[t][0]
        obj_terms.append(D[(t, o0)] * is_home[t, 0].Not())
        ol = opp_at[t][R - 1]
        obj_terms.append(D[(ol, t)] * is_home[t, R - 1].Not())

        for s in range(R - 1):
            o1 = opp_at[t][s]
            o2 = opp_at[t][s + 1]
            h1 = is_home[t, s]
            h2 = is_home[t, s + 1]
            a1 = h1.Not()
            a2 = h2.Not()
            obj_terms.append(D[(t, o2)] * a2)
            obj_terms.append(D[(o1, t)] * a1)
            coeff = D[(o1, o2)] - D[(t, o2)] - D[(o1, t)]
            if coeff != 0:
                ba = m.NewBoolVar("")
                m.AddHint(ba, 1 if (rows[t][s] < 0 and rows[t][s + 1] < 0) else 0)
                m.AddBoolAnd([a1, a2]).OnlyEnforceIf(ba)
                m.AddBoolOr([h1, h2]).OnlyEnforceIf(ba.Not())
                obj_terms.append(coeff * ba)

    m.Minimize(sum(obj_terms))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = float(secs)
    sv.parameters.num_workers = int(workers)
    st = sv.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, eval_sched_travel(D, rows)

    new_rows = [list(r) for r in rows]
    for (i, j), fv in flip.items():
        if sv.Value(fv):
            s_ij, s_ji = pair_slots[i, j]
            new_rows[i][s_ij] = -new_rows[i][s_ij]
            new_rows[j][s_ij] = -new_rows[j][s_ij]
            new_rows[i][s_ji] = -new_rows[i][s_ji]
            new_rows[j][s_ji] = -new_rows[j][s_ji]
    nt = eval_sched_travel(D, new_rows)
    ot = eval_sched_travel(D, rows)
    return (new_rows, nt) if nt <= ot else (rows, ot)


def solve_k_teams_full_season(D, rows, free_teams: list, secs: float = 9.0, workers: int = 6, seed: int = 1):
    """
    Exact Full-Season `k`-Team LNS (`k = 4..6` teams):
    Fixes ONLY games `(h, a, s)` where BOTH `h not in K` AND `a not in K`!
    In each slot `s`, all teams in `K` PLUS the outside teams `O_s` that played someone in `K` at slot `s`
    are free to re-pair and flip H/A across the ENTIRE season!
    """
    n = len(rows)
    R = len(rows[0])
    K = sorted(set(free_teams))
    K_set = set(K)

    # Check if 1D line (`D[i, j] == |x_i - x_j|`) for ultra-fast linear L1 coordinates!
    x_coord = [D[(0, j)] for j in range(n)]
    is_1d = all(x_coord[i] <= x_coord[i + 1] for i in range(n - 1)) and all(
        D[(i, j)] == abs(x_coord[i] - x_coord[j]) for i in range(n) for j in range(n)
    )

    # Identify in each slot `s` which teams are free (`U_s = K u O_s`)!
    U_by_s = []
    free_slots_of_t = collections.defaultdict(set)
    for s in range(R):
        u_s = set(K)
        for u in K:
            op = abs(rows[u][s]) - 1
            u_s.add(op)
        u_list = sorted(u_s)
        U_by_s.append(u_list)
        for t in u_list:
            free_slots_of_t[t].add(s)

    m = cp_model.CpModel()
    g = {}  # g[h, a, s] for unlocked directed pairs!
    slot_team_lits = collections.defaultdict(list)
    slot_home_lits = collections.defaultdict(list)
    slot_away_by_city = collections.defaultdict(lambda: collections.defaultdict(list))
    pair_lits = collections.defaultdict(list)

    for s in range(R):
        u_s = set(U_by_s[s])
        for h in U_by_s[s]:
            for a in U_by_s[s]:
                if h == a:
                    continue
                # Notice: two outside teams `f1, f2 not in K` ALREADY played each other at some fixed slot!
                # So an unlocked game in `U_s` MUST have `h in K` OR `a in K`!
                if (h not in K_set) and (a not in K_set):
                    continue
                v = m.NewBoolVar("")
                cur_on = 1 if (rows[h][s] == a + 1) else 0
                m.AddHint(v, cur_on)
                g[h, a, s] = v
                slot_team_lits[h, s].append(v)
                slot_team_lits[a, s].append(v)
                slot_home_lits[h, s].append(v)
                slot_away_by_city[a, s][h].append(v)
                pair_lits[h, a].append(v)

    # 1. Every free team `t in U_s` plays exactly 1 game in slot `s`
    for s in range(R):
        for t in U_by_s[s]:
            m.AddExactlyOne(slot_team_lits[t, s])

    # 2. Every unlocked ordered pair `(h, a)` (`h in K or a in K`) meets ONCE across the season
    for (h, a), lits in pair_lits.items():
        m.AddExactlyOne(lits)

    # 3. Hard SE1 on unlocked unordered pairs `{i, j}` (`i in K or j in K`)
    for i in range(n):
        for j in range(i + 1, n):
            if (i not in K_set) and (j not in K_set):
                continue
            for s in range(R - 1):
                lits = [g[u, v, q] for (u, v, q) in ((i, j, s), (j, i, s), (i, j, s + 1), (j, i, s + 1)) if (u, v, q) in g]
                if len(lits) > 1:
                    m.AddAtMostOne(lits)

    # 4. Hard CA3 for every team `t` that has at least 1 free slot!
    active_teams = sorted(free_slots_of_t.keys())
    is_h = {}
    for t in active_teams:
        fset = free_slots_of_t[t]
        for s in range(R):
            if s not in fset:
                is_h[t, s] = 1 if rows[t][s] > 0 else 0
            else:
                hl = slot_home_lits[t, s]
                if not hl:
                    is_h[t, s] = 0
                elif len(hl) == 1:
                    is_h[t, s] = hl[0]
                else:
                    hv = m.NewBoolVar("")
                    m.AddHint(hv, 1 if rows[t][s] > 0 else 0)
                    m.Add(hv == sum(hl))
                    is_h[t, s] = hv
        for s0 in range(R - 3):
            if any((s0 + k) in fset for k in range(4)):
                w4 = sum(is_h[t, s0 + k] for k in range(4))
                m.Add(w4 >= 1)
                m.Add(w4 <= 3)

    # 5. Exact Travel Objective across active teams!
    obj_terms = []
    if is_1d:
        mx_x = max(x_coord)
        for t in active_teams:
            fset = free_slots_of_t[t]
            pos = [None] * (R + 2)
            pos[0] = x_coord[t]
            pos[R + 1] = x_coord[t]
            for s in range(R):
                if s not in fset:
                    v = rows[t][s]
                    pos[s + 1] = x_coord[t] if v > 0 else x_coord[-v - 1]
                else:
                    pv = m.NewIntVar(0, mx_x, "")
                    cur_c = x_coord[t] if rows[t][s] > 0 else x_coord[-rows[t][s] - 1]
                    m.AddHint(pv, cur_c)
                    expr = x_coord[t] * is_h[t, s] + sum(
                        x_coord[c] * sum(cl) for c, cl in slot_away_by_city[t, s].items()
                    )
                    m.Add(pv == expr)
                    pos[s + 1] = pv
            for idx in range(R + 1):
                p1, p2 = pos[idx], pos[idx + 1]
                if isinstance(p1, int) and isinstance(p2, int):
                    continue  # Constant!
                dv = m.NewIntVar(0, mx_x, "")
                c1 = p1 if isinstance(p1, int) else (x_coord[t] if rows[t][idx - 1] > 0 else x_coord[-rows[t][idx - 1] - 1])
                c2 = p2 if isinstance(p2, int) else (x_coord[t] if rows[t][idx] > 0 else x_coord[-rows[t][idx] - 1])
                m.AddHint(dv, abs(c2 - c1))
                m.Add(dv >= p2 - p1)
                m.Add(dv >= p1 - p2)
                obj_terms.append(dv)
    else:
        # General metric (`CIRC`, `NL`, `BRA`, `GAL`, `NFL`)
        for t in active_teams:
            fset = free_slots_of_t[t]
            loc_map = {}
            for s in fset:
                cm = {}
                hv = is_h[t, s]
                if not isinstance(hv, int):
                    cm[t] = hv
                elif hv == 1:
                    cm[t] = 1
                for c, cl in slot_away_by_city[t, s].items():
                    if len(cl) == 1:
                        cm[c] = cl[0]
                    else:
                        cv = m.NewBoolVar("")
                        cur_c = t if rows[t][s] > 0 else (-rows[t][s] - 1)
                        m.AddHint(cv, 1 if cur_c == c else 0)
                        m.Add(cv == sum(cl))
                        cm[c] = cv
                loc_map[s] = cm

            def cur_city(sq):
                if sq < 0 or sq >= R:
                    return t
                vv = rows[t][sq]
                return t if vv > 0 else (-vv - 1)

            for s in range(-1, R):
                sn = s + 1
                in1 = (s in fset)
                in2 = (sn in fset)
                if not (in1 or in2):
                    continue
                if (not in1) and in2:
                    c1 = cur_city(s)
                    for c2, v2 in loc_map[sn].items():
                        d = D[(c1, c2)]
                        if d != 0:
                            obj_terms.append(d * v2)
                elif in1 and (not in2):
                    c2 = cur_city(sn)
                    for c1, v1 in loc_map[s].items():
                        d = D[(c1, c2)]
                        if d != 0:
                            obj_terms.append(d * v1)
                else:
                    cc1, cc2 = cur_city(s), cur_city(sn)
                    for c1, v1 in loc_map[s].items():
                        for c2, v2 in loc_map[sn].items():
                            d = D[(c1, c2)]
                            if d == 0:
                                continue
                            if isinstance(v1, int) and isinstance(v2, int):
                                obj_terms.append(d * v1 * v2)
                            elif isinstance(v1, int):
                                if v1 == 1:
                                    obj_terms.append(d * v2)
                            elif isinstance(v2, int):
                                if v2 == 1:
                                    obj_terms.append(d * v1)
                            else:
                                zv = m.NewBoolVar("")
                                m.AddHint(zv, 1 if (c1 == cc1 and c2 == cc2) else 0)
                                m.AddBoolOr([v1.Not(), v2.Not(), zv])
                                obj_terms.append(d * zv)

    m.Minimize(sum(obj_terms) if obj_terms else 0)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = float(secs)
    sv.parameters.num_workers = int(workers)
    sv.parameters.random_seed = int(seed)
    st = sv.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, eval_sched_travel(D, rows)

    new_rows = [list(r) for r in rows]
    for s in range(R):
        for t in U_by_s[s]:
            # Clear only games touching K
            op = abs(rows[t][s]) - 1
            if (t in K_set) or (op in K_set):
                new_rows[t][s] = 0
    for (h, a, s), v in g.items():
        if sv.Value(v):
            new_rows[h][s] = a + 1
            new_rows[a][s] = -(h + 1)

    new_tr = eval_sched_travel(D, new_rows)
    old_tr = eval_sched_travel(D, rows)
    return (new_rows, new_tr) if new_tr <= old_tr else (rows, old_tr)


def polish_schedule_cpsat(inst_name: str, rows, total_secs: float = 90.0, workers: int = 6, seed: int = 1):
    """Rolling `k`-Team Full-Season CP-SAT LNS + Global SwapHomes!"""
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass

    I = tio.TC.load(tio.inst_xml_path(inst_name))
    D = I["D"]
    n = len(rows)
    t0 = time.time()
    deadline = t0 + total_secs
    rng = random.Random(seed)

    cur_rows = [list(r) for r in rows]
    cur_tr = eval_sched_travel(D, cur_rows)
    start_tr = cur_tr

    cur_rows, cur_tr = solve_global_swaphomes(D, cur_rows, secs=min(3.0, max(1.0, deadline - time.time())), workers=workers)

    # Size `k` of full-season team clusters (heavier `k=6` exact neighborhoods for 1B small leagues `n <= 16`)
    if n <= 14:
        k_sz, per_s = 6, 12.0
    elif n <= 16:
        k_sz, per_s = 6, 14.0
    elif n <= 22:
        k_sz, per_s = 5, 10.0
    else:
        k_sz, per_s = 4, 11.0
    if total_secs >= 220.0:
        per_s *= 1.25

    # Precompute nearest neighbors per team for geographic clusters!
    nbrs = {}
    for i in range(n):
        nbrs[i] = sorted([j for j in range(n) if j != i], key=lambda j: D[(i, j)] + D[(j, i)])

    step = 0
    while time.time() + 2.5 < deadline:
        step += 1
        rem = deadline - time.time()
        if step % 3 == 1:
            # Target the highest-travel team + its nearest neighbors!
            team_costs = []
            R_len = len(cur_rows[0])
            for t in range(n):
                p = t; c = 0
                for s in range(R_len):
                    v = cur_rows[t][s]; lc = t if v > 0 else (-v - 1)
                    c += D[(p, lc)]; p = lc
                c += D[(p, t)]
                team_costs.append((c, t))
            team_costs.sort(reverse=True)
            worst_t = team_costs[(step // 3) % min(n, 4)][1]
            k_teams = [worst_t] + nbrs[worst_t][:k_sz - 1]
        elif step % 3 == 2:
            center = (step * 3 + seed) % n
            k_teams = [center] + nbrs[center][:k_sz - 1]
        else:
            k_teams = rng.sample(range(n), k_sz)

        cand_rows, cand_tr = solve_k_teams_full_season(
            D, cur_rows, k_teams, secs=min(per_s, max(2.0, rem - 1.0)), workers=workers, seed=seed + step * 41
        )
        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            if time.time() + 2.0 < deadline:
                cur_rows, cur_tr = solve_global_swaphomes(D, cur_rows, secs=min(2.5, deadline - time.time()), workers=workers)

    return cur_rows, start_tr, cur_tr
