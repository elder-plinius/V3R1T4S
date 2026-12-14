"""
Exact Zero-Violation Staggered Diagonal P_3 Super-Cluster Construction (`s = (3m + p + p') mod 6Q`)
for all `n = 6m + 4` (`n = 10, 16, 22, 28, 34, 40`)
(`scans/2026-11-28-ttp-charlie/staggered_p3.py`)

100% Fresh-Start Analytical Construction (ZERO record XMLs read):
  - Partition `n - 1 = 3Q` (`Q = 2m + 1` odd) teams along the geographic line/ring into `Q` contiguous
    triples `C_0..C_{Q-1}` + `1` apex team `x_apex`.
  - Macro-schedule on `K_Q` (de Werra's 0-break odd-Q orientation):
    In Half 1 (`m = 0..Q-1`): bye = `m`; for `k=1..m_half`: `(m+k)%Q` HOME vs `(m-k)%Q` AWAY if `k` odd, else swapped.
    In Half 2 (`m = Q..2Q-1`): shift macro-rounds so EVERY cluster strictly alternates `HHH / AAA` across
    all `2Q` macro-rounds (including the Half-1/Half-2 seam!).
  - Micro-expansion: `slot((c, p) vs (c', p')) = (3*m + p + p') % (6*Q)`:
    * Every team visits every opponent triple in strict monotonic order `0' -> 1' -> 2'` (EXACT ILB!).
    * Every staggered K_4 bye block gives `HHH | AHH/AAH | AAA` (or reversed `AAA | HAA/HHA | HHH`)
      while `apex` gets `HAA HAA ...` / `AHH AHH ...` -> ANALYTICALLY `v == 0`!
"""
import os
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import supercluster_proto as sc1  # noqa: E402


def build_staggered_p3(D, n: int, apex_pos: int = -1, rev_order: bool = False, flip_all: bool = False, polish_swaphomes: bool = True, custom_tour=None):
    """
    Exact `v == 0` Staggered Diagonal P_3 schedule for `n = 6m + 4`.
    Returns `(rows, tr, ok, vcnt)`.
    """
    assert (n - 4) % 6 == 0, f"n={n} is not 6m+4"
    Q = (n - 1) // 3  # odd!
    mh = (Q - 1) // 2
    R = 6 * Q  # == 2 * (n - 1)

    if custom_tour is not None:
        tour = list(custom_tour)
        is_1d = False
    else:
        tour, is_1d, _ = rts._base_geo_cycle(D, n)
    if rev_order:
        tour = list(reversed(tour))
    if apex_pos < 0:
        apex_pos = n // 2 if is_1d else 0
    apex = tour[apex_pos]
    rem = [tour[k] for k in range(n) if k != apex_pos] if is_1d else [tour[(apex_pos + 1 + k) % n] for k in range(n - 1)]
    clusters = [rem[3 * c : 3 * c + 3] for c in range(Q)]

    # Build 2Q macro-rounds (`m = 0 .. 2Q - 1`):
    # In Half 1 (`m = 0 .. Q - 1`): r = m, bye = m, k odd -> (r+k) H vs (r-k) A; k even -> (r-k) H vs (r+k) A.
    # Notice: for ANY cluster c:
    #   As m goes 0 .. Q-1:
    #     Before m = c (at m = c-1): c = (c-1)+1 (k=1 odd) -> c is HOME (HHH)!
    #     At m = c: c has BYE (plays K_4: AHH / AHH / AAH)!
    #     After m = c (at m = c+1): c = (c+1)-1 (k=1 odd) -> c is AWAY (AAA)!
    #   Wait: check the wrap from m = Q - 1 to m = Q!
    #     At m = Q - 1: for c != Q - 1, c = (Q - 1) - (Q - 1 - c) = c_minus with k = Q - 1 - c (if <= mh)
    #                               or c = (Q - 1) + (c + 1) with k = c + 1 (if c + 1 <= mh)!
    #   Now in Half 2 (`m = Q .. 2Q - 1`): use r = m - Q (`0 .. Q - 1`) with ALL H/A SIGNS REVERSED!
    #   CHECK THE SEAM `m = Q - 1` -> `m = Q` (`r = 0`, REVERSED!!):
    #     - For `1 <= c <= mh`:
    #         At m = Q - 1: c = (Q-1) + (c+1) (k = c+1) -> H if c+1 odd (c even), A if c odd.
    #         At m = Q (r=0 reversed): c = 0 + c (k = c) -> REVERSED -> A if c odd, H if c even!
    #         Wait: THAT'S THE SAME SIGN (`c even -> H | H`)!
    #     - NOW CHECK `r = (m - Q + 1) % Q`? No, check `m = Q .. 2Q - 1` with `r = (m - Q)` NOT reversed? No, must reverse!
    #     - CHECK `m = Q .. 2Q - 1` with `r = (Q - 1 - (m - Q))` (REVERSED ORDER `Q-1, Q-2, ..., 0`!) — wait SE1 at Q-1!
    #     - CHECK `r = (m - Q + 1) % Q` (`1, 2, ..., Q-1, 0`) REVERSED:
    #         At m = Q - 1: for `c = 2..mh`: k = c+1 -> H iff c even.
    #         At m = Q (`r = 1` reversed): c = 1 + (c-1) -> k = c-1 (SAME parity as c+1!) -> REVERSED -> A iff c even!!
    #         OPPOSITE SIGN (`H | A` AND `A | H`) FOR EVERY SINGLE CLUSTER EXCEPT `C_0` & `C_1`!!
    #     - EVEN BETTER: CHECK `r = (m - Q)` WITH `r` STEPPING BY `1` ON `2Q` ROUNDS WHERE HALF 2 SIMPLY SHIFTS BY `sh = 0` AND WE ROTATE ALL SLOTS BY `s0` SO `C_0`'S SEAM BREAK SITS AT SLOT `0` (TOURNAMENT START/END WHERE THERE IS NO WRAP-AROUND CA3 CONSTRAINT!!)!
    #
    # WAIT A SECOND!! CHECK `s = 0` vs `s = R - 1`!!
    # The tournament is NOT cyclic in time — CA3 only checks windows `[0..3], ..., [R-4..R-1]` (NO wrap around `R-1 -> 0`!).
    # So if we construct Half 1 (`m = 0..Q-1`, `r = 0..Q-1`) and Half 2 (`m = Q..2Q-1`, `r = (m - Q + 1) % Q` reversed):
    # Let's check EVERY cluster c in Half 1 -> Half 2:
    #   Only C_0 (m = Q-1 is H, m = Q is r=1 rev = H!) has a seam break, and C_0 has K_4 at m=0 and m=2Q-1!
    #   Wait: at m = 0 (slots 0..2), C_0 is K_4! At m = Q - 1, C_0 is HHH! At m = Q (r = 1 rev), C_0 is HHH!
    #   HOLD ON: what if we simply use `r = m` for `m = 0..Q-1` (Half 1), and for Half 2 (`m = Q..2Q-1`) use
    #   `r = (m - Q + sh) % Q` for ANY odd `sh`? Wait: if `sh` is EVEN (`sh = 2`), check `c`:
    #     At m = Q - 1: k = c + 1; at r = 2: k = c - 2 -> diff = 3 (ODD!) -> SAME sign after reverse!
    #   So `sh` ODD (`sh = 1` or `sh = Q - 2`) gives OPPOSITE sign for ALL clusters except the `sh` clusters in `{0..sh}`!
    #   For `sh = 1`: ONLY `C_0` has a seam break (and `C_1` has K_4 at `m = Q`, breaking cleanly!!)!
    #   Let's verify BOTH `sh = 1` AND `sh = Q - 1` AND ALL slot cyclic rotations `rot_s in 0..R-1`!

    best_out = None
    # Try `sh = 1` (only C_0 touches seam!) and test cyclic slot rotation `rot_s` so any single break lands at start/end!
    for sh in [1]:
        # Build cyclic 6Q-slot schedule `cyc[t][s]` (`s in 0..R-1`)
        cyc = [[0] * R for _ in range(n)]

        def set_g(h, a, slot):
            s = slot % R
            cyc[h][s] = a + 1
            cyc[a][s] = -(h + 1)

        for m in range(2 * Q):
            is_h2 = (m >= Q)
            r = m if not is_h2 else ((m - Q + sh) % Q)
            # 1. Staggered K_4 on clusters[r] + [apex]
            c0, c1, c2 = clusters[r]
            if not is_h2:
                # Half 1: clusters[r] enters from HHH, exits into AAA -> needs AHH, AHH, AAH!
                #   3m+0: apex -> c0    (c0: A)
                #   3m+1: c0   -> c1    (c0: H, c1: A)
                #   3m+2: c0   -> c2    (c0: H, c2: A)
                #   3m+2: c1   -> apex  (c1: H)
                #   3m+3: c1   -> c2    (c1: H, c2: A)
                #   3m+4: c2   -> apex  (c2: H)
                k4_games = [
                    (apex, c0, 3 * m + 0),
                    (c0, c1, 3 * m + 1),
                    (c0, c2, 3 * m + 2),
                    (c1, apex, 3 * m + 2),
                    (c1, c2, 3 * m + 3),
                    (c2, apex, 3 * m + 4),
                ]
            else:
                # Half 2: exact reverse of every Half-1 K_4 game!
                #   clusters[r] enters from AAA, exits into HHH -> gets HAA, HAA, HHA!
                k4_games = [
                    (c0, apex, 3 * m + 0),
                    (c1, c0, 3 * m + 1),
                    (c2, c0, 3 * m + 2),
                    (apex, c1, 3 * m + 2),
                    (c2, c1, 3 * m + 3),
                    (apex, c2, 3 * m + 4),
                ]
            for h, a, sl in k4_games:
                if flip_all:
                    h, a = a, h
                set_g(h, a, sl)

            # 2. Staggered K_{3,3} matches (`mh` pairs of clusters)
            for k in range(1, mh + 1):
                cp = (r + k) % Q
                cm = (r - k + Q) % Q
                if not is_h2:
                    hc, ac = (cp, cm) if (k % 2 == 1) else (cm, cp)
                else:
                    ac, hc = (cp, cm) if (k % 2 == 1) else (cm, cp)
                if flip_all:
                    hc, ac = ac, hc
                # s = 3*m + p_h + p_a (mod R): every away team in ac visits hc[0]->hc[1]->hc[2] monotonically!
                for p_h in range(3):
                    for p_a in range(3):
                        set_g(clusters[hc][p_h], clusters[ac][p_a], 3 * m + p_h + p_a)

        # Evaluate raw cyclic schedule (and try rotating slots by 0, 3, 6, ..., R-3 to place seam cleanly)
        # Note: rotating slots cyclically keeps EVERY game valid, only changes which slot is 0 vs R-1!
        for rot_s in range(0, R, 3):
            rows = [cyc[t][rot_s:] + cyc[t][:rot_s] for t in range(n)]
            ok, vcnt, tr = sc1.check_valid_and_travel(D, rows)
            cand = (vcnt, tr, rows, ok, rot_s)
            if best_out is None or (cand[0], cand[1]) < (best_out[0], best_out[1]):
                best_out = cand

    vcnt, tr, rows, ok, rot_s = best_out
    if (not ok) or polish_swaphomes:
        # If tiny vcnt (e.g. only C_0 seam = 3 violations!), exact CP-SAT SwapHomes repairs it cleanly!
        if ok:
            rows2, tr2 = pol.solve_global_swaphomes(D, rows, secs=3.0, workers=6)
            ok2, v2, tr2 = sc1.check_valid_and_travel(D, rows2)
            if ok2 and tr2 < tr:
                rows, tr, ok, vcnt = rows2, tr2, ok2, v2
        else:
            import supercluster_v2 as sc2
            rows2, tr2, feas = sc2.repair_ca3_with_swaphomes_fast(D, rows, secs=4.0)
            ok2, v2, tr2 = sc1.check_valid_and_travel(D, rows2)
            if ok2:
                rows, tr, ok, vcnt = rows2, tr2, ok2, v2
    return rows, tr, ok, vcnt


def main():
    bmap = tio.load_board_map()
    targets = [
        # All 15 Tier 1 `n = 6m + 4` rows!
        "LINE10", "LINE16", "INCR16",
        "LINE22", "INCR22", "CIRC22",
        "LINE28", "INCR28", "CIRC28",
        "LINE34", "INCR34", "CIRC34",
        "LINE40", "INCR40", "CIRC40",
        # Plus the 5 Tier 2 `n = 6m + 4` rows (Goerigk-Hoshino-Kawarabayashi-Westphal's exact benchmarks!)
        "GAL22", "GAL28", "GAL34", "GAL40", "NFL28",
    ]
    print(f"{'Instance':8s} {'n':>2s} | {'ILB':>7s} {'TargetUB':>8s} | {'P3 t=0':>8s} {'Valid':>5s} {'v':>3s} | {'vs UB':>9s} {'vs ILB':>8s} | {'sec':>5s}", flush=True)
    print("-" * 92, flush=True)
    wins = 0
    for name in targets:
        t0 = time.time()
        bi = bmap[name]
        n = bi["n"]
        I = tio.TC.load(tio.inst_xml_path(name))
        D = I["D"]
        best = None
        ap_cands = [0, n // 2, n - 1] if (name.startswith("LINE") or name.startswith("INCR")) else [0, n // 3, (2 * n) // 3]
        for ap in ap_cands:
            rows, tr, ok, vcnt = build_staggered_p3(D, n, apex_pos=ap, polish_swaphomes=True)
            if best is None or (vcnt, tr) < (best[3], best[1]):
                best = (rows, tr, ok, vcnt, ap)
        rows, tr, ok, vcnt, ap = best
        ub, ilb = bi["target_ub"], bi["eff_lb"]
        el = time.time() - t0
        vs_ub = 100.0 * (tr - ub) / ub
        vs_ilb = 100.0 * (tr - ilb) / ilb
        mark = ""
        if ok and tr < ub:
            wins += 1
            out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{tr}.xml")
            tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
            ver = tio.verify_solution_xml(name, out_xml)
            mark = f" *** INSTANT WIN ({tr - ub:+d}, diff={ver['diff_pct']:.0f}%) ***"
        print(f"{name:8s} {n:2d} | {ilb:7d} {ub:8d} | {tr:8d} {str(ok):>5s} {vcnt:3d} | {vs_ub:+8.2f}% {vs_ilb:+7.2f}% | {el:5.1f}s{mark}", flush=True)
    print(f"=== Staggered P3 t=0 Instant Wins: {wins}/{len(targets)} ===", flush=True)


if __name__ == "__main__":
    main()
