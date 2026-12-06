"""
Exact `K_{3,3} + K_6 + K_{3,3}` Super-Cluster `P_3` Builder for `n = 12, 18, 24`
(`scans/2026-11-28-ttp-charlie/p3_6m_k33.py`)

Uses the 0-split bipartite decomposition of `K_Q \\ M` (`Q = n/3 = 2m`):
  - `pre` rounds: `3`-slot `K_{3,3}` rounds (100% bipartite -> 0 internal breaks, 0 splits!)
  - `K_6` block: `5` slots inside `m` adjacent pairs `(2g, 2g+1)`
  - `post` rounds: `3`-slot `K_{3,3}` rounds (100% bipartite -> 0 internal breaks, 0 splits!)
At the single boundary entering/exiting `K_6`, if a `K_6` pair `(2g, 2g+1)` enters with the SAME H/A
(e.g. both `AAA`), we swap ONLY `1` slot of `K_6` (slot 0) with `1` slot of `pre[-1]` (making `AA | H_k6 | A`
for one cluster and `AA | A_k6 | A` -> wait, `AA | H_k6 | A` breaks `AAA` into `2+1`, while the OTHER cluster
gets `AA | A_k6` = `AAA`!) — wait: let's check the EXACT minimum splits + travel!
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

K6_BIP_ROUNDS = [
    [(0, 3), (1, 4), (2, 5)],  # r0: all {0,1,2} vs {3,4,5}
    [(0, 5), (1, 2), (3, 4)],  # r1
    [(1, 3), (0, 2), (4, 5)],  # r2
    [(2, 4), (0, 1), (3, 5)],  # r3
    [(0, 4), (1, 5), (2, 3)],  # r4: all {0,1,2} vs {3,4,5}
]


def get_bipartite_decomp(Q: int):
    """Find bipartite (pre_rounds, post_rounds) of K_Q \\ {(2g,2g+1)} maximizing opposite-side K_6 pairs."""
    m = Q // 2
    edges = [(i, j) for i in range(Q) for j in range(i + 1, Q) if not (i % 2 == 0 and j == i + 1)]
    n_rounds = Q - 2

    best = None
    for k_pre in sorted(range(1, n_rounds), key=lambda k: abs(k - n_rounds / 2)):
        k_post = n_rounds - k_pre
        model = cp_model.CpModel()
        b_pre = [model.NewBoolVar(f"bp_{v}") for v in range(Q)]
        b_post = [model.NewBoolVar(f"bq_{v}") for v in range(Q)]
        model.Add(b_pre[0] == 0)
        model.Add(sum(b_pre) == m)
        model.Add(sum(b_post) == m)

        in_pre = {}
        for i, j in edges:
            v = model.NewBoolVar("")
            in_pre[i, j] = v
            model.Add(b_pre[i] + b_pre[j] == 1).OnlyEnforceIf(v)
            model.Add(b_post[i] + b_post[j] == 1).OnlyEnforceIf(v.Not())

        for u in range(Q):
            inc = [in_pre[min(u, w), max(u, w)] for w in range(Q) if (min(u, w), max(u, w)) in in_pre]
            model.Add(sum(inc) == k_pre)

        # Maximize number of K_6 pairs (2g, 2g+1) that have OPPOSITE sides in b_pre and b_post!
        opp = []
        for g in range(m):
            d1 = model.NewBoolVar("")
            model.Add(b_pre[2 * g] + b_pre[2 * g + 1] == 1).OnlyEnforceIf(d1)
            model.Add(b_pre[2 * g] == b_pre[2 * g + 1]).OnlyEnforceIf(d1.Not())
            d2 = model.NewBoolVar("")
            model.Add(b_post[2 * g] + b_post[2 * g + 1] == 1).OnlyEnforceIf(d2)
            model.Add(b_post[2 * g] == b_post[2 * g + 1]).OnlyEnforceIf(d2.Not())
            opp.extend([d1, d2])
        model.Maximize(sum(opp))

        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 3.0
        st = sv.Solve(model)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            score = int(round(sv.ObjectiveValue()))
            if best is None or score > best[0]:
                pre_e = [(i, j) for (i, j), v in in_pre.items() if sv.Value(v) == 1]
                post_e = [(i, j) for (i, j), v in in_pre.items() if sv.Value(v) == 0]
                bp = [sv.Value(b_pre[v]) for v in range(Q)]
                bq = [sv.Value(b_post[v]) for v in range(Q)]
                best = (score, k_pre, k_post, pre_e, post_e, bp, bq)

    assert best is not None, f"No 2-piece bipartite decomp for Q={Q}"
    score, k_pre, k_post, pre_e, post_e, bp, bq = best

    def color_bip(edg_list, k_reg, bip):
        cm = cp_model.CpModel()
        x = {}
        for idx, (i, j) in enumerate(edg_list):
            vs = [cm.NewBoolVar("") for _ in range(k_reg)]
            cm.AddExactlyOne(vs)
            x[idx] = vs
        for u in range(Q):
            inc = [idx for idx, (i, j) in enumerate(edg_list) if i == u or j == u]
            for c in range(k_reg):
                cm.Add(sum(x[idx][c] for idx in inc) == 1)
        cs = cp_model.CpSolver()
        cs.parameters.max_time_in_seconds = 3.0
        assert cs.Solve(cm) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
        rounds = []
        for c in range(k_reg):
            rnd = []
            for idx, (i, j) in enumerate(edg_list):
                if cs.Value(x[idx][c]):
                    if (bip[i] == 0) ^ (c % 2 == 1):
                        rnd.append((i, j))
                    else:
                        rnd.append((j, i))
            rounds.append(rnd)
        return rounds

    pre_r = color_bip(pre_e, k_pre, bp)
    post_r = color_bip(post_e, k_post, bq)
    return score, pre_r, post_r, bp, bq


def build_raw_k33_k6(D, n: int, rot_tour: int = 0, custom_tour=None):
    """Build raw K_{3,3} + K_6 + K_{3,3} schedule and measure its raw travel & violations."""
    Q = n // 3
    m = Q // 2
    hR = n - 1
    R = 2 * hR
    score, pre_r, post_r, bp, bq = get_bipartite_decomp(Q)

    if custom_tour is not None:
        tour = list(custom_tour)
    else:
        tour, is_1d, _ = rts._base_geo_cycle(D, n)
        if not is_1d and rot_tour:
            tour = tour[rot_tour % n :] + tour[: rot_tour % n]

    clusters = [tour[3 * c : 3 * c + 3] for c in range(Q)]
    rows = [[0] * R for _ in range(n)]

    def set_g(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    def place_k33_round(rnd, s0, rev=False):
        for ca, cb in rnd:
            h_cl, a_cl = (clusters[cb], clusters[ca]) if rev else (clusters[ca], clusters[cb])
            for t in range(3):
                for p in range(3):
                    q = (p + t) % 3
                    set_g(h_cl[p], a_cl[q], s0 + t)

    def place_k6_block(s0, rev=False):
        for g in range(m):
            t6 = clusters[2 * g] + clusters[2 * g + 1]
            for r5, pairs in enumerate(K6_BIP_ROUNDS):
                for a, b in pairs:
                    if rev:
                        set_g(t6[b], t6[a], s0 + r5)
                    else:
                        set_g(t6[a], t6[b], s0 + r5)

    # Half 1: pre_r -> K_6 -> post_r
    sl = 0
    for rnd in pre_r:
        place_k33_round(rnd, sl, rev=False)
        sl += 3
    place_k6_block(sl, rev=False)
    sl += 5
    for rnd in post_r:
        place_k33_round(rnd, sl, rev=False)
        sl += 3
    assert sl == hR

    # Half 2: post_r (rev, shifted by 1 to avoid SE1) -> K_6 (rev) -> pre_r (rev)
    # Wait: to flip H/A cleanly across the Half-1/Half-2 seam:
    # Half 1 ended with post_r[-1] (rev=False).
    # Half 2 starts with post_r[0] (rev=True) if len(post_r) is odd, or post_r[1] (rev=True) if len(post_r) is even!
    # Wait: post_r[0] has H/A = bq. post_r[-1] has H/A = bq ^ ((len(post_r)-1)&1).
    # post_r[c] (rev=True) has H/A = (1 - bq) ^ (c & 1).
    # We need H/A(Half2 start) != H/A(Half1 end), AND no SE1 (c != len(post_r)-1)!
    # If len(post_r) is odd: c=0 -> (1-bq) != bq (TRUE!) and 0 != len-1 (TRUE for len>=3!).
    # If len(post_r) is even (e.g. 2): post_r[-1] has H/A = 1-bq; post_r[0] (rev=True) has H/A = 1-bq (SAME!).
    # So for len(post_r)==2, just put pre_r (rev=True) first or swap order of post_r in Half 2!
    if len(post_r) % 2 == 1:
        h2_post = list(post_r)
    else:
        # Reverse order: post_r[1] (H/A = 1-bq -> rev=True gives bq!), then post_r[0] (rev=True gives 1-bq!)
        # Wait: SE1 if post_r[1] follows post_r[1]! Instead, start Half 2 with pre_r!
        h2_post = None

    if h2_post is not None:
        for rnd in h2_post:
            place_k33_round(rnd, sl, rev=True)
            sl += 3
        place_k6_block(sl, rev=True)
        sl += 5
        for rnd in pre_r:
            place_k33_round(rnd, sl, rev=True)
            sl += 3
    else:
        for rnd in pre_r:
            place_k33_round(rnd, sl, rev=True)
            sl += 3
        place_k6_block(sl, rev=True)
        sl += 5
        for rnd in post_r:
            place_k33_round(rnd, sl, rev=True)
            sl += 3
    assert sl == R

    ok, vc, tr = sc1.check_valid_and_travel(D, rows)
    return rows, tr, ok, vc, score, len(pre_r), len(post_r)


def main():
    bmap = tio.load_board_map()
    for nm in ["LINE12", "INCR12", "LINE18", "INCR18", "CIRC24", "LINE24", "INCR24", "GAL24", "BRA24"]:
        n = bmap[nm]["n"]
        ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]
        rows, tr, ok, vc, score, kp, kq = build_raw_k33_k6(D, n)
        print(f"{nm:7s} n={n:2d} ({kp}+K6+{kq}) opp={score:2d}/{n//3} raw={tr:7d} (v={vc:3d}) vs UB={ub:7d} ({tr-ub:+7d}, {100*(tr-ub)/ub:+6.2f}%)", flush=True)


if __name__ == "__main__":
    main()
