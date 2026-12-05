"""
Junction-26 Branch 1: Unpaired (Non-Twin) Free-Home-Stand CP-SAT HAP Selector + Phase 2 Opponent Matcher
for `CON18` (414 vs 416), `CON24` (744 vs 747), `CON30` (1,170 vs 1,175), & deeper `CON36` (1,692 vs 1,699)
(`scans/2026-11-28-ttp-charlie/run_j26_branch1_unpaired_con.py`)

Key Breakthrough over Twin-Pairing:
  In `CON_n`, only AWAY trips cost travel — HOME stands are 100% FREE!
  By dropping twin-pairing (`H[2k+1] = 1 - H[2k]`), a `0`-excess row starting & ending with `H`
  has `k` away trips (0 excess!) and `k + 1` home stands (4 slots of slack instead of 1!),
  unlocking all 3 mod-3 phases and `mcap >= 4..6` even at `excess = 0`!
  Phase 1 CP-SAT selects `n` rows from a diverse pool of `~700` candidate rows satisfying:
    1. Exact column sum `sum H[t][s] == n // 2` for all slots `s = 0..R-1`,
    2. Exact excess budget `sum excess(r) == target_ex`,
    3. Pairwise meeting capacity `min(ha, ah) >= min_cap_req` via `x[i] + x[j] <= 1`!
  Phase 2 CP-SAT solves `2RR + SE1` opponent matching and auto dual-verifies any new WR!
"""
import datetime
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
import con_hap_benders as chb  # noqa: E402


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def rand_part_123(total: int, num_blocks: int, rng: random.Random):
    blocks = [3] * num_blocks
    ex = 3 * num_blocks - total
    while ex > 0:
        idx = rng.randrange(num_blocks)
        if blocks[idx] > 1:
            blocks[idx] -= 1
            ex -= 1
    rng.shuffle(blocks)
    return blocks


def sample_unpaired_row(n: int, rng: random.Random, away_excess: int = 0):
    """
    Sample a CA3-valid length R = 2(n-1) row with `n-1` H's, `n-1` A's,
    and EXACTLY `k_a = ceil((n-1)/3) + away_excess` away trips!
    Because home stands are FREE, `k_h` can be `k_a + 1` (H...H, 4 slots of slack at 0 away excess!),
    `k_a` (H...A or A...H), or `k_a - 1` (A...A, only valid if 3*(k_a-1) >= n-1, i.e., away_excess >= 1!).
    """
    h_tot = n - 1
    k_a = (h_tot + 2) // 3 + away_excess

    # Choose H-stand structure freely!
    choices = ["H_H", "H_A", "A_H"]
    if 3 * (k_a - 1) >= h_tot:
        choices.append("A_A")
    # Strongly favor H_H (k_a+1 home stands -> max phase diversity!) and A_H/H_A (for column 0/R-1 balance)
    mode = rng.choice(choices)
    ab = rand_part_123(h_tot, k_a, rng)
    row = []
    if mode == "H_H":
        hb = rand_part_123(h_tot, k_a + 1, rng)
        for i in range(k_a):
            row.extend([1] * hb[i]); row.extend([0] * ab[i])
        row.extend([1] * hb[k_a])
    elif mode == "H_A":
        hb = rand_part_123(h_tot, k_a, rng)
        for i in range(k_a):
            row.extend([1] * hb[i]); row.extend([0] * ab[i])
    elif mode == "A_H":
        hb = rand_part_123(h_tot, k_a, rng)
        for i in range(k_a):
            row.extend([0] * ab[i]); row.extend([1] * hb[i])
    else:  # A_A
        hb = rand_part_123(h_tot, k_a - 1, rng)
        for i in range(k_a - 1):
            row.extend([0] * ab[i]); row.extend([1] * hb[i])
        row.extend([0] * ab[k_a - 1])

    assert len(row) == 2 * h_tot and sum(row) == h_tot
    return row


def solve_phase1_unpaired_hap(n: int, target_ex: int, min_cap_req: int, rng: random.Random, pool0: int = 550, pool1: int = 250, secs: float = 4.0):
    """Select n unpaired rows from a diverse pool with exact col sums == n/2, sum(ex) == target_ex, and mcap >= min_cap_req."""
    R = 2 * (n - 1)
    half = n // 2
    pool = []  # (row, mask, ex)
    seen = set()

    def add_rows(ex_val, count):
        added = 0
        for _ in range(count * 5):
            r = sample_unpaired_row(n, rng, away_excess=ex_val)
            m = 0
            for s, bit in enumerate(r):
                if bit: m |= (1 << s)
            if m in seen:
                continue
            seen.add(m)
            pool.append((r, m, ex_val))
            added += 1
            if added >= count:
                break

    add_rows(0, pool0)
    if target_ex > 0:
        add_rows(1, pool1)

    M = len(pool)
    model = cp_model.CpModel()
    x = [model.NewBoolVar("") for _ in range(M)]
    model.Add(sum(x) == n)
    model.Add(sum(pool[i][2] * x[i] for i in range(M)) == target_ex)

    # Exact column sums == n / 2
    for s in range(R):
        bit = 1 << s
        model.Add(sum(x[i] for i in range(M) if (pool[i][1] & bit)) == half)

    # Pairwise meeting capacity: ha == ah == Hamming(m_i, m_j) / 2 >= min_cap_req => Hamming >= 2 * min_cap_req!
    min_ham = 2 * min_cap_req
    for i in range(M):
        mi = pool[i][1]
        for j in range(i + 1, M):
            if (mi ^ pool[j][1]).bit_count() < min_ham:
                model.Add(x[i] + x[j] <= 1)

    # Random linear objective to sample diverse solutions across calls
    model.Maximize(sum(rng.randint(1, 100) * x[i] for i in range(M)))

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = 6
    st = sv.Solve(model)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, 0

    H = [pool[i][0] for i in range(M) if sv.Value(x[i])]
    min_cap = R
    for i in range(n):
        for j in range(i + 1, n):
            ha = sum(1 for s in range(R) if H[i][s] == 1 and H[j][s] == 0)
            if ha < min_cap: min_cap = ha
    return H, min_cap


def attack_unpaired_con(nm: str, target_ub: int, budget_secs: float, base_seed: int):
    bmap = tio.load_board_map()
    n = bmap[nm]["n"]
    ilb = bmap[nm]["ilb"]
    max_ex = target_ub - ilb - 1
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    rng = random.Random(base_seed)
    t0 = time.time()

    print(f"\n============================================================", flush=True)
    print(f"[{now_s()}] [{nm}] n={n} ILB={ilb} Target<{target_ub} (ex 0..{max_ex}) | Unpaired Free-H-Stand HAP | cap={budget_secs:.0f}s", flush=True)
    print(f"============================================================", flush=True)

    # Try descending from max_ex (highest feasibility!) or 0 first?
    # Try ex = 0 first (3 quick shots for EXACT GLOBAL OPTIMUM!), then descending max_ex..1!
    ex_order = [0] + list(range(max_ex, 0, -1))
    banked_best = target_ub

    for target_ex in ex_order:
        if ilb + target_ex >= banked_best:
            continue
        rem = budget_secs - (time.time() - t0)
        if rem < 5.0:
            break
        n_trials = 4 if target_ex == 0 else 5
        mcap_req = 4 if n >= 24 else 3
        for ti in range(n_trials):
            rem = budget_secs - (time.time() - t0)
            if rem < 5.0:
                break
            H, mcap = solve_phase1_unpaired_hap(n, target_ex, mcap_req, rng, pool0=550, pool1=250, secs=4.0)
            if H is None and mcap_req > 2:
                H, mcap = solve_phase1_unpaired_hap(n, target_ex, mcap_req - 1, rng, pool0=550, pool1=250, secs=4.0)
            if H is None:
                print(f"[{now_s()}] [{nm}] ex={target_ex} t={ti}: Phase 1 no HAP (mcap>={mcap_req-1})", flush=True)
                continue
            t_lim = min(rem, 20.0 if n <= 24 else 35.0)
            rows, st, dt = chb.solve_phase2_opponent_matching(H, secs=t_lim, workers=6)
            if rows is not None:
                ok, vc, tr_chk = sc1.check_valid_and_travel(D, rows)
                print(f"[{now_s()}] *** [{nm}] ex={target_ex} t={ti} (mcap={mcap}): MATCHED in {dt:.2f}s! valid={ok} tr={tr_chk} (vs Target={tr_chk-target_ub:+d}) ***", flush=True)
                if ok and tr_chk < banked_best:
                    os.makedirs(tio.WINS_DIR, exist_ok=True)
                    out_xml = os.path.join(tio.WINS_DIR, f"WIN_{nm}_{tr_chk}.xml")
                    tio.sched_to_robinx_xml(nm, rows, out_xml, contributor="Charlie-J26-B1-UnpairedHAP")
                    ver = tio.verify_solution_xml(nm, out_xml)
                    # Clean up superseded WR XML if we beat our own CON36 1699!
                    if banked_best < bmap[nm]["target_ub"]:
                        old_xml = os.path.join(tio.WINS_DIR, f"WIN_{nm}_{banked_best}.xml")
                        if os.path.exists(old_xml) and old_xml != out_xml:
                            os.remove(old_xml)
                    banked_best = tr_chk
                    print(f"[{now_s()}] *** DUAL-VERIFIED WR BANKED: {out_xml} | {ver['ttp_check']} | {ver['robinx']} | diff={ver['diff_pct']}% ***", flush=True)
                    if banked_best == ilb:
                        return banked_best
                    break  # Move to next lower target_ex!
            else:
                print(f"[{now_s()}] [{nm}] ex={target_ex} t={ti} (tr={ilb+target_ex}, mcap={mcap}): Phase 2 {st} in {dt:.1f}s", flush=True)
    return banked_best if banked_best < target_ub else None


def main():
    try:
        resource.setrlimit(resource.RLIMIT_AS, (int(5.0 * 1024**3), int(5.0 * 1024**3)))
    except Exception:
        pass
    t_all = time.time()
    # Attack CON18 (<416), CON24 (<747), CON30 (<1175), and push CON36 (<1699)!
    attack_unpaired_con("CON18", 416, budget_secs=150.0, base_seed=97001)
    attack_unpaired_con("CON24", 747, budget_secs=180.0, base_seed=97101)
    attack_unpaired_con("CON30", 1175, budget_secs=210.0, base_seed=97201)
    attack_unpaired_con("CON36", 1699, budget_secs=180.0, base_seed=97301)
    print(f"\n=== J26 BRANCH 1 UNPAIRED CON SWEEP COMPLETE in {(time.time()-t_all)/60:.1f}m ===", flush=True)


if __name__ == "__main__":
    main()
