"""
Exact OR-Tools CP-SAT Operators for TTP-v5 (`TTP-v5-Small` & `TTP-v5-Large`)
(`scans/2026-11-28-ttp-charlie/ttp_cpsat_v5.py`)

Three orthogonal exact CP-SAT neighborhoods (100% linear L1 on 1D lines, exact on general metrics):
  1. `solve_global_swaphomes`: Simultaneous global SwapHomes across all n(n-1)/2 pairs.
  2. `solve_k_teams_full_season`: Unlocks k teams + all outside partners across the ENTIRE season
     (for TTP-v5-Small: supports k = n - 2 [only 2 games frozen!] AND k = n [0 games frozen!]).
  3. `solve_paired_rounds`: NEW orthogonal operator! Picks `m` slots + their highest-overlap rematch
     slots (`W` of size `8..12` slots) and unlocks ALL `n` teams across `W`, allowing simultaneous
     re-pairing, slot permutation, and H/A flipping for every pair whose games land in `W`!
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
import ttp_cpsat_polish as base_pol  # noqa: E402

eval_sched_travel = base_pol.eval_sched_travel
solve_global_swaphomes = base_pol.solve_global_swaphomes
solve_k_teams_full_season = base_pol.solve_k_teams_full_season


def select_paired_slots(rows, w_target: int, rng: random.Random):
    """Select `w_target` slots maximizing the number of unordered pairs having BOTH games in W."""
    n = len(rows)
    R = len(rows[0])
    w_target = min(R, max(4, w_target))
    # Map unordered pair -> [slot1, slot2]
    pair_to_slots = collections.defaultdict(list)
    slot_pairs = [set() for _ in range(R)]
    for i in range(n):
        for s in range(R):
            v = rows[i][s]
            if v > 0:
                j = v - 1
                key = (min(i, j), max(i, j))
                pair_to_slots[key].append(s)
                slot_pairs[s].add(key)

    seed_s = rng.randrange(R)
    W = {seed_s}
    # Add 1-2 adjacent slots to seed_s so consecutive road trips can reorganize
    if seed_s + 1 < R and len(W) < w_target:
        W.add(seed_s + 1)
    if seed_s + 2 < R and len(W) < w_target and rng.random() < 0.6:
        W.add(seed_s + 2)

    while len(W) < w_target:
        # Score candidate slots outside W by how many rematch pairs they complete with W!
        scores = []
        W_pairs = set()
        for ws in W:
            W_pairs |= slot_pairs[ws]
        for s in range(R):
            if s in W:
                continue
            ov = len(slot_pairs[s] & W_pairs)
            adj = 1 if ((s - 1) in W or (s + 1) in W) else 0
            scores.append((ov * 10 + adj * 2 + rng.random(), s))
        scores.sort(reverse=True)
        W.add(scores[0][1])
    return sorted(W)


def solve_paired_rounds(D, rows, free_slots: list, secs: float = 12.0, workers: int = 6, seed: int = 1):
    """
    Exact Paired-Round Block CP-SAT:
    Unlocks ALL games occurring in slots `W = free_slots` across ALL `n` teams!
    - Every directed game `(h, a)` currently scheduled in `W` must be placed in some slot `s in W`.
    - For pairs `{i, j}` with BOTH `(i, j)` and `(j, i)` in `W`, CP-SAT can re-match, permute slots,
      and flip Home/Away simultaneously across all `n` teams!
    - Exact hard CA3 + hard SE1 (including against fixed boundary slots outside `W`) + exact travel!
    """
    n = len(rows)
    R = len(rows[0])
    W = sorted(set(free_slots))
    W_set = set(W)

    x_coord = [D[(0, j)] for j in range(n)]
    is_1d = all(x_coord[i] <= x_coord[i + 1] for i in range(n - 1)) and all(
        D[(i, j)] == abs(x_coord[i] - x_coord[j]) for i in range(n) for j in range(n)
    )

    # Identify all directed games `(h, a)` scheduled in `W`, and fixed slots of unordered pairs outside `W`
    unlocked_dir = []
    fixed_pair_slot = collections.defaultdict(list)
    for s in range(R):
        for h in range(n):
            v = rows[h][s]
            if v > 0:
                a = v - 1
                if s in W_set:
                    unlocked_dir.append((h, a))
                else:
                    fixed_pair_slot[(min(h, a), max(h, a))].append(s)

    m = cp_model.CpModel()
    g = {}
    slot_team_lits = collections.defaultdict(list)
    slot_home_lits = collections.defaultdict(list)
    slot_away_by_city = collections.defaultdict(lambda: collections.defaultdict(list))
    pair_lits = collections.defaultdict(list)

    for (h, a) in unlocked_dir:
        ukey = (min(h, a), max(h, a))
        forb = set()
        for fs in fixed_pair_slot[ukey]:
            forb.add(fs - 1)
            forb.add(fs + 1)
        for s in W:
            if s in forb:
                continue
            v = m.NewBoolVar("")
            m.AddHint(v, 1 if rows[h][s] == a + 1 else 0)
            g[h, a, s] = v
            slot_team_lits[h, s].append(v)
            slot_team_lits[a, s].append(v)
            slot_home_lits[h, s].append(v)
            slot_away_by_city[a, s][h].append(v)
            pair_lits[h, a].append(v)

    # 1. Every team plays exactly 1 game in each unlocked slot s in W
    for s in W:
        for t in range(n):
            m.AddExactlyOne(slot_team_lits[t, s])

    # 2. Every unlocked directed game (h, a) occurs exactly once in W
    for (h, a) in unlocked_dir:
        m.AddExactlyOne(pair_lits[h, a])

    # 3. Hard SE1 for consecutive slots (s, s+1) where BOTH are in W
    unlocked_pairs = set((min(h, a), max(h, a)) for (h, a) in unlocked_dir)
    for s in W:
        if (s + 1) not in W_set:
            continue
        for (i, j) in unlocked_pairs:
            lits = [g[u, v, q] for (u, v, q) in ((i, j, s), (j, i, s), (i, j, s + 1), (j, i, s + 1)) if (u, v, q) in g]
            if len(lits) > 1:
                m.AddAtMostOne(lits)

    # 4. Hard CA3 across all windows touching W
    is_h = {}
    for t in range(n):
        for s in range(R):
            if s not in W_set:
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
            if any((s0 + k) in W_set for k in range(4)):
                w4 = sum(is_h[t, s0 + k] for k in range(4))
                m.Add(w4 >= 1)
                m.Add(w4 <= 3)

    # 5. Exact travel objective across transitions touching W
    obj_terms = []
    if is_1d:
        mx_x = max(x_coord)
        for t in range(n):
            pos = [None] * (R + 2)
            pos[0] = x_coord[t]
            pos[R + 1] = x_coord[t]
            for s in range(R):
                if s not in W_set:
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
                    continue
                dv = m.NewIntVar(0, mx_x, "")
                c1 = p1 if isinstance(p1, int) else (x_coord[t] if rows[t][idx - 1] > 0 else x_coord[-rows[t][idx - 1] - 1])
                c2 = p2 if isinstance(p2, int) else (x_coord[t] if rows[t][idx] > 0 else x_coord[-rows[t][idx] - 1])
                m.AddHint(dv, abs(c2 - c1))
                m.Add(dv >= p2 - p1)
                m.Add(dv >= p1 - p2)
                obj_terms.append(dv)
    else:
        for t in range(n):
            loc_map = {}
            for s in W:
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
                in1 = (s in W_set)
                in2 = (sn in W_set)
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
    for s in W:
        for t in range(n):
            new_rows[t][s] = 0
    for (h, a, s), v in g.items():
        if sv.Value(v):
            new_rows[h][s] = a + 1
            new_rows[a][s] = -(h + 1)

    new_tr = eval_sched_travel(D, new_rows)
    old_tr = eval_sched_travel(D, rows)
    return (new_rows, new_tr) if new_tr <= old_tr else (rows, old_tr)


def polish_v5_small(inst_name: str, rows, total_secs: float = 120.0, workers: int = 6, seed: int = 1):
    """
    TTP-v5-Small Exact Matheuristic Polish (`n = 10..16`, 1D lines):
    Alternates:
      - Near-full / full-league `k`-team CP-SAT (`k = n - 2` [only 2 games frozen!] and `k = n` on n<=12;
        `k = 8..10` on n=14..16)
      - Orthogonal `solve_paired_rounds` (`10..14` slots across ALL `n` teams!)
      - Instant `solve_global_swaphomes` after every improvement!
    """
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass

    I = tio.TC.load(tio.inst_xml_path(inst_name))
    D = I["D"]
    n = len(rows)
    R = len(rows[0])
    t0 = time.time()
    deadline = t0 + total_secs
    rng = random.Random(seed)

    cur_rows = [list(r) for r in rows]
    cur_tr = eval_sched_travel(D, cur_rows)
    start_tr = cur_tr
    cur_rows, cur_tr = solve_global_swaphomes(D, cur_rows, secs=min(2.5, max(1.0, deadline - time.time())), workers=workers)

    nbrs = {i: sorted([j for j in range(n) if j != i], key=lambda j: D[(i, j)] + D[(j, i)]) for i in range(n)}
    step = 0
    while time.time() + 3.0 < deadline:
        step += 1
        rem = deadline - time.time()
        op = step % 4
        if op == 1 and n <= 12:
            # Full-league warm-started 1D CP-SAT (`0` games frozen!)
            cand_rows, cand_tr = solve_k_teams_full_season(
                D, cur_rows, list(range(n)), secs=min(24.0, max(3.0, rem - 1.0)), workers=workers, seed=seed + step * 53
            )
        elif op in (1, 2):
            # Near-full `k`-team LNS (`k = n - 2` for n<=12 -> only 2 games frozen! `k = 8..9` for n=14..16)
            k_sz = (n - 2) if n <= 12 else (9 if n == 14 else 8)
            if op == 2 and n >= 14:
                k_sz = 7
            # Pick worst-travel team or random outside pair to exclude
            if k_sz == n - 2:
                out_pair = rng.sample(range(n), 2)
                k_teams = [t for t in range(n) if t not in out_pair]
            else:
                center = rng.randrange(n)
                k_teams = [center] + nbrs[center][:k_sz - 1]
            per_s = 18.0 if k_sz >= n - 2 else 14.0
            cand_rows, cand_tr = solve_k_teams_full_season(
                D, cur_rows, k_teams, secs=min(per_s, max(3.0, rem - 1.0)), workers=workers, seed=seed + step * 67
            )
        else:
            # Orthogonal paired-round block (`10..14` slots across ALL `n` teams!)
            w_sz = min(R - 2, 12 if n <= 12 else 10)
            W = select_paired_slots(cur_rows, w_sz, rng)
            cand_rows, cand_tr = solve_paired_rounds(
                D, cur_rows, W, secs=min(16.0, max(3.0, rem - 1.0)), workers=workers, seed=seed + step * 79
            )

        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            if time.time() + 2.0 < deadline:
                cur_rows, cur_tr = solve_global_swaphomes(D, cur_rows, secs=min(2.5, deadline - time.time()), workers=workers)

    return cur_rows, start_tr, cur_tr


def polish_v5_large(inst_name: str, rows, total_secs: float = 90.0, workers: int = 6, seed: int = 1):
    """
    TTP-v5-Large Exact CP-SAT Polish (`n = 18..40`):
    Alternates:
      - Worst-travel & neighbor `k`-team full-season LNS (`k = 5..6` for n<=24, `k = 4..5` for n>24)
      - Orthogonal `solve_paired_rounds` (`8..10` paired slots across ALL `n` teams!)
      - Instant `solve_global_swaphomes` after every gain!
    """
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass

    I = tio.TC.load(tio.inst_xml_path(inst_name))
    D = I["D"]
    n = len(rows)
    R = len(rows[0])
    t0 = time.time()
    deadline = t0 + total_secs
    rng = random.Random(seed)

    cur_rows = [list(r) for r in rows]
    cur_tr = eval_sched_travel(D, cur_rows)
    start_tr = cur_tr
    cur_rows, cur_tr = solve_global_swaphomes(D, cur_rows, secs=min(3.0, max(1.0, deadline - time.time())), workers=workers)

    x_coord = [D[(0, j)] for j in range(n)]
    is_1d = all(x_coord[i] <= x_coord[i + 1] for i in range(n - 1)) and all(
        D[(i, j)] == abs(x_coord[i] - x_coord[j]) for i in range(n) for j in range(n)
    )
    nbrs = {i: sorted([j for j in range(n) if j != i], key=lambda j: D[(i, j)] + D[(j, i)]) for i in range(n)}
    k_sz = (6 if is_1d else 5) if n <= 22 else ((5 if is_1d else 4) if n <= 30 else 4)
    per_s = 12.0 if total_secs < 140.0 else 15.0

    step = 0
    while time.time() + 3.0 < deadline:
        step += 1
        rem = deadline - time.time()
        if step % 3 == 0:
            # Orthogonal paired-round block across ALL `n` teams!
            w_sz = (10 if is_1d else 8) if n <= 26 else (8 if is_1d else 6)
            W = select_paired_slots(cur_rows, min(R - 2, w_sz), rng)
            cand_rows, cand_tr = solve_paired_rounds(
                D, cur_rows, W, secs=min(per_s, max(3.0, rem - 1.0)), workers=workers, seed=seed + step * 73
            )
        else:
            if step % 3 == 1:
                team_costs = []
                for t in range(n):
                    p = t; c = 0
                    for s in range(R):
                        v = cur_rows[t][s]; lc = t if v > 0 else (-v - 1)
                        c += D[(p, lc)]; p = lc
                    c += D[(p, t)]
                    team_costs.append((c, t))
                team_costs.sort(reverse=True)
                worst_t = team_costs[(step // 3) % min(n, 5)][1]
                k_teams = [worst_t] + nbrs[worst_t][:k_sz - 1]
            else:
                center = rng.randrange(n)
                k_teams = [center] + nbrs[center][:k_sz - 1]
            cand_rows, cand_tr = solve_k_teams_full_season(
                D, cur_rows, k_teams, secs=min(per_s, max(3.0, rem - 1.0)), workers=workers, seed=seed + step * 47
            )

        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            if time.time() + 2.5 < deadline:
                cur_rows, cur_tr = solve_global_swaphomes(D, cur_rows, secs=min(3.0, deadline - time.time()), workers=workers)

    return cur_rows, start_tr, cur_tr
