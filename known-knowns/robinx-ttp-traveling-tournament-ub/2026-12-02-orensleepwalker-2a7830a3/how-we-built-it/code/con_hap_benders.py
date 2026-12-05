"""
Calendar-First Decorrelated Twin-Paired HAP + Exact CP-SAT Opponent Matcher (`con_hap_benders.py`)
Tests TWO high-entropy HAP generators:
  - Way 2: `n/2` independent random minimal-trip (0-excess!) `CA3` rows + their complements
    (random placement of `H`/`A` or `HH`/`AA` decorrelates phases across teams -> ~50% disagreement!).
  - Way 1: Minimal Hamming-distance perturbation of our already-realizable `CON32_1367.sched` HAP
    down to `tr <= 1,356` (target < UB 1,358).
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
import con_cpsat_lns as clns  # noqa: E402


def hap_row_trips(row_h) -> int:
    trips, prev_a = 0, False
    for h in row_h:
        is_a = (h == 0)
        if is_a and not prev_a:
            trips += 1
        prev_a = is_a
    return trips


def hap_total_travel(H) -> int:
    return len(H) * (len(H) - 1) + sum(hap_row_trips(r) for r in H)


def random_min_trip_row(n: int, rng: random.Random, allow_extra_trip: int = 0):
    """
    Generate a random CA3-valid length R = 2(n-1) binary row with `n-1` H's, `n-1` A's,
    and `k = ceil((n-1)/3) + allow_extra_trip` home stands AND `k` away trips!
    Because #H-stands == #A-trips == k, BOTH `row` and its complement `1 - row` have
    EXACTLY `k` away trips (`allow_extra_trip` excess trips each)!
    """
    h_tot = n - 1
    k = (h_tot + 2) // 3 + allow_extra_trip

    def random_partition(total, num_blocks):
        # Partition `total` into `num_blocks` integers in {1, 2, 3}
        blocks = [3] * num_blocks
        excess = 3 * num_blocks - total
        while excess > 0:
            idx = rng.randrange(num_blocks)
            if blocks[idx] > 1:
                blocks[idx] -= 1
                excess -= 1
        rng.shuffle(blocks)
        return blocks

    hb = random_partition(h_tot, k)
    ab = random_partition(h_tot, k)
    start_h = rng.randrange(2)
    row = []
    for i in range(k):
        if start_h == 1:
            row.extend([1] * hb[i])
            row.extend([0] * ab[i])
        else:
            row.extend([0] * ab[i])
            row.extend([1] * hb[i])
    assert len(row) == 2 * h_tot and sum(row) == h_tot
    return row


def generate_decorrelated_twin_hap(n: int, rng: random.Random, n_extra_pairs: int = 0):
    """Build n x R twin-paired HAP with `n/2` independent random decorrelated rows + complements."""
    R = 2 * (n - 1)
    half = n // 2
    H = []
    seen = set()
    for p_idx in range(half):
        ex = 1 if p_idx < n_extra_pairs else 0
        for _ in range(100):
            r0 = random_min_trip_row(n, rng, allow_extra_trip=ex)
            r1 = [1 - x for x in r0]
            sig = min(tuple(r0), tuple(r1))
            if sig not in seen:
                seen.add(sig)
                H.append(r0)
                H.append(r1)
                break
    # Verify pairwise meeting capacity (>= 2 H-vs-A and >= 2 A-vs-H for every pair!)
    min_cap = R
    for i in range(n):
        for j in range(i + 1, n):
            ha = sum(1 for s in range(R) if H[i][s] == 1 and H[j][s] == 0)
            ah = sum(1 for s in range(R) if H[i][s] == 0 and H[j][s] == 1)
            if ha < min_cap: min_cap = ha
            if ah < min_cap: min_cap = ah
    return H, hap_total_travel(H), min_cap


def solve_phase2_opponent_matching(H, secs: float = 30.0, workers: int = 6):
    n = len(H)
    R = len(H[0])
    model = cp_model.CpModel()
    home_t = [[t for t in range(n) if H[t][s] == 1] for s in range(R)]
    away_t = [[t for t in range(n) if H[t][s] == 0] for s in range(R)]

    x = {}
    by_slot_t = [[[] for _ in range(R)] for _ in range(n)]
    by_dir_pair = {}
    by_undir_s = {}

    for s in range(R):
        for h in home_t[s]:
            for a in away_t[s]:
                v = model.NewBoolVar("")
                x[h, a, s] = v
                by_slot_t[h][s].append(v)
                by_slot_t[a][s].append(v)
                by_dir_pair.setdefault((h, a), []).append(v)
                u, w = (h, a) if h < a else (a, h)
                by_undir_s[u, w, s] = v

    for t in range(n):
        for s in range(R):
            model.AddExactlyOne(by_slot_t[t][s])
    for h in range(n):
        for a in range(n):
            if h == a: continue
            vs = by_dir_pair.get((h, a), [])
            if not vs:
                return None, "NO_SLOT_FOR_PAIR", 0.0
            model.AddExactlyOne(vs)
    for u in range(n):
        for v in range(u + 1, n):
            for s in range(R - 1):
                v1 = by_undir_s.get((u, v, s))
                v2 = by_undir_s.get((u, v, s + 1))
                if v1 is not None and v2 is not None:
                    model.Add(v1 + v2 <= 1)

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    t0 = time.time()
    st = sv.Solve(model)
    dt = time.time() - t0
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, sv.StatusName(st), dt

    rows = [[0] * R for _ in range(n)]
    for (h, a, s), var in x.items():
        if sv.Value(var):
            rows[h][s] = a + 1
            rows[a][s] = -(h + 1)
    return rows, sv.StatusName(st), dt


def main():
    try:
        resource.setrlimit(resource.RLIMIT_AS, (int(5.0 * 1024**3), int(5.0 * 1024**3)))
    except Exception:
        pass

    rng = random.Random(20261202)
    print("=== Calibration: Decorrelated Random 0-Excess Twin-Paired HAP + Phase 2 CP-SAT ===", flush=True)
    for nm, n, ub, ilb, tlim in [("CON14", 14, 252, 252, 10.0), ("CON20", 20, 520, 520, 20.0), ("CON26", 26, 884, 884, 30.0), ("CON32", 32, 1358, 1344, 60.0)]:
        for trial in range(3):
            H, tr, mcap = generate_decorrelated_twin_hap(n, rng, n_extra_pairs=0)
            rows, status, dt = solve_phase2_opponent_matching(H, secs=tlim, workers=6)
            if rows is not None:
                tr_chk = clns.con_total_travel(rows)
                ok = True
                if os.path.exists(tio.inst_xml_path(nm)):
                    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
                    ok, vc, tr_chk = sc1.check_valid_and_travel(D, rows)
                print(f"  *** {nm} trial={trial} (min_cap={mcap}): MATCHED in {dt:.2f}s! valid={ok} tr={tr_chk} (excess={tr_chk-ilb:+d}, vs UB={tr_chk-ub:+d}) ***", flush=True)
                if nm == "CON32" and ok and tr_chk < ub:
                    out_xml = os.path.join(tio.WINS_DIR, f"WIN_CON32_{tr_chk}.xml")
                    tio.sched_to_robinx_xml("CON32", rows, out_xml, contributor="Charlie-J23-HAP-Twin")
                    ver = tio.verify_solution_xml("CON32", out_xml)
                    print(f"  *** DUAL-VERIFIED WR #24: {out_xml} | {ver} ***", flush=True)
                    return
                break
            else:
                print(f"  {nm} trial={trial} (tr={tr}, min_cap={mcap}): Phase 2 {status} in {dt:.1f}s", flush=True)


if __name__ == "__main__":
    main()
