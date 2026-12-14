"""
Exact Metric Slot-Window + Outside-SwapHomes CP-SAT Large-Neighborhood Search (`metric_window_lns.py`)
(`scans/2026-11-28-ttp-charlie/metric_window_lns.py`)

Destroys `W` consecutive slots `[s0 .. s0 + W - 1]` (`W = 5..7`) across ALL `n` teams simultaneously:
  1. Re-assigns all `n * W / 2` games in `[s0 .. s0 + W - 1]` to slots `s0 .. s0 + W - 1`.
  2. Simultaneously allows flipping Home/Away (`SwapHomes`) for any game `g = (h, a)` in the window
     paired with its outside rematch at `s_out` (with exact linear travel delta at `s_out` + exact `CA3`
     preservation at `s_out`!).
  3. Exact metric travel objective across `[s0 - 1 .. s0 + W]` using compact `W`-location indexing
     (only `<= 2W` possible locations per team instead of `n`!).
  4. Warm-started with current schedule so objective is guaranteed monotonically non-increasing.
"""
import os
import random
import resource
import sys
import time
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import supercluster_proto as sc1  # noqa: E402


def _loc_of(t: int, val: int) -> int:
    return t if val > 0 else (-val - 1)


def _out_flip_delta(D, rows, t: int, s_out: int, new_val: int) -> int:
    R = len(rows[0])
    old_loc = _loc_of(t, rows[t][s_out])
    new_loc = _loc_of(t, new_val)
    prev_loc = t if s_out == 0 else _loc_of(t, rows[t][s_out - 1])
    next_loc = t if s_out + 1 == R else _loc_of(t, rows[t][s_out + 1])
    return (D[(prev_loc, new_loc)] + D[(new_loc, next_loc)]) - (D[(prev_loc, old_loc)] + D[(old_loc, next_loc)])


def _can_flip_out_ca3(rows, t: int, s_out: int) -> bool:
    """Check if flipping H/A at s_out alone keeps CA3 valid on team t (ignoring window overlap)."""
    R = len(rows[0])
    cur_h = 1 if rows[t][s_out] > 0 else 0
    new_h = 1 - cur_h
    for sw in range(max(0, s_out - 3), min(R - 4, s_out) + 1):
        hs = 0
        for k in range(4):
            sk = sw + k
            hs += new_h if sk == s_out else (1 if rows[t][sk] > 0 else 0)
        if hs == 0 or hs == 4:
            return False
    return True


def solve_metric_slot_window(D, rows, s0: int, W: int = 5, allow_out_flip: bool = True, secs: float = 4.0, workers: int = 6):
    """Exact metric LNS over slots [s0 .. s0 + W - 1] with optional outside-rematch SwapHomes flips."""
    n = len(rows)
    R = len(rows[0])
    s1 = min(R, s0 + W)
    W_eff = s1 - s0
    if W_eff < 3:
        return rows, sc1.check_valid_and_travel(D, rows)[2]

    # Map every directed game (h, a) -> slot
    game_slot = {}
    for t in range(n):
        for s in range(R):
            v = rows[t][s]
            if v > 0:
                game_slot[t, v - 1] = s

    # Collect all games inside [s0 .. s1 - 1]
    win_games = []  # (h, a, orig_s, rematch_s)
    pair_in_win = {}
    for s in range(s0, s1):
        for t in range(n):
            v = rows[t][s]
            if v > 0:
                a = v - 1
                rem_s = game_slot[a, t]
                idx = len(win_games)
                win_games.append((t, a, s, rem_s))
                pair_in_win.setdefault((min(t, a), max(t, a)), []).append(idx)

    # Select a conflict-free subset of outside rematches eligible for SwapHomes flipping:
    # A game g=(h,a) with rem_s outside [s0-4 .. s1+3] is flippable if:
    #   1) flipping at rem_s preserves CA3 on both h and a, AND
    #   2) no two flippable games have rem_s within distance 3 on the same team (so deltas & CA3 are 100% independent!).
    flippable = {}  # g_idx -> (rem_s, delta_out_total)
    used_out_slots = {t: [] for t in range(n)}
    if allow_out_flip:
        for idx, (h, a, orig_s, rem_s) in enumerate(win_games):
            if s0 - 4 <= rem_s <= s1 + 3:
                continue  # too close to window boundary
            if len(pair_in_win[(min(h, a), max(h, a))]) > 1:
                continue  # both games already inside window
            if not (_can_flip_out_ca3(rows, h, rem_s) and _can_flip_out_ca3(rows, a, rem_s)):
                continue
            if any(abs(rem_s - os_) <= 3 for os_ in used_out_slots[h]) or any(abs(rem_s - os_) <= 3 for os_ in used_out_slots[a]):
                continue
            used_out_slots[h].append(rem_s)
            used_out_slots[a].append(rem_s)
            # At rem_s: originally a hosted h (rows[a][rem_s] = h+1, rows[h][rem_s] = -(a+1)).
            # If flipped: h hosts a (rows[h][rem_s] = a+1, rows[a][rem_s] = -(h+1)).
            dh = _out_flip_delta(D, rows, h, rem_s, a + 1)
            da = _out_flip_delta(D, rows, a, rem_s, -(h + 1))
            flippable[idx] = (rem_s, dh + da)

    model = cp_model.CpModel()

    # For each game g_idx = (h, a, orig_s, rem_s):
    #   - If NOT flippable: x_norm[g, so] for so in 0..W_eff-1 (h hosts a at s0+so)
    #   - If flippable: x_norm[g, so] (h hosts a) AND x_flip[g, so] (a hosts h), with sum(x_norm) + sum(x_flip) == 1!
    #     And flip_var[g] = sum(x_flip[g, so])!
    # Per team t, slot so: track list of (loc_id, is_away_bit, var)
    team_slot_opts = [[[] for _ in range(W_eff)] for _ in range(n)]
    opp_slot_vars = {}  # (u, v, so) -> list of vars
    flip_vars = {}      # g_idx -> BoolVar
    reconstruct = []    # (g_idx, h_eff, a_eff, so, var)

    for idx, (h, a, orig_s, rem_s) in enumerate(win_games):
        orig_so = orig_s - s0
        u, v = (h, a) if h < a else (a, h)
        if idx in flippable:
            v_norm = [model.NewBoolVar("") for _ in range(W_eff)]
            v_flip = [model.NewBoolVar("") for _ in range(W_eff)]
            model.AddExactlyOne(v_norm + v_flip)
            fv = model.NewBoolVar("")
            model.Add(fv == sum(v_flip))
            model.AddHint(fv, 0)
            flip_vars[idx] = fv
            for so in range(W_eff):
                model.AddHint(v_norm[so], 1 if so == orig_so else 0)
                model.AddHint(v_flip[so], 0)
                # Normal: h hosts a (h at h, a at h)
                team_slot_opts[h][so].append((h, 0, v_norm[so]))
                team_slot_opts[a][so].append((h, 1, v_norm[so]))
                # Flipped: a hosts h (a at a, h at a)
                team_slot_opts[a][so].append((a, 0, v_flip[so]))
                team_slot_opts[h][so].append((a, 1, v_flip[so]))
                opp_slot_vars.setdefault((u, v, so), []).extend([v_norm[so], v_flip[so]])
                reconstruct.append((idx, h, a, so, v_norm[so]))
                reconstruct.append((idx, a, h, so, v_flip[so]))
        else:
            v_norm = [model.NewBoolVar("") for _ in range(W_eff)]
            model.AddExactlyOne(v_norm)
            for so in range(W_eff):
                model.AddHint(v_norm[so], 1 if so == orig_so else 0)
                team_slot_opts[h][so].append((h, 0, v_norm[so]))
                team_slot_opts[a][so].append((h, 1, v_norm[so]))
                opp_slot_vars.setdefault((u, v, so), []).append(v_norm[so])
                reconstruct.append((idx, h, a, so, v_norm[so]))

    # 1. One game per team per slot + compact location indicator `at_loc[t][so][loc]` + `is_away[t][so]`
    is_away = [[model.NewBoolVar("") for _ in range(W_eff)] for _ in range(n)]
    at_loc = [[{} for _ in range(W_eff)] for _ in range(n)]

    for t in range(n):
        for so in range(W_eff):
            opts = team_slot_opts[t][so]
            model.AddExactlyOne([var for _, _, var in opts])
            aw_vars = [var for _, is_a, var in opts if is_a == 1]
            model.Add(is_away[t][so] == sum(aw_vars))
            model.AddHint(is_away[t][so], 1 if rows[t][s0 + so] < 0 else 0)

            by_loc = {}
            for loc, _, var in opts:
                by_loc.setdefault(loc, []).append(var)
            cur_loc = _loc_of(t, rows[t][s0 + so])
            for loc, lvars in by_loc.items():
                if len(lvars) == 1:
                    at_loc[t][so][loc] = lvars[0]
                else:
                    lv = model.NewBoolVar("")
                    model.Add(lv == sum(lvars))
                    model.AddHint(lv, 1 if loc == cur_loc else 0)
                    at_loc[t][so][loc] = lv

    # 2. SE1 (inside window + boundary s0-1|s0 and s1-1|s1)
    for (u, v, so), vs in opp_slot_vars.items():
        if so + 1 < W_eff and (u, v, so + 1) in opp_slot_vars:
            model.Add(sum(vs) + sum(opp_slot_vars[u, v, so + 1]) <= 1)
    if s0 > 0:
        for t in range(n):
            op = abs(rows[t][s0 - 1]) - 1
            if t < op and (t, op, 0) in opp_slot_vars:
                model.Add(sum(opp_slot_vars[t, op, 0]) == 0)
    if s1 < R:
        for t in range(n):
            op = abs(rows[t][s1]) - 1
            if t < op and (t, op, W_eff - 1) in opp_slot_vars:
                model.Add(sum(opp_slot_vars[t, op, W_eff - 1]) == 0)

    # 3. CA3 across all 4-slot windows overlapping [s0 .. s1 - 1]
    for t in range(n):
        for sw in range(max(0, s0 - 3), min(R - 4, s1 - 1) + 1):
            w_terms = []
            for k in range(4):
                sk = sw + k
                if s0 <= sk < s1:
                    w_terms.append(is_away[t][sk - s0])
                else:
                    w_terms.append(1 if rows[t][sk] < 0 else 0)
            model.Add(sum(w_terms) >= 1)
            model.Add(sum(w_terms) <= 3)

    # 4. Exact Metric Travel Objective across [s0 - 1 .. s1] + outside SwapHomes deltas!
    obj_terms = []
    # Outside SwapHomes exact linear deltas
    for idx, (_, delta_out) in flippable.items():
        if delta_out != 0:
            obj_terms.append(int(delta_out) * flip_vars[idx])

    for t in range(n):
        # Entry edge: (s0 - 1 -> s0)
        prev_loc = t if s0 == 0 else _loc_of(t, rows[t][s0 - 1])
        for loc, lv in at_loc[t][0].items():
            d = D[(prev_loc, loc)]
            if d != 0:
                obj_terms.append(int(d) * lv)
        # Exit edge: (s1 - 1 -> s1)
        next_loc = t if s1 == R else _loc_of(t, rows[t][s1])
        for loc, lv in at_loc[t][W_eff - 1].items():
            d = D[(loc, next_loc)]
            if d != 0:
                obj_terms.append(int(d) * lv)
        # Internal edges: (so -> so + 1) for so in 0..W_eff-2
        for so in range(W_eff - 1):
            cur_l1 = _loc_of(t, rows[t][s0 + so])
            cur_l2 = _loc_of(t, rows[t][s0 + so + 1])
            for l1, v1 in at_loc[t][so].items():
                for l2, v2 in at_loc[t][so + 1].items():
                    d = D[(l1, l2)]
                    if d == 0:
                        continue
                    tr_v = model.NewBoolVar("")
                    model.Add(tr_v >= v1 + v2 - 1)
                    model.AddHint(tr_v, 1 if (l1 == cur_l1 and l2 == cur_l2) else 0)
                    obj_terms.append(int(d) * tr_v)

    model.Minimize(sum(obj_terms))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    st = sv.Solve(model)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, sc1.check_valid_and_travel(D, rows)[2]

    new_rows = [list(r) for r in rows]
    for s in range(s0, s1):
        for t in range(n):
            new_rows[t][s] = 0
    for idx, h_eff, a_eff, so, var in reconstruct:
        if sv.Value(var):
            new_rows[h_eff][s0 + so] = a_eff + 1
            new_rows[a_eff][s0 + so] = -(h_eff + 1)
    for idx, (rem_s, _) in flippable.items():
        if sv.Value(flip_vars[idx]):
            h, a, _, _ = win_games[idx]
            new_rows[h][rem_s] = a + 1
            new_rows[a][rem_s] = -(h + 1)

    ok, vc, new_tr = sc1.check_valid_and_travel(D, new_rows)
    old_tr = sc1.check_valid_and_travel(D, rows)[2]
    if ok and new_tr < old_tr:
        return new_rows, new_tr
    return rows, old_tr


def run_metric_window_sweep(D, rows, W: int = 5, stride: int = 2, secs_per_win: float = 3.5, max_total_secs: float = 90.0):
    """Slide exact Metric Slot-Window + Outside-SwapHomes LNS across the full season."""
    try:
        resource.setrlimit(resource.RLIMIT_AS, (int(4.8 * 1024**3), int(4.8 * 1024**3)))
    except Exception:
        pass
    R = len(rows[0])
    cur = [list(r) for r in rows]
    cur_tr = sc1.check_valid_and_travel(D, cur)[2]
    t0 = time.time()
    starts = list(range(0, max(1, R - W + 1), stride))
    if starts[-1] != R - W:
        starts.append(R - W)
    imps = 0
    for s0 in starts:
        rem = max_total_secs - (time.time() - t0)
        if rem < 1.5:
            break
        nr, ntr = solve_metric_slot_window(D, cur, s0, W=W, allow_out_flip=True, secs=min(secs_per_win, rem), workers=6)
        if ntr < cur_tr:
            imps += 1
            cur, cur_tr = nr, ntr
    return cur, cur_tr, imps


if __name__ == "__main__":
    # Fast 2-minute Step-0 Gate on GAL28 (+0.86%) and LINE28 (+1.16%)!
    bmap = tio.load_board_map()
    for nm, ckpt in [
        ("GAL28", os.path.join(CHARLIE_DIR, "work", "saved_j19_ov", "GAL28_75627.sched")),
        ("LINE28", os.path.join(CHARLIE_DIR, "work", "saved_branch3a", "LINE28_5928.sched")),
    ]:
        ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]
        rows = tio.read_sched_file(ckpt)
        tr0 = sc1.check_valid_and_travel(D, rows)[2]
        t0 = time.time()
        r1, tr1, imps = run_metric_window_sweep(D, rows, W=5, stride=3, secs_per_win=3.0, max_total_secs=60.0)
        print(f"[GATE {nm}] W=5 sweep ({time.time()-t0:.1f}s): {tr0} -> {tr1} (delta={tr1-tr0:+d}, imps={imps}, vs UB {ub}: {tr1-ub:+d} / {100*(tr1-ub)/ub:+.2f}%)", flush=True)
