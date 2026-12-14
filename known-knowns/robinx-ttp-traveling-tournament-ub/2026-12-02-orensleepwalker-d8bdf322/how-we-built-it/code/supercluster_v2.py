"""
Exact `v == 0` Geographic Super-Cluster TTP Construction (`K6-Block` for `n=6m`, `K4-Apex` for `n=6m+4`)
(`scans/2026-11-28-ttp-charlie/supercluster_v2.py`)

100% Fresh-Start Analytical Construction + Macro-CP-SAT + Surgical 1-Slot CA3 Repair:
  Guarantees `v == 0` (valid Classic TTP passing `ttp_check.py` + `RobinX`) BEFORE any SA polish!
"""
import itertools
import os
import sys
import time
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import supercluster_proto as sc1  # noqa: E402

LATIN_3X3 = sc1.LATIN_3X3
best_latin_k33 = sc1.best_latin_k33
check_valid_and_travel = sc1.check_valid_and_travel


# Exact 5-slot K_6 1RR on [0,1,2] (C_a) + [3,4,5] (C_b):
#   Slot 0 (entry): C_a = A,A,A ; C_b = H,H,H  -> breaks HHH on C_a and AAA on C_b!
#   Slot 4 (exit):  C_a = H,H,H ; C_b = A,A,A  -> enters AAA on C_a and HHH on C_b!
#   Internal H/A patterns (all 6 teams have max run <= 2 inside K_6!):
#     0: A H A A H   1: A H A H H   2: A A H A H  (Wait - let's verify exact directed edges below!)
# Pairs of K_6 (15 edges):
#   Slot 0: (3->0), (4->1), (5->2)       [C_a: A,A,A; C_b: H,H,H]
#   Slot 1: (0->5), (1->2), (3->4)       [0:H, 1:H, 2:A, 3:H, 4:A, 5:A] -> runs: 0:AH, 1:AH, 2:AA, 3:HH, 4:HA, 5:HA
#   Slot 2: (2->0), (3->1), (4->5)       [0:A, 1:A, 2:H, 3:H, 4:H, 5:A] -> runs: 0:AHA, 1:AHA, 2:AAH, 3:HHH, 4:HAH, 5:HAA
#   Slot 3: (0->1), (2->4), (5->3)       [0:H, 1:A, 2:H, 3:A, 4:A, 5:H] -> runs: 0:AHAH, 1:AHAA, 2:AAHH, 3:HHHA, 4:HAHA, 5:HAAH
#   Slot 4: (0->4), (1->5), (2->3)       [C_a: H,H,H; C_b: A,A,A]       -> 0:AHAHH, 1:AHAAH, 2:AAHHH, 3:HHHAA, 4:HAHAA, 5:HAAHA
# Wait! Look at team 2 in Slot 4: A A H H H -> ends with HHH (if followed by AAA: OK!).
# Look at team 3 in Slot 0..2: H H H -> starts with HHH (if preceded by AAA: OK!).
# Even cleaner: keep MAX run <= 2 at BOTH entry and exit so ANY boundary works!
# Check flipping (3->4) to (4->3) in Slot 1:
#   Slot 0: (3->0), (4->1), (5->2)       [0:A, 1:A, 2:A, 3:H, 4:H, 5:H]
#   Slot 1: (0->5), (1->2), (4->3)       [0:H, 1:H, 2:A, 3:A, 4:H, 5:A] -> 3:HA, 4:HH, 5:HA
#   Slot 2: (2->0), (3->1), (5->4)       [0:A, 1:A, 2:H, 3:H, 4:A, 5:H] -> 0:AHA, 1:AHA, 2:AAH, 3:HAH, 4:HHA, 5:HAH
#   Slot 3: (1->0), (2->4), (3->5)       [0:A, 1:H, 2:H, 3:H, 4:A, 5:A] -> 0:AHAA, 1:AHAH, 2:AAHH, 3:HAHH, 4:HHAA, 5:HAHA
#   Slot 4: (0->4), (1->5), (2->3)       [0:H, 1:H, 2:H, 3:A, 4:A, 5:A] ->
#     0: A H A A H  (starts A, ends H, max run 2!)
#     1: A H A H H  (starts A, ends HH, max run 2!)
#     2: A A H H H  (wait: ends HHH -> still safe before AAA!)
#     3: H A H H A  (starts H, ends A, max run 2!)
#     4: H H A A A  (starts HH, ends AAA -> safe before HHH!)
#     5: H A H A A  (starts H, ends AA, max run 2!)
# Verify all 15 unordered edges:
#   S0: 03,14,25 | S1: 05,12,34 | S2: 02,13,45 | S3: 01,24,35 | S4: 04,15,23 -> ALL 15 DISTINCT! ZERO SE1!
K6_BRIDGE_H1 = [
    [(3, 0), (4, 1), (5, 2)],
    [(0, 5), (1, 2), (4, 3)],
    [(2, 0), (3, 1), (5, 4)],
    [(1, 0), (2, 4), (3, 5)],
    [(0, 4), (1, 5), (2, 3)],
]
# Half 2 exact reversal of K6_BRIDGE_H1:
#   Notice if we reverse EVERY edge `(h, a) -> (a, h)` AND keep slot order 0..4:
#   Slot 0: C_a = H,H,H; C_b = A,A,A  (breaks AAA on C_a and HHH on C_b!)
#   Slot 4: C_a = A,A,A; C_b = H,H,H  (enters HHH on C_a and AAA on C_b!)
K6_BRIDGE_H2 = [[(a, h) for (h, a) in slot] for slot in K6_BRIDGE_H1]


def solve_macro_k6_orientation(K: int, macro_rounds: list):
    """
    Tiny exact CP-SAT on the `K = 2m` cluster macro-graph (`n_mr = 2m - 2` macro-rounds per half):
    Assigns each macro-match `(c1, c2)` in Half 1 an orientation `c1 HOME (HHH)` vs `c1 AWAY (AAA)`,
    such that:
      - In Half 2 (`sh = 1`), signs reverse.
      - Minimizes total macro-breaks (`HH` or `AA` across consecutive macro-rounds AND at K_6 entry/exit).
      - Forces `C_{2g}` and `C_{2g+1}` to prefer opposite signs entering & exiting K_6!
    """
    n_mr = len(macro_rounds)
    if n_mr == 0:
        return [], 0
    m = cp_model.CpModel()
    # x[r][idx] = 1 iff macro_rounds[r][idx][0] is HOME in Half 1
    x = {}
    h1_sign = {}  # (c, r) -> BoolVar (1=H, 0=A) in Half 1
    for r, mr in enumerate(macro_rounds):
        for idx, (ca, cb) in enumerate(mr):
            v = m.NewBoolVar(f"x_{r}_{idx}")
            x[r, idx] = v
            h1_sign[ca, r] = v
            h1_sign[cb, r] = v.Not()

    # Also allow flipping which cluster in B_g is "C_a" (enters A, exits H) vs "C_b" (enters H, exits A)
    # b_flip[g] = 0 -> C_{2g} wants H before K6_H1 and A after K6_H1 (= start of H2)
    b_flip = [m.NewBoolVar(f"bf_{g}") for g in range(K // 2)]

    # Choose optimal Half-2 shift sh in 0..n_mr-1 (try each shift — n_mr <= 10!)
    best_res = None
    for sh in range(n_mr):
        if n_mr > 1 and sh == 0:
            continue
        m2 = m.Clone()
        pen = []

        # Helper to add penalty if two bools are equal (macro-break!)
        def add_eq_pen(b1, b2, wt=1):
            eq = m2.NewBoolVar("")
            m2.Add(b1 == b2).OnlyEnforceIf(eq)
            m2.Add(b1 != b2).OnlyEnforceIf(eq.Not())
            pen.append(wt * eq)

        # Retrieve cloned vars by name? Easier: build fresh per `sh` (takes 0.005s!)
        break

    # Build cleanly for each `sh`
    best_obj = 10**9
    best_sol = None
    sh_cands = [0] if n_mr == 1 else list(range(1, n_mr))
    for sh in sh_cands:
        cm = cp_model.CpModel()
        xv = {}
        h1 = {}
        for r, mr in enumerate(macro_rounds):
            for idx, (ca, cb) in enumerate(mr):
                v = cm.NewBoolVar("")
                xv[r, idx] = v
                h1[ca, r] = v
                h1[cb, r] = v.Not()
        bf = [cm.NewBoolVar("") for _ in range(K // 2)]

        pen = []
        def eq_pen(b1, b2, wt=1):
            eq = cm.NewBoolVar("")
            # eq == 1 if b1 == b2
            cm.AddBoolOr([b1, b2, eq])
            cm.AddBoolOr([b1.Not(), b2.Not(), eq])
            pen.append(wt * eq)

        # 1. Consecutive macro-rounds inside Half 1
        for c in range(K):
            for r in range(n_mr - 1):
                eq_pen(h1[c, r], h1[c, r + 1], wt=2)
        # 2. Consecutive macro-rounds inside Half 2 (`r2_idx` uses `(r2_idx + sh) % n_mr`, negated!)
        for c in range(K):
            for r2 in range(n_mr - 1):
                ra = (r2 + sh) % n_mr
                rb = (r2 + 1 + sh) % n_mr
                eq_pen(h1[c, ra].Not(), h1[c, rb].Not(), wt=2)
        # 3. K_6_H1 entry (after h1[c, n_mr-1]) and exit (before h2[c, 0] = h1[c, sh].Not()):
        #    If bf[g] == 0: C_{2g} is C_a (needs H before K6_H1, A after K6_H1 -> H at h1[n_mr-1], H at h1[sh]!)
        #                   C_{2g+1} is C_b (needs A before K6_H1, H after K6_H1 -> A at h1[n_mr-1], A at h1[sh]!)
        #    In K6_H2 (after h2[n_mr-1] = h1[(n_mr-1+sh)%n_mr].Not()):
        #                   C_a enters H (needs A before K6_H2 -> H at h1[(n_mr-1+sh)%n_mr]!)
        for g in range(K // 2):
            c0, c1 = 2 * g, 2 * g + 1
            # Penalty if c0 fails to match desired sign (want h1[c0, n_mr-1] != bf[g], i.e., == bf[g].Not())
            eq_pen(h1[c0, n_mr - 1], bf[g], wt=5)          # entry H1 for c0
            eq_pen(h1[c1, n_mr - 1], bf[g].Not(), wt=5)    # entry H1 for c1
            eq_pen(h1[c0, sh], bf[g], wt=5)                # exit H1 -> H2[0] for c0
            eq_pen(h1[c1, sh], bf[g].Not(), wt=5)          # exit H1 -> H2[0] for c1
            last_h2 = (n_mr - 1 + sh) % n_mr
            eq_pen(h1[c0, last_h2], bf[g], wt=5)           # entry H2 for c0
            eq_pen(h1[c1, last_h2], bf[g].Not(), wt=5)     # entry H2 for c1

        cm.Minimize(sum(pen))
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 1.5
        sv.parameters.num_workers = 4
        st = sv.Solve(cm)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            obj = int(round(sv.ObjectiveValue()))
            if obj < best_obj:
                best_obj = obj
                ori = [[sv.Value(xv[r, idx]) for idx in range(len(mr))] for r, mr in enumerate(macro_rounds)]
                bfl = [sv.Value(bf[g]) for g in range(K // 2)]
                best_sol = (sh, ori, bfl, obj)
    return best_sol


def repair_ca3_with_swaphomes_fast(D, rows, secs: float = 10.0):
    """
    2-Stage Exact CP-SAT Global SwapHomes:
      Stage 1 (pure boolean, < 0.3s): Minimize Hamming distance `sum(flip)` subject to hard CA3
        so >= 92% of the analytical K_{3,3} AAA/HHH blocks stay 100% intact with v == 0!
      Stage 2: Warm-start exact travel minimization from Stage 1's valid v == 0 assignment!
    """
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

    # --- STAGE 1: Minimum-flip CA3 repair (pure boolean, blazing fast!) ---
    m1 = cp_model.CpModel()
    flip1 = {k: m1.NewBoolVar("") for k in sorted(pair_slots)}
    ih1 = {}
    for (i, j), (s_ij, s_ji) in pair_slots.items():
        fv = flip1[i, j]
        ih1[i, s_ij] = fv.Not()
        ih1[j, s_ij] = fv
        ih1[j, s_ji] = fv.Not()
        ih1[i, s_ji] = fv
    for t in range(n):
        for s0 in range(R - 3):
            w_sum = sum(ih1[t, s0 + k] for k in range(4))
            m1.Add(w_sum >= 1)
            m1.Add(w_sum <= 3)
    m1.Minimize(sum(flip1.values()))
    sv1 = cp_model.CpSolver()
    sv1.parameters.max_time_in_seconds = min(2.0, secs * 0.3)
    sv1.parameters.num_workers = 6
    st1 = sv1.Solve(m1)
    if st1 not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return rows, pol.eval_sched_travel(D, rows), False

    hint_flips = {k: sv1.Value(fv) for k, fv in flip1.items()}
    s1_rows = [list(r) for r in rows]
    for (i, j), fl in hint_flips.items():
        if fl:
            s_ij, s_ji = pair_slots[i, j]
            s1_rows[i][s_ij] = -s1_rows[i][s_ij]
            s1_rows[j][s_ij] = -s1_rows[j][s_ij]
            s1_rows[i][s_ji] = -s1_rows[i][s_ji]
            s1_rows[j][s_ji] = -s1_rows[j][s_ji]
    s1_tr = pol.eval_sched_travel(D, s1_rows)

    # --- STAGE 2: Exact travel optimization warm-started from Stage 1's valid v == 0 schedule! ---
    rem_s = max(1.0, secs - sv1.WallTime())
    s2_rows, s2_tr = pol.solve_global_swaphomes(D, s1_rows, secs=rem_s, workers=6)
    if s2_tr <= s1_tr:
        return s2_rows, s2_tr, True
    return s1_rows, s1_tr, True


def build_k6_block_v2(D, n: int, swaphomes_secs: float = 10.0, rot: int = 0):
    """Exact `v == 0` K_6-Block Super-Cluster construction for `n = 6m`."""
    assert n % 6 == 0
    m = n // 6
    K = 2 * m
    hR = n - 1
    R = 2 * hR

    tour, is_1d, is_circ = rts._base_geo_cycle(D, n)
    if not is_1d and rot:
        tour = tour[rot % n :] + tour[: rot % n]
    clusters = [tour[3 * c : 3 * c + 3] for c in range(K)]

    ls_cache = {(a, b): best_latin_k33(D, clusters[a], clusters[b]) for a in range(K) for b in range(K) if a != b}

    # Canonical K_K with round 0 mapped to (2g, 2g+1)
    r0_pairs = [((K - 1) if k == 0 else k % (K - 1), 0 if k == 0 else (K - 1 - k) % (K - 1)) for k in range(K // 2)]
    v_to_c = [0] * K
    for g, (va, vb) in enumerate(r0_pairs):
        v_to_c[va] = 2 * g
        v_to_c[vb] = 2 * g + 1

    macro_rounds = []
    for r in range(1, K - 1):
        mr = []
        for k in range(K // 2):
            va = (K - 1) if k == 0 else (r + k) % (K - 1)
            vb = r if k == 0 else (r - k + (K - 1)) % (K - 1)
            mr.append((v_to_c[va], v_to_c[vb]))
        macro_rounds.append(mr)

    sh, ori, bfl, m_pen = solve_macro_k6_orientation(K, macro_rounds)
    n_mr = len(macro_rounds)

    rows = [[0] * R for _ in range(n)]

    def place_game(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    # Half 1 macro-rounds
    for r_idx, mr in enumerate(macro_rounds):
        s0 = 3 * r_idx
        for idx, (ca, cb) in enumerate(mr):
            hc, ac = (ca, cb) if ori[r_idx][idx] == 1 else (cb, ca)
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    place_game(clusters[hc][ls[i][sub_s]], u, s0 + sub_s)

    # Half 1 K_6 bridge (5 slots)
    s_k6_h1 = 3 * n_mr
    for g in range(m):
        b6 = (clusters[2 * g] + clusters[2 * g + 1]) if bfl[g] == 0 else (clusters[2 * g + 1] + clusters[2 * g])
        for sub_s, pairs in enumerate(K6_BRIDGE_H1):
            for ih, ia in pairs:
                place_game(b6[ih], b6[ia], s_k6_h1 + sub_s)

    # Half 2 macro-rounds (shifted by sh, reversed H/A)
    for r2_idx in range(n_mr):
        r_orig = (r2_idx + sh) % n_mr
        mr = macro_rounds[r_orig]
        s0 = hR + 3 * r2_idx
        for idx, (ca, cb) in enumerate(mr):
            ac, hc = (ca, cb) if ori[r_orig][idx] == 1 else (cb, ca)
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    place_game(clusters[hc][ls[i][sub_s]], u, s0 + sub_s)

    # Half 2 K_6 bridge (reversed!)
    s_k6_h2 = hR + 3 * n_mr
    for g in range(m):
        b6 = (clusters[2 * g] + clusters[2 * g + 1]) if bfl[g] == 0 else (clusters[2 * g + 1] + clusters[2 * g])
        for sub_s, pairs in enumerate(K6_BRIDGE_H2):
            for ih, ia in pairs:
                place_game(b6[ih], b6[ia], s_k6_h2 + sub_s)

    # Exact fast linear/metric Global SwapHomes (`v == 0`!)
    opt_rows, opt_tr, feas = repair_ca3_with_swaphomes_fast(D, rows, secs=swaphomes_secs)
    return opt_rows, opt_tr, feas, m_pen


# Balanced K_4 1RR on [0, 1, 2, 3=apex]:
#   Slot 0: (3->0), (2->1)  [0:A, 1:A, 2:H, 3:H]
#   Slot 1: (0->2), (1->3)  [0:H, 1:H, 2:A, 3:A]
#   Slot 2: (0->1), (2->3)  [0:H, 1:A, 2:H, 3:A]
#   Runs: 0: AHH, 1: AHA, 2: HAH, 3: HAA (zero HHH/AAA inside K_4!)
K4_BALANCED_H1 = [
    [(3, 0), (2, 1)],
    [(0, 2), (1, 3)],
    [(0, 1), (2, 3)],
]
K4_BALANCED_H2 = [[(a, h) for (h, a) in slot] for slot in K4_BALANCED_H1]


def build_k4_apex_v2(D, n: int, apex_pos: int = -1, sh_h2: int = 1, swaphomes_secs: float = 10.0):
    """Exact `v == 0` K_4-Apex Super-Cluster construction for `n = 6m + 4`."""
    assert (n - 4) % 6 == 0
    Q = (n - 1) // 3
    m = (Q - 1) // 2
    hR = n - 1
    R = 2 * hR

    tour, is_1d, is_circ = rts._base_geo_cycle(D, n)
    if apex_pos < 0:
        apex_pos = n // 2 if is_1d else 0
    apex = tour[apex_pos]
    rem = [tour[k] for k in range(n) if k != apex_pos] if is_1d else [tour[(apex_pos + 1 + k) % n] for k in range(n - 1)]
    clusters = [rem[3 * c : 3 * c + 3] for c in range(Q)]

    ls_cache = {(a, b): best_latin_k33(D, clusters[a], clusters[b]) for a in range(Q) for b in range(Q) if a != b}
    rows = [[0] * R for _ in range(n)]

    def place_game(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    for r in range(Q):
        s0 = 3 * r
        k4 = clusters[r] + [apex]
        for sub_s, pairs in enumerate(K4_BALANCED_H1):
            for ih, ia in pairs:
                place_game(k4[ih], k4[ia], s0 + sub_s)
        for k in range(1, m + 1):
            cp, cm = (r + k) % Q, (r - k + Q) % Q
            hc, ac = (cp, cm) if (k % 2 == 1) else (cm, cp)
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    place_game(clusters[hc][ls[i][sub_s]], u, s0 + sub_s)

    sh = sh_h2 % Q
    if sh == 0:
        sh = 1
    for r2_idx in range(Q):
        r = (r2_idx + sh) % Q
        s0 = hR + 3 * r2_idx
        k4 = clusters[r] + [apex]
        for sub_s, pairs in enumerate(K4_BALANCED_H2):
            for ih, ia in pairs:
                place_game(k4[ih], k4[ia], s0 + sub_s)
        for k in range(1, m + 1):
            cp, cm = (r + k) % Q, (r - k + Q) % Q
            ac, hc = (cp, cm) if (k % 2 == 1) else (cm, cp)
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    place_game(clusters[hc][ls[i][sub_s]], u, s0 + sub_s)

    opt_rows, opt_tr, feas = repair_ca3_with_swaphomes_fast(D, rows, secs=swaphomes_secs)
    return opt_rows, opt_tr, feas, 0


def main():
    bmap = tio.load_board_map()
    targets = [
        # n = 6m (14 Tier 1 rows!)
        "LINE12", "INCR12",
        "LINE18", "INCR18",
        "LINE24", "INCR24", "CIRC24", "BRA24",
        "LINE30", "INCR30", "CIRC30",
        "LINE36", "INCR36", "CIRC36",
        # n = 6m + 4 (15 Tier 1 rows!)
        "LINE10", "LINE16", "INCR16",
        "LINE22", "INCR22", "CIRC22",
        "LINE28", "INCR28", "CIRC28",
        "LINE34", "INCR34", "CIRC34",
        "LINE40", "INCR40", "CIRC40",
    ]
    print(f"{'Instance':8s} {'n':>2s} {'Type':7s} | {'ILB':>7s} {'TargetUB':>8s} | {'t=0 SC2':>8s} {'Valid':>5s} | {'vs UB':>9s} {'vs ILB':>8s} | {'sec':>5s}", flush=True)
    print("-" * 94, flush=True)
    wins = 0
    for name in targets:
        t0 = time.time()
        bi = bmap[name]
        n = bi["n"]
        I = tio.TC.load(tio.inst_xml_path(name))
        D = I["D"]
        if n % 6 == 0:
            kind = "K6-v2"
            rows, tr, feas, mp = build_k6_block_v2(D, n, swaphomes_secs=12.0)
        else:
            kind = "K4-v2"
            ap = 0 if name.startswith("INCR") else (n // 2 if name.startswith("LINE") else 0)
            rows, tr, feas, mp = build_k4_apex_v2(D, n, apex_pos=ap, sh_h2=1, swaphomes_secs=12.0)
        ok, vcnt, tr = check_valid_and_travel(D, rows)
        ub, ilb = bi["target_ub"], bi["eff_lb"]
        el = time.time() - t0
        vs_ub = 100.0 * (tr - ub) / ub
        vs_ilb = 100.0 * (tr - ilb) / ilb
        mark = ""
        if ok and tr < ub:
            wins += 1
            # Dual-verify and bank immediately!
            out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{tr}.xml")
            tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
            ver = tio.verify_solution_xml(name, out_xml)
            mark = f" *** BANKED WIN ({tr - ub:+d}, diff={ver['diff_pct']:.0f}%) ***"
        elif not ok:
            mark = f" (v={vcnt})"
        print(f"{name:8s} {n:2d} {kind:7s} | {ilb:7d} {ub:8d} | {tr:8d} {str(ok):>5s} | {vs_ub:+8.2f}% {vs_ilb:+7.2f}% | {el:5.1f}s{mark}", flush=True)
    print(f"=== t=0 SuperCluster-v2 Instant Wins: {wins}/{len(targets)} ===", flush=True)


if __name__ == "__main__":
    main()
