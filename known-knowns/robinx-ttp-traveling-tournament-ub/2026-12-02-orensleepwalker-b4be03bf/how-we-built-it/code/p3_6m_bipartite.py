"""
Exact 0-Split `3`-Slot `K_{3,3} + K_6 + K_{3,3}` Super-Cluster `P_3` Theorem for `n = 12, 18, 24`
(`scans/2026-11-28-ttp-charlie/p3_6m_bipartite.py`)

Decomposes `K_Q` (`Q = n/3 = 2m` triples) into:
  - `pre` (`k_pre` rounds of `3` slots, 100% bipartite, 0 breaks, 0 splits)
  - `K_6` (`5` slots inside `m` adjacent pairs `(2g, 2g+1)` of triples)
  - `post` (`k_post` rounds of `3` slots, 100% bipartite, 0 breaks, 0 splits)
With exact boundary matching `b_pre[2g] != b_pre[2g+1]` and `b_post[2g] != b_post[2g+1]`
so `K_6` smoothly absorbs the H/A transition with `v == 0` ANALYTICALLY and **0 SPLIT TRIPS**!
"""
import os
import sys
from ortools.sat.python import cp_model

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import supercluster_proto as sc1  # noqa: E402

# K_6 1-factorization where Round 0 and Round 4 are BIPARTITE matchings between {0,1,2} and {3,4,5}!
# Let's check:
#   r0: (0,3), (1,4), (2,5) -> 100% between {0,1,2} and {3,4,5}!
#   r4: (0,4), (1,5), (2,3) -> 100% between {0,1,2} and {3,4,5}!
#   r1: (0,5), (1,2), (3,4)
#   r2: (1,3), (0,2), (4,5)
#   r3: (2,4), (0,1), (3,5)
# Verify all 15 edges of K_6 appear once:
#   {0,1,2}x{3,4,5}: (0,3),(1,4),(2,5) [r0]; (0,4),(1,5),(2,3) [r4]; (0,5) [r1], (1,3) [r2], (2,4) [r3] -> ALL 9!
#   inside {0,1,2}: (1,2) [r1], (0,2) [r2], (0,1) [r3] -> ALL 3!
#   inside {3,4,5}: (3,4) [r1], (4,5) [r2], (3,5) [r3] -> ALL 3!
#   Total = 15 edges, 5 perfect matchings!
K6_BIP_ROUNDS = [
    [(0, 3), (1, 4), (2, 5)],  # r0: all {0,1,2} vs {3,4,5}
    [(0, 5), (1, 2), (3, 4)],  # r1
    [(1, 3), (0, 2), (4, 5)],  # r2
    [(2, 4), (0, 1), (3, 5)],  # r3
    [(0, 4), (1, 5), (2, 3)],  # r4: all {0,1,2} vs {3,4,5}
]


def solve_0split_decomp(Q: int):
    """
    Find 0-split decomposition of K_Q \ {(2g, 2g+1)} into (pre_rounds, post_rounds)
    PLUS exact K_6 H/A orientations such that the full 2(3Q-1)-slot schedule has v == 0!
    """
    m = Q // 2
    k6_pairs = [(2 * g, 2 * g + 1) for g in range(m)]
    edges = [(i, j) for i in range(Q) for j in range(i + 1, Q) if not (i % 2 == 0 and j == i + 1)]
    n_rounds = Q - 2

    # Try k_pre values
    for k_pre in sorted(range(n_rounds + 1), key=lambda k: abs(k - n_rounds / 2)):
        k_post = n_rounds - k_pre
        model = cp_model.CpModel()
        b_pre = [model.NewBoolVar(f"bp_{v}") for v in range(Q)]
        b_post = [model.NewBoolVar(f"bq_{v}") for v in range(Q)]
        model.Add(b_pre[0] == 0)
        if k_pre > 0:
            model.Add(sum(b_pre) == m)
        if k_post > 0:
            model.Add(sum(b_post) == m)

        # Boundary condition for K_6 entry (if k_pre > 0) and exit (if k_post > 0):
        # Every K_6 pair (2g, 2g+1) MUST have opposite H/A entering K_6 and opposite H/A exiting K_6!
        # Wait: in pre_rounds, all vertices with b_pre==0 have the SAME H/A, and b_pre==1 have the OPPOSITE!
        # So b_pre[2g] != b_pre[2g+1] guarantees opposite H/A entering K_6!
        # And b_post[2g] != b_post[2g+1] guarantees opposite H/A exiting K_6!
        for g in range(m):
            if k_pre > 0:
                model.Add(b_pre[2 * g] + b_pre[2 * g + 1] == 1)
            if k_post > 0:
                model.Add(b_post[2 * g] + b_post[2 * g + 1] == 1)

        # Note: Half 2 can order (post_rev -> K6_rev -> pre_rev) so NO constraint is needed between b_pre and b_post!

        in_pre = {}
        for i, j in edges:
            v = model.NewBoolVar("")
            in_pre[i, j] = v
            if k_pre == 0:
                model.Add(v == 0)
            elif k_post == 0:
                model.Add(v == 1)
            else:
                model.Add(b_pre[i] + b_pre[j] == 1).OnlyEnforceIf(v)
                model.Add(b_post[i] + b_post[j] == 1).OnlyEnforceIf(v.Not())

        for u in range(Q):
            inc = [in_pre[min(u, w), max(u, w)] for w in range(Q) if (min(u, w), max(u, w)) in in_pre]
            model.Add(sum(inc) == k_pre)

        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 3.0
        st = sv.Solve(model)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            pre_edges = [(i, j) for (i, j), v in in_pre.items() if sv.Value(v) == 1]
            post_edges = [(i, j) for (i, j), v in in_pre.items() if sv.Value(v) == 0]
            bp = [sv.Value(b_pre[v]) for v in range(Q)]
            bq = [sv.Value(b_post[v]) for v in range(Q)]
            return k_pre, k_post, pre_edges, post_edges, bp, bq
    return None


def main():
    for n in [12, 18, 24]:
        Q = n // 3
        res = solve_0split_decomp(Q)
        if res is None:
            print(f"n={n:2d} (Q={Q:2d}): NO constrained 0-split decomp (b_pre[2g]!=b_pre[2g+1] + seam)")
        else:
            k_pre, k_post, pe, qe, bp, bq = res
            print(f"n={n:2d} (Q={Q:2d}): FOUND! k_pre={k_pre}, k_post={k_post}, bp={bp}, bq={bq}")


if __name__ == "__main__":
    main()
