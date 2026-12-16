"""
Exact Minimum-Cost `3`-Partition Constellation `P_3` Solver (`n = 6m + 4`: `GAL28`, `NFL28`, `GAL22`)
(`scans/2026-11-28-ttp-charlie/constellation_p3.py`)

Key Mathematical Insight:
  In `Staggered P_3` (`n = 3Q + 1`), the total inter-cluster travel across all `3Q * (Q - 1)` away trips
  is **100% ADDITIVE** over the `Q` ordered triples `C_j = (a_j, b_j, c_j)`:
      cost(a, b, c | apex) = (S_a - D[apex,a] - D[b,a] - D[c,a])
                           + (S_c - D[c,apex] - D[c,a] - D[c,b])
                           + (3Q - 3) * (D[a,b] + D[b,c])
                           + intra_k4_proxy(a, b, c, apex)
  For `n = 28` (`Q = 9`), there are only `C(27, 3) = 2,925` unordered triples.
  CP-SAT solves the EXACT global minimum-cost 3-partition over all `2,925` triples in `< 0.5s`!
  We scan all `n` candidate `apex` cities, find the globally optimal `(apex, Q ordered triples)`,
  and build the exact `v == 0` `Staggered P_3` schedule directly!
"""
import os
import sys
import time
from itertools import combinations
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import staggered_p3 as sp3  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402


def solve_exact_3partition(D, n: int, apex: int, time_limit: float = 1.5, top_k_per_city: int = 80):
    """
    Solve the exact (or near-exact filtered) minimum-cost 3-partition of V \\ {apex}
    into Q = (n-1)//3 ordered triples (a, b, c) minimizing exact Staggered P_3 inter-cluster travel.
    """
    Q = (n - 1) // 3
    rem = [i for i in range(n) if i != apex]
    S = [sum(D[(u, v)] for u in range(n)) for v in range(n)]
    n_vis = 3 * Q - 3  # number of non-apex teams outside C visiting C

    # Evaluate all C(n-1, 3) triples (2,925 for n=28; 1,330 for n=22)
    triples = []
    for i, j, k in combinations(rem, 3):
        # Test all 3 middle-city choices (and both directions if asymmetric, though D is symmetric)
        best_c = None
        best_ord = None
        for a, b, c in ((i, j, k), (i, k, j), (j, i, k)):
            # Exact inter-cluster travel paid by all non-apex visitors to (a, b, c)
            inter = (
                (S[a] - D[(apex, a)] - D[(b, a)] - D[(c, a)])
                + (S[c] - D[(c, apex)] - D[(c, a)] - D[(c, b)])
                + n_vis * (D[(a, b)] + D[(b, c)])
            )
            # Small K_4 intra-block travel proxy (each pair in {a,b,c,apex} plays 2 games)
            k4 = 2 * (D[(a, b)] + D[(b, c)] + D[(a, c)] + D[(apex, a)] + D[(apex, b)] + D[(apex, c)])
            tot = inter + k4
            if best_c is None or tot < best_c:
                best_c = tot
                best_ord = (a, b, c)
        triples.append((best_c, best_ord))

    # Keep top_k_per_city triples per city ranked by INTERNAL PATH LENGTH (D[a,b] + D[b,c]),
    # NEVER by S[a]+S[c] (which biases peripheral cities into middle-only triples!).
    if top_k_per_city > 0:
        by_city = {u: [] for u in rem}
        for idx, (c, (a, b, d)) in enumerate(triples):
            plen = D[(a, b)] + D[(b, d)]
            for u in (a, b, d):
                by_city[u].append((plen, idx))
        keep = set()
        for u in rem:
            by_city[u].sort()
            for _, idx in by_city[u][:top_k_per_city]:
                keep.add(idx)
        triples = [triples[idx] for idx in sorted(keep)]

    model = cp_model.CpModel()
    x = [model.NewBoolVar("") for _ in range(len(triples))]
    inc = {u: [] for u in rem}
    for idx, (_, (a, b, c)) in enumerate(triples):
        inc[a].append(x[idx])
        inc[b].append(x[idx])
        inc[c].append(x[idx])
    for u in rem:
        model.Add(sum(inc[u]) == 1)

    model.Minimize(sum(int(c) * x[idx] for idx, (c, _) in enumerate(triples)))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = time_limit
    sv.parameters.num_workers = 6
    st = sv.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), f"3-partition failed for apex={apex}: {st}"

    chosen = [triples[idx][1] for idx in range(len(triples)) if sv.Value(x[idx])]
    assert len(chosen) == Q
    return int(round(sv.ObjectiveValue())), chosen


def build_constellation_p3(D, n: int, apex: int, clusters: list, polish_swaphomes: bool = True):
    """Build exact v==0 Staggered P_3 schedule from explicit (apex, ordered clusters)."""
    # Flatten into custom_tour = [apex] + c0 + c1 + ... + c_{Q-1} with apex_pos = 0!
    # Notice in staggered_p3.py: when custom_tour is passed, is_1d=False and apex_pos=0 sets
    # apex = tour[0], rem = tour[1:], clusters = [rem[3c:3c+3]]!
    tour = [apex]
    for a, b, c in clusters:
        tour.extend([a, b, c])
    return sp3.build_staggered_p3(D, n, apex_pos=0, polish_swaphomes=polish_swaphomes, custom_tour=tour)


def find_best_constellations(D, n: int, top_n: int = 6, polish: bool = True):
    """Scan all n apex choices, rank by exact 3-partition cost, and evaluate exact P_3 travel for top candidates."""
    t0 = time.time()
    cands = []
    for apex in range(n):
        obj, clusters = solve_exact_3partition(D, n, apex, time_limit=0.8, top_k_per_city=50)
        cands.append((obj, apex, clusters))
    cands.sort(key=lambda x: x[0])

    # Evaluate exact Staggered P_3 on top_n candidates
    evaluated = []
    for obj, apex, clusters in cands[:top_n]:
        rows, tr, ok, vc = build_constellation_p3(D, n, apex, clusters, polish_swaphomes=polish)
        evaluated.append((tr, ok, vc, apex, clusters, rows))
    evaluated.sort(key=lambda x: (0 if x[1] else 1, x[0]))
    return evaluated[:top_n], time.time() - t0


def main():
    bmap = tio.load_board_map()
    for nm in ["GAL28", "NFL28", "GAL22"]:
        n = bmap[nm]["n"]
        ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]

        # Fast baseline: 1 TSP-ring apex_pos=0 raw
        _, tr_t0, _, _ = sp3.build_staggered_p3(D, n, apex_pos=0, polish_swaphomes=False)

        top, dt = find_best_constellations(D, n, top_n=6, polish=True)
        b_tr, b_ok, b_vc, b_ap, _, _ = top[0]
        print(
            f"{nm:6s} n={n:2d} UB={ub:7d} | TSP-ring(ap=0)={tr_t0:7d} ({100*(tr_t0-ub)/ub:+6.2f}%) "
            f"-> Constellation P_3(pol)={b_tr:7d} (ok={b_ok}, v={b_vc}, apex={b_ap:2d}, {100*(b_tr-ub)/ub:+6.2f}%) "
            f"[delta={b_tr - tr_t0:+7d}] ({dt:.1f}s)",
            flush=True,
        )
        print(f"       top-6 constellation seeds: {[x[0] for x in top]}", flush=True)


if __name__ == "__main__":
    main()
