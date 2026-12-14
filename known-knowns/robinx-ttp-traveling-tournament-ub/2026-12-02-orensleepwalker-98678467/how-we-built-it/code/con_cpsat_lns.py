"""
Exact `O(n·R)` Linear-Objective CP-SAT Large-Neighborhood Search for Constant-Distance TTP (`CON_n`)
(`scans/2026-11-28-ttp-charlie/con_cpsat_lns.py`)

Why this is 1,000x lighter than metric TTP CP-SAT:
  In `CON_n` (`D[i,j] = 1` for all `i != j`), total travel is strictly:
      Travel = n * (n - 1) + sum_{t, s} [away[t, s] == 1 and away[t, s - 1] == 0]
  ZERO quadratic city-transition variables `y[t, s, u, v]`!
  Provides two complementary exact neighborhoods:
    1. `solve_con_slot_window(rows, s0, W)`: Destroys `W = 14..20` consecutive slots across ALL `n` teams
       (also allowing `(h,a) <-> (a,h)` flips whenever both games of a pair lie inside the window).
    2. `solve_con_team_subset(rows, subset_teams)`: Destroys ALL games internal to `k = 10..16` teams
       (always prioritizing teams with `trips > ceil((n-1)/3)`) across ALL `R` slots + global `SwapHomes`
       with outside teams where valid!
"""
import os
import random
import resource
import sys
import time
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import supercluster_proto as sc1  # noqa: E402


def con_team_trips(row) -> int:
    trips = 0
    prev_a = False
    for v in row:
        is_a = (v < 0)
        if is_a and not prev_a:
            trips += 1
        prev_a = is_a
    return trips


def con_total_travel(rows) -> int:
    n = len(rows)
    return n * (n - 1) + sum(con_team_trips(r) for r in rows)


def solve_con_slot_window(rows, s0: int, W: int, secs: float = 3.0, workers: int = 6):
    """Exact full-league LNS over slots [s0 .. s0 + W - 1] with O(n·W) linear trip-start objective."""
    n = len(rows)
    R = len(rows[0])
    s1 = min(R, s0 + W)
    W_eff = s1 - s0
    if W_eff <= 2:
        return rows, con_total_travel(rows)

    # Collect all games played in [s0 .. s1-1]
    win_games = []  # list of (h, a, orig_s)
    pair_in_win = {}
    for s in range(s0, s1):
        for t in range(n):
            v = rows[t][s]
            if v > 0:
                a = v - 1
                idx = len(win_games)
                win_games.append((t, a, s))
                key = (min(t, a), max(t, a))
                pair_in_win.setdefault(key, []).append(idx)

    model = cp_model.CpModel()

    # For pairs that have BOTH games inside the window, allow (h, a) <-> (a, h);
    # for pairs with only 1 game inside the window, keep directed (h, a) fixed.
    # Variable x[g_idx, s_off]: game g_idx is played at slot s0 + s_off
    # Wait: if BOTH games of {u, v} are in the window, replace those 2 entries by
    #   dir_uv[s_off] (u hosts v at s0+s_off) and dir_vu[s_off] (v hosts u at s0+s_off)!
    used_g = set()
    # game_vars_home[t][s_off]: list of BoolVars where t is HOME at s0+s_off
    # game_vars_away[t][s_off]: list of BoolVars where t is AWAY at s0+s_off
    # opp_var[t][o][s_off]: list of BoolVars where t plays opponent o at s0+s_off (for SE1!)
    gv_h = [[[] for _ in range(W_eff)] for _ in range(n)]
    gv_a = [[[] for _ in range(W_eff)] for _ in range(n)]
    opp_v = {}  # (u_min, u_max, s_off) -> list of BoolVars (at most 2 if both in window)
    reconstruct = []  # list of (h, a, s_off, var)

    for key, idxs in pair_in_win.items():
        if len(idxs) == 2:
            i0, i1 = idxs
            used_g.add(i0); used_g.add(i1)
            h0, a0, orig0 = win_games[i0]
            h1, a1, orig1 = win_games[i1]
            # Game A: h0 hosts a0; Game B: h1 hosts a1 (where h1 == a0, a1 == h0)
            va = [model.NewBoolVar("") for _ in range(W_eff)]
            vb = [model.NewBoolVar("") for _ in range(W_eff)]
            model.AddExactlyOne(va)
            model.AddExactlyOne(vb)
            model.AddHint(va[orig0 - s0], 1)
            model.AddHint(vb[orig1 - s0], 1)
            for so in range(W_eff):
                if so != orig0 - s0: model.AddHint(va[so], 0)
                if so != orig1 - s0: model.AddHint(vb[so], 0)
                gv_h[h0][so].append(va[so]); gv_a[a0][so].append(va[so])
                gv_h[h1][so].append(vb[so]); gv_a[a1][so].append(vb[so])
                opp_v.setdefault((key[0], key[1], so), []).extend([va[so], vb[so]])
                reconstruct.append((h0, a0, so, va[so]))
                reconstruct.append((h1, a1, so, vb[so]))
        else:
            i0 = idxs[0]
            used_g.add(i0)
            h0, a0, orig0 = win_games[i0]
            va = [model.NewBoolVar("") for _ in range(W_eff)]
            model.AddExactlyOne(va)
            for so in range(W_eff):
                model.AddHint(va[so], 1 if so == orig0 - s0 else 0)
                gv_h[h0][so].append(va[so]); gv_a[a0][so].append(va[so])
                opp_v.setdefault((key[0], key[1], so), []).append(va[so])
                reconstruct.append((h0, a0, so, va[so]))

    # 1. One game per team per slot, and explicit is_away[t][so] BoolVar
    is_away = [[model.NewBoolVar("") for _ in range(W_eff)] for _ in range(n)]
    for t in range(n):
        for so in range(W_eff):
            model.Add(sum(gv_h[t][so]) + sum(gv_a[t][so]) == 1)
            model.Add(is_away[t][so] == sum(gv_a[t][so]))
            model.AddHint(is_away[t][so], 1 if rows[t][s0 + so] < 0 else 0)

    # 2. SE1 (no consecutive slot rematch: inside window AND boundary s0-1|s0 and s1-1|s1)
    for (u, v, so), vs in opp_v.items():
        if so + 1 < W_eff and (u, v, so + 1) in opp_v:
            model.Add(sum(vs) + sum(opp_v[u, v, so + 1]) <= 1)
    if s0 > 0:
        for t in range(n):
            prev_op = abs(rows[t][s0 - 1]) - 1
            if t < prev_op and (t, prev_op, 0) in opp_v:
                model.Add(sum(opp_v[t, prev_op, 0]) == 0)
    if s1 < R:
        for t in range(n):
            next_op = abs(rows[t][s1]) - 1
            if t < next_op and (t, next_op, W_eff - 1) in opp_v:
                model.Add(sum(opp_v[t, next_op, W_eff - 1]) == 0)

    # 3. CA3 across all 4-slot windows overlapping [s0 .. s1-1]
    ca_lo = max(0, s0 - 3)
    ca_hi = min(R - 4, s1 - 1)
    for t in range(n):
        for sw in range(ca_lo, ca_hi + 1):
            a_terms = []
            for k in range(4):
                sk = sw + k
                if s0 <= sk < s1:
                    a_terms.append(is_away[t][sk - s0])
                else:
                    a_terms.append(1 if rows[t][sk] < 0 else 0)
            model.Add(sum(a_terms) >= 1)
            model.Add(sum(a_terms) <= 3)

    # 4. Exact Linear Trip-Start Objective across [s0 .. min(R-1, s1)]
    obj_terms = []
    for t in range(n):
        for sk in range(s0, min(R, s1 + 1)):
            cur_a = is_away[t][sk - s0] if (s0 <= sk < s1) else (1 if rows[t][sk] < 0 else 0)
            prv_a = 0 if sk == 0 else (is_away[t][sk - 1 - s0] if (s0 <= sk - 1 < s1) else (1 if rows[t][sk - 1] < 0 else 0))
            ts = model.NewBoolVar("")
            model.Add(ts >= cur_a - prv_a)
            # Hint exact current trip start
            ca_val = 1 if rows[t][sk] < 0 else 0
            pa_val = 0 if sk == 0 else (1 if rows[t][sk - 1] < 0 else 0)
            model.AddHint(ts, 1 if (ca_val == 1 and pa_val == 0) else 0)
            obj_terms.append(ts)

    model.Minimize(sum(obj_terms))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    st = sv.Solve(model)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, con_total_travel(rows)

    new_rows = [list(r) for r in rows]
    for s in range(s0, s1):
        for t in range(n):
            new_rows[t][s] = 0
    for h, a, so, var in reconstruct:
        if sv.Value(var):
            new_rows[h][s0 + so] = a + 1
            new_rows[a][s0 + so] = -(h + 1)

    new_tr = con_total_travel(new_rows)
    old_tr = con_total_travel(rows)
    if new_tr <= old_tr:
        return new_rows, new_tr
    return rows, old_tr


def solve_con_team_subset(rows, subset_teams: list, secs: float = 4.0, workers: int = 6):
    """Exact full-season LNS over all games among `subset_teams` (k = 10..15 teams) across all R slots."""
    n = len(rows)
    R = len(rows[0])
    U = sorted(set(subset_teams))
    U_set = set(U)
    if len(U) < 3:
        return rows, con_total_travel(rows)

    # Free slots for each u in U: slots where u's opponent is ALSO in U!
    free_slots = {u: set() for u in U}
    orig_slot = {}  # (h, a) -> s for u, v in U
    for u in U:
        for s in range(R):
            v = rows[u][s]
            op = abs(v) - 1
            if op in U_set:
                free_slots[u].add(s)
                if v > 0:
                    orig_slot[u, op] = s

    model = cp_model.CpModel()
    # Variable x[h, a, s] for h != a in U, s in free_slots[h] & free_slots[a]
    x = {}
    by_team_h = {u: {s: [] for s in free_slots[u]} for u in U}
    by_team_a = {u: {s: [] for s in free_slots[u]} for u in U}
    by_pair_s = {}  # (min, max, s) -> list of vars

    for h in U:
        for a in U:
            if h == a:
                continue
            common_s = sorted(free_slots[h] & free_slots[a])
            vs = []
            os_ha = orig_slot[h, a]
            for s in common_s:
                # Also check SE1 against fixed outside games adjacent to s!
                bad_se1 = False
                if s > 0 and ((s - 1 not in free_slots[h] and abs(rows[h][s - 1]) - 1 == a) or (s - 1 not in free_slots[a] and abs(rows[a][s - 1]) - 1 == h)):
                    bad_se1 = True
                if s + 1 < R and ((s + 1 not in free_slots[h] and abs(rows[h][s + 1]) - 1 == a) or (s + 1 not in free_slots[a] and abs(rows[a][s + 1]) - 1 == h)):
                    bad_se1 = True
                if bad_se1:
                    continue
                v = model.NewBoolVar("")
                model.AddHint(v, 1 if s == os_ha else 0)
                x[h, a, s] = v
                vs.append(v)
                by_team_h[h][s].append(v)
                by_team_a[a][s].append(v)
                by_pair_s.setdefault((min(h, a), max(h, a), s), []).append(v)
            model.AddExactlyOne(vs)

    # 1. One game per free slot for each u in U, and away indicator
    is_away = {}
    for u in U:
        for s in range(R):
            if s in free_slots[u]:
                model.Add(sum(by_team_h[u][s]) + sum(by_team_a[u][s]) == 1)
                av = model.NewBoolVar("")
                model.Add(av == sum(by_team_a[u][s]))
                model.AddHint(av, 1 if rows[u][s] < 0 else 0)
                is_away[u, s] = av
            else:
                is_away[u, s] = 1 if rows[u][s] < 0 else 0

    # 2. SE1 between consecutive slots for internal pairs
    for i_idx, u in enumerate(U):
        for v in U[i_idx + 1 :]:
            for s in range(R - 1):
                l1 = by_pair_s.get((u, v, s), [])
                l2 = by_pair_s.get((u, v, s + 1), [])
                if l1 and l2:
                    model.Add(sum(l1) + sum(l2) <= 1)

    # 3. CA3 for all u in U across all R - 3 windows
    for u in U:
        for sw in range(R - 3):
            w_terms = [is_away[u, sw + k] for k in range(4)]
            if all(isinstance(z, int) for z in w_terms):
                continue
            model.Add(sum(w_terms) >= 1)
            model.Add(sum(w_terms) <= 3)

    # 4. Exact O(k·R) Linear Trip-Start Objective for all u in U
    obj_terms = []
    for u in U:
        for s in range(R):
            ca = is_away[u, s]
            pa = 0 if s == 0 else is_away[u, s - 1]
            if isinstance(ca, int) and isinstance(pa, int):
                continue
            ts = model.NewBoolVar("")
            model.Add(ts >= ca - pa)
            ca_v = 1 if rows[u][s] < 0 else 0
            pa_v = 0 if s == 0 else (1 if rows[u][s - 1] < 0 else 0)
            model.AddHint(ts, 1 if (ca_v == 1 and pa_v == 0) else 0)
            obj_terms.append(ts)

    model.Minimize(sum(obj_terms))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    st = sv.Solve(model)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, con_total_travel(rows)

    new_rows = [list(r) for r in rows]
    for u in U:
        for s in free_slots[u]:
            new_rows[u][s] = 0
    for (h, a, s), var in x.items():
        if sv.Value(var):
            new_rows[h][s] = a + 1
            new_rows[a][s] = -(h + 1)

    new_tr = con_total_travel(new_rows)
    old_tr = con_total_travel(rows)
    if new_tr <= old_tr:
        return new_rows, new_tr
    return rows, old_tr


def run_con_lns_cycle(rows, total_secs: float = 90.0, k_teams: int = 12, win_slots: int = 16, seed: int = 42):
    """Alternating Excess-Team LNS + Sliding Slot-Window LNS within `total_secs` budget."""
    # Cap RSS at 4.5 GB for safety
    try:
        resource.setrlimit(resource.RLIMIT_AS, (int(4.5 * 1024**3), int(4.5 * 1024**3)))
    except Exception:
        pass

    n = len(rows)
    R = len(rows[0])
    min_trips = (n - 1 + 2) // 3
    ilb = n * ((n - 1) + min_trips)
    rng = random.Random(seed)
    t0 = time.time()
    cur = [list(r) for r in rows]
    cur_tr = con_total_travel(cur)

    step = 0
    while time.time() - t0 < total_secs and cur_tr > ilb:
        rem = total_secs - (time.time() - t0)
        if rem < 1.5:
            break
        if step % 2 == 0:
            # Excess-team subset LNS: ALWAYS include teams with > min_trips!
            excess = [t for t in range(n) if con_team_trips(cur[t]) > min_trips]
            others = [t for t in range(n) if t not in excess]
            rng.shuffle(excess)
            rng.shuffle(others)
            sub = (excess + others)[: min(n, k_teams)]
            cur, cur_tr = solve_con_team_subset(cur, sub, secs=min(4.0, rem), workers=6)
        else:
            # Slot-window LNS centered on an isolated 1- or 2-game trip of an excess team!
            excess = [t for t in range(n) if con_team_trips(cur[t]) > min_trips]
            if excess:
                t_pick = rng.choice(excess)
                # Find short away trips on t_pick
                short_slots = []
                s = 0
                while s < R:
                    if cur[t_pick][s] < 0:
                        e = s
                        while e < R and cur[t_pick][e] < 0:
                            e += 1
                        if e - s <= 2:
                            short_slots.append(s)
                        s = e
                    else:
                        s += 1
                center = rng.choice(short_slots) if short_slots else rng.randrange(R)
                s0 = max(0, min(R - win_slots, center - win_slots // 2))
            else:
                s0 = rng.randrange(max(1, R - win_slots + 1))
            cur, cur_tr = solve_con_slot_window(cur, s0, win_slots, secs=min(3.5, rem), workers=6)
        step += 1

    return cur, cur_tr


def solve_con_global_swaphomes(rows, secs: float = 5.0, workers: int = 6):
    """Exact Global SwapHomes across ALL C(n, 2) pairs simultaneously with O(n·R) linear CON objective!"""
    n = len(rows)
    R = len(rows[0])
    # Find the two slots (s1, s2) for each unordered pair (i, j), i < j
    pair_slots = {}
    for t in range(n):
        for s in range(R):
            v = rows[t][s]
            if v > 0:
                a = v - 1
                key = (min(t, a), max(t, a))
                pair_slots.setdefault(key, []).append((s, t, a))

    model = cp_model.CpModel()
    flip = {key: model.NewBoolVar("") for key in pair_slots}
    for fv in flip.values():
        model.AddHint(fv, 0)

    is_away = [[None] * R for _ in range(n)]
    for key, gms in pair_slots.items():
        fv = flip[key]
        for s, h, a in gms:
            # Original: h is Home (away=0), a is Away (away=1). If fv==1: h is Away (1), a is Home (0)!
            is_away[h][s] = fv
            is_away[a][s] = fv.Not()

    for t in range(n):
        for sw in range(R - 3):
            w = [is_away[t][sw + k] for k in range(4)]
            model.Add(sum(w) >= 1)
            model.Add(sum(w) <= 3)

    trip_starts = []
    for t in range(n):
        for s in range(R):
            ts = model.NewBoolVar("")
            if s == 0:
                model.Add(ts >= is_away[t][0])
            else:
                model.Add(ts >= is_away[t][s] - is_away[t][s - 1])
            ca_v = 1 if rows[t][s] < 0 else 0
            pa_v = 0 if s == 0 else (1 if rows[t][s - 1] < 0 else 0)
            model.AddHint(ts, 1 if (ca_v == 1 and pa_v == 0) else 0)
            trip_starts.append(ts)

    model.Minimize(sum(trip_starts))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    st = sv.Solve(model)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, con_total_travel(rows)

    new_rows = [list(r) for r in rows]
    for key, gms in pair_slots.items():
        if sv.Value(flip[key]):
            for s, h, a in gms:
                new_rows[a][s] = h + 1
                new_rows[h][s] = -(a + 1)
    new_tr = con_total_travel(new_rows)
    old_tr = con_total_travel(rows)
    return (new_rows, new_tr) if new_tr <= old_tr else (rows, old_tr)
