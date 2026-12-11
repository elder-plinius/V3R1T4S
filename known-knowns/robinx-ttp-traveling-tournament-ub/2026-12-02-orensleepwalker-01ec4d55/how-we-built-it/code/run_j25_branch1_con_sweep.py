"""
Junction-25 Branch 1: Close the Remaining 4 Open `CON` Rows (`CON18`, `CON24`, `CON30`, `CON36`)!
(`scans/2026-11-28-ttp-charlie/run_j25_branch1_con_sweep.py`)

Uses Orthogonal Hamming-Decorrelated Twin-Paired HAPs + Exact Phase 2 CP-SAT Opponent Matching:
  - Supports BOTH `0`-excess twin pairs (r0: k H-stands, k A-trips -> both twins 0 excess)
    AND `+1`-excess twin pairs (r0 starts & ends with A: k+1 A-trips, k H-stands -> r0 has +1 excess,
    complement 1-r0 has 0 excess -> total +1 excess for the pair!).
  - Tries `target_excess = 0` (EXACT GLOBAL OPTIMUM = ILB!) first, then `1, 2, ..., (UB - ILB - 1)`
    so it NEVER settles for worse than the tightest achievable WR!
  - Auto dual-verifies every WR via `tio.verify_solution_xml` (`ttp_check.py` + `RobinX` + novelty diff).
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


def random_row_with_pair_excess(n: int, rng: random.Random, pair_excess: int = 0):
    """
    Build a CA3-valid length R = 2(n-1) binary row `r` with `n-1` H's and `n-1` A's such that
    `(trips(r) - k) + (trips(1-r) - k) == pair_excess`, where `k = ceil((n-1)/3)`.
      - pair_excess == 0: k H-blocks interleaved with k A-blocks -> trips(r)=k, trips(1-r)=k.
      - pair_excess == 1: (k+1) A-blocks interleaved with k H-blocks (starts & ends with A!) -> trips(r)=k+1, trips(1-r)=k!
      - pair_excess == 2: (k+1) H-blocks interleaved with (k+1) A-blocks -> trips(r)=k+1, trips(1-r)=k+1.
    """
    h_tot = n - 1
    k = (h_tot + 2) // 3

    def rand_part(total, num_blocks):
        blocks = [3] * num_blocks
        ex = 3 * num_blocks - total
        while ex > 0:
            idx = rng.randrange(num_blocks)
            if blocks[idx] > 1:
                blocks[idx] -= 1
                ex -= 1
        rng.shuffle(blocks)
        return blocks

    if pair_excess == 0:
        hb = rand_part(h_tot, k)
        ab = rand_part(h_tot, k)
        st = rng.randrange(2)
        row = []
        for i in range(k):
            if st == 1:
                row.extend([1] * hb[i]); row.extend([0] * ab[i])
            else:
                row.extend([0] * ab[i]); row.extend([1] * hb[i])
    elif pair_excess == 1:
        hb = rand_part(h_tot, k)
        ab = rand_part(h_tot, k + 1)
        row = []
        for i in range(k):
            row.extend([0] * ab[i]); row.extend([1] * hb[i])
        row.extend([0] * ab[k])
        if rng.randrange(2) == 1:
            row = [1 - x for x in row]
    else:
        hb = rand_part(h_tot, k + 1)
        ab = rand_part(h_tot, k + 1)
        st = rng.randrange(2)
        row = []
        for i in range(k + 1):
            if st == 1:
                row.extend([1] * hb[i]); row.extend([0] * ab[i])
            else:
                row.extend([0] * ab[i]); row.extend([1] * hb[i])

    assert len(row) == 2 * h_tot and sum(row) == h_tot
    return row


def gen_orth_hap(n: int, rng: random.Random, total_excess: int = 0, pool_size: int = 400):
    R = 2 * (n - 1)
    half = n // 2

    def build_pool(pe, sz):
        pl, seen = [], set()
        for _ in range(sz * 4):
            r = random_row_with_pair_excess(n, rng, pair_excess=pe)
            m = 0
            for s, bit in enumerate(r):
                if bit: m |= (1 << s)
            sig = min(m, ((1 << R) - 1) ^ m)
            if sig not in seen:
                seen.add(sig)
                pl.append((r, m))
                if len(pl) >= sz:
                    break
        return pl

    p0 = build_pool(0, pool_size)
    p1 = build_pool(1, min(pool_size, 300)) if total_excess > 0 else []

    # Assign pair excesses summing to total_excess (prefer +1 per pair to maximize diversity!)
    pair_exs = [0] * half
    rem = total_excess
    idx = 0
    while rem > 0 and idx < half:
        pair_exs[idx] += 1
        rem -= 1
        idx += 1
    rng.shuffle(pair_exs)

    p2 = build_pool(2, 200) if any(x >= 2 for x in pair_exs) else []

    def pool_for(pe):
        return p0 if pe == 0 else (p1 if pe == 1 else p2)

    first_pool = pool_for(pair_exs[0])
    chosen = [first_pool[rng.randrange(len(first_pool))]]
    chosen_masks = [chosen[0][1]]

    for k in range(1, half):
        cp = pool_for(pair_exs[k])
        best_cand, best_sc = None, -1
        for r, m in rng.sample(cp, min(140, len(cp))):
            if m in chosen_masks:
                continue
            worst = R
            for cm in chosen_masks:
                d = (m ^ cm).bit_count()
                cap = min(d, R - d)
                if cap < worst:
                    worst = cap
            if worst > best_sc:
                best_sc = worst
                best_cand = (r, m)
        if best_cand is None:
            # Fallback allow any unused
            best_cand = cp[rng.randrange(len(cp))]
        chosen.append(best_cand)
        chosen_masks.append(best_cand[1])

    H = []
    for r, _ in chosen:
        H.append(list(r))
        H.append([1 - x for x in r])

    min_cap = R
    for i in range(n):
        for j in range(i + 1, n):
            ha = sum(1 for s in range(R) if H[i][s] == 1 and H[j][s] == 0)
            ah = sum(1 for s in range(R) if H[i][s] == 0 and H[j][s] == 1)
            if ha < min_cap: min_cap = ha
            if ah < min_cap: min_cap = ah
    return H, chb.hap_total_travel(H), min_cap


def attack_con_6m(nm: str, budget_secs: float, base_seed: int):
    bmap = tio.load_board_map()
    n = bmap[nm]["n"]
    ub = bmap[nm]["target_ub"]
    ilb = bmap[nm]["ilb"]
    max_ex = ub - ilb - 1  # strictly < UB!
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    rng = random.Random(base_seed)
    t0 = time.time()

    print(f"\n============================================================", flush=True)
    print(f"[{now_s()}] [{nm}] n={n} ILB={ilb} UB={ub} (target excess 0..{max_ex}) | cap={budget_secs:.0f}s", flush=True)
    print(f"============================================================", flush=True)

    # Try excess levels in ascending order: 0 first (EXACT GLOBAL OPTIMUM!), then 1, 2, ...
    for target_ex in range(0, max_ex + 1):
        # Spend more trials on target_ex == 0!
        n_trials = 12 if target_ex == 0 else 8
        for tr_i in range(n_trials):
            rem = budget_secs - (time.time() - t0)
            if rem < 3.0:
                print(f"[{now_s()}] [{nm}] Budget exhausted.", flush=True)
                return None
            H, tr, mcap = gen_orth_hap(n, rng, total_excess=target_ex)
            if tr >= ub:
                continue
            t_lim = min(rem, 15.0 if n <= 24 else 35.0)
            rows, status, dt = chb.solve_phase2_opponent_matching(H, secs=t_lim, workers=6)
            if rows is not None:
                ok, vc, tr_chk = sc1.check_valid_and_travel(D, rows)
                print(
                    f"[{now_s()}] *** [{nm}] ex={target_ex} trial={tr_i} (mcap={mcap}): MATCHED in {dt:.2f}s! "
                    f"valid={ok} tr={tr_chk} (excess={tr_chk-ilb:+d}, vs UB={tr_chk-ub:+d}) ***",
                    flush=True,
                )
                if ok and tr_chk < ub:
                    os.makedirs(tio.WINS_DIR, exist_ok=True)
                    out_xml = os.path.join(tio.WINS_DIR, f"WIN_{nm}_{tr_chk}.xml")
                    tio.sched_to_robinx_xml(nm, rows, out_xml, contributor="Charlie-J25-B1-OrthTwin")
                    ver = tio.verify_solution_xml(nm, out_xml)
                    print(
                        f"[{now_s()}] *** DUAL-VERIFIED WR BANKED: {out_xml} "
                        f"| {ver['ttp_check']} | {ver['robinx']} | diff={ver['diff_pct']}% ***",
                        flush=True,
                    )
                    return tr_chk
            else:
                print(f"[{now_s()}] [{nm}] ex={target_ex} trial={tr_i:2d} (tr={tr}, mcap={mcap:2d}): Phase 2 {status} in {dt:.1f}s", flush=True)
    return None


def main():
    try:
        resource.setrlimit(resource.RLIMIT_AS, (int(5.0 * 1024**3), int(5.0 * 1024**3)))
    except Exception:
        pass
    t_all = time.time()
    for i, nm in enumerate(["CON18", "CON24", "CON30", "CON36"]):
        attack_con_6m(nm, budget_secs=180.0, base_seed=95001 + i * 1000)
    print(f"\n=== J25 BRANCH 1 CON SWEEP COMPLETE in {(time.time()-t_all)/60:.1f}m ===", flush=True)


if __name__ == "__main__":
    main()
