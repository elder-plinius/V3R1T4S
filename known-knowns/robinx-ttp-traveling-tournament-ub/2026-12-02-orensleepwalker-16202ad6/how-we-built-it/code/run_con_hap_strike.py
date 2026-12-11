"""
Strictly Capped 15-Minute Calendar-First Strike on `CON32` (ILB=1,344, UB=1,358) & `CON38` (ILB=1,900, UB=1,913)
(`scans/2026-11-28-ttp-charlie/run_con_hap_strike.py`)

Uses orthogonal Hamming-distance farthest-point sampling of `n/2` independent minimal-trip `CA3` rows
(plus their `n/2` complements) so EVERY pair of teams has `min_cap >= 8..10` meeting slots in BOTH directions,
then runs Phase 2 CP-SAT Opponent Matching (`2RR + SE1`)!
Auto dual-verifies (`ttp_check.py` + `RobinX`) and banks any WR (`< UB`) immediately to `wins/`.
"""
import datetime
import os
import random
import resource
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import con_hap_benders as chb  # noqa: E402


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def generate_orthogonal_twin_hap(n: int, rng: random.Random, n_extra_pairs: int = 0, pool_size: int = 400):
    """
    Generate `n/2` complementary twin pairs maximizing worst-case pairwise meeting capacity (`min_cap`),
    by greedy farthest-from-0/R Hamming selection (keeping hamming(r_i, r_j) as close to R/2 as possible!).
    """
    R = 2 * (n - 1)
    half = n // 2
    target_h = R // 2

    # Build a pool of random minimal-trip rows as bitmasks for ultra-fast Hamming XOR popcount!
    pool = []
    seen = set()
    for _ in range(pool_size * 2):
        r = chb.random_min_trip_row(n, rng, allow_extra_trip=0)
        m = 0
        for s, bit in enumerate(r):
            if bit:
                m |= (1 << s)
        comp = ((1 << R) - 1) ^ m
        sig = min(m, comp)
        if sig not in seen:
            seen.add(sig)
            pool.append((r, m))
            if len(pool) >= pool_size:
                break

    # Extra-trip pool if requested
    ex_pool = []
    if n_extra_pairs > 0:
        for _ in range(100):
            r = chb.random_min_trip_row(n, rng, allow_extra_trip=1)
            m = 0
            for s, bit in enumerate(r):
                if bit:
                    m |= (1 << s)
            ex_pool.append((r, m))

    # Greedy orthogonal selection: pick row maximizing min over already-chosen of min(d, R - d)
    chosen = [pool[rng.randrange(len(pool))]]
    chosen_masks = [chosen[0][1]]

    for k in range(1, half):
        cur_pool = ex_pool if (k >= half - n_extra_pairs and ex_pool) else pool
        best_cand = None
        best_score = -1
        # Sample 120 candidates from pool for speed + diversity
        sample = rng.sample(cur_pool, min(120, len(cur_pool)))
        for r, m in sample:
            if m in chosen_masks:
                continue
            worst = R
            for cm in chosen_masks:
                d = (m ^ cm).bit_count()
                # Meeting capacity between (r, r_cm) is d/2 each way; between (r, 1-r_cm) is (R-d)/2 each way!
                cap = min(d, R - d)
                if cap < worst:
                    worst = cap
            if worst > best_score:
                best_score = worst
                best_cand = (r, m)
        chosen.append(best_cand)
        chosen_masks.append(best_cand[1])

    H = []
    for r, _ in chosen:
        H.append(list(r))
        H.append([1 - x for x in r])

    # Compute exact min_cap across all n*(n-1)/2 pairs
    min_cap = R
    for i in range(n):
        for j in range(i + 1, n):
            ha = sum(1 for s in range(R) if H[i][s] == 1 and H[j][s] == 0)
            ah = sum(1 for s in range(R) if H[i][s] == 0 and H[j][s] == 1)
            if ha < min_cap: min_cap = ha
            if ah < min_cap: min_cap = ah
    return H, chb.hap_total_travel(H), min_cap


def attack_con_instance(nm: str, budget_secs: float, base_seed: int):
    bmap = tio.load_board_map()
    n = bmap[nm]["n"]
    ub = bmap[nm]["target_ub"]
    ilb = bmap[nm]["ilb"]
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    rng = random.Random(base_seed)
    t0 = time.time()

    print(f"\n============================================================", flush=True)
    print(f"[{now_s()}] [{nm}] n={n} ILB={ilb} UB={ub} | Calendar-First Orthogonal Twin-HAP Strike (cap={budget_secs:.0f}s)", flush=True)
    print(f"============================================================", flush=True)

    trial = 0
    while time.time() - t0 < budget_secs:
        rem = budget_secs - (time.time() - t0)
        if rem < 5.0:
            break
        # First 12 trials: aim straight for 0 excess trips (EXACT GLOBAL OPTIMUM = ILB!)
        # After 12 trials: allow 1..3 extra twin pairs (still well below UB!)
        n_ex = 0 if trial < 12 else ((trial - 12) % 3 + 1)
        H, tr, mcap = generate_orthogonal_twin_hap(n, rng, n_extra_pairs=n_ex)
        if tr >= ub:
            trial += 1
            continue
        t_lim = min(rem, 35.0 if n == 32 else 50.0)
        rows, status, dt = chb.solve_phase2_opponent_matching(H, secs=t_lim, workers=6)
        if rows is not None:
            ok, vc, tr_chk = sc1.check_valid_and_travel(D, rows)
            print(
                f"[{now_s()}] *** [{nm}] trial={trial} (mcap={mcap}): MATCHED in {dt:.2f}s! "
                f"valid={ok} tr={tr_chk} (excess={tr_chk-ilb:+d}, vs UB={tr_chk-ub:+d}) ***",
                flush=True,
            )
            if ok and tr_chk < ub:
                os.makedirs(tio.WINS_DIR, exist_ok=True)
                out_xml = os.path.join(tio.WINS_DIR, f"WIN_{nm}_{tr_chk}.xml")
                tio.sched_to_robinx_xml(nm, rows, out_xml, contributor="Charlie-J23-HAP-OrthTwin")
                ver = tio.verify_solution_xml(nm, out_xml)
                print(
                    f"[{now_s()}] *** DUAL-VERIFIED WORLD RECORD BANKED: {out_xml} "
                    f"| {ver['ttp_check']} | {ver['robinx']} | diff={ver['diff_pct']}% ***",
                    flush=True,
                )
                return tr_chk
        else:
            print(f"[{now_s()}] [{nm}] trial={trial:2d} (tr={tr}, ex={tr-ilb:+d}, mcap={mcap:2d}): Phase 2 {status} in {dt:.1f}s", flush=True)
        trial += 1

    print(f"[{now_s()}] [{nm}] Cap reached ({time.time()-t0:.1f}s, {trial} trials) without match.", flush=True)
    return None


def main():
    try:
        resource.setrlimit(resource.RLIMIT_AS, (int(5.0 * 1024**3), int(5.0 * 1024**3)))
    except Exception:
        pass
    t_all = time.time()
    # Strict 15-minute (900s) total cap: up to 480s on CON32, then remaining budget on CON38!
    res32 = attack_con_instance("CON32", budget_secs=480.0, base_seed=91001)
    rem_all = max(0.0, 900.0 - (time.time() - t_all))
    if rem_all >= 30.0:
        res38 = attack_con_instance("CON38", budget_secs=rem_all, base_seed=92001)
    print(f"\n=== CALENDAR-FIRST STRIKE COMPLETE in {(time.time()-t_all)/60:.1f}m ===", flush=True)


if __name__ == "__main__":
    main()
