"""
Exact `v == 0` Cyclic-Shift `K_{6,6}` Super-Cluster Theorem for `n = 12k` (`n = 12, 24, 36`)
(`scans/2026-11-28-ttp-charlie/p3_6m_exact.py`)

Uses CP-SAT on the tiny macro-graph (`m = n/6` blocks) to pick cyclic slot shift `rot in {0..5}`
for each `K_{6,6}` super-round + exact `K_6` H/A orientation such that:
  1. `v == 0` ANALYTICALLY (`CA3` + `SE1` satisfied for ALL `n` teams across ALL `R` slots!),
  2. Minimizes split `AAA` trips (prefers `rot in {0, 3}` = 0 splits; `rot in {1, 2, 4, 5}` = only 1 block split).
"""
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

# 6 cyclic shifts of HHHAAA (1=Home, 0=Away):
PATS = [
    [1, 1, 1, 0, 0, 0],  # 0: HHHAAA (0 splits on A, 0 splits on B)
    [1, 1, 0, 0, 0, 1],  # 1: HHAAAH (0 splits on A, 1 split on B)
    [1, 0, 0, 0, 1, 1],  # 2: HAAAHH (0 splits on A, 1 split on B)
    [0, 0, 0, 1, 1, 1],  # 3: AAAHHH (0 splits on A, 0 splits on B)
    [0, 0, 1, 1, 1, 0],  # 4: AAHHHA (1 split on A, 0 splits on B)
    [0, 1, 1, 1, 0, 0],  # 5: AHHHAA (1 split on A, 0 splits on B)
]

K6_ROUNDS = [
    [(0, 5), (1, 4), (2, 3)],
    [(5, 1), (2, 0), (3, 4)],
    [(2, 5), (3, 1), (4, 0)],
    [(5, 3), (4, 2), (0, 1)],
    [(4, 5), (0, 3), (1, 2)],
]


def solve_exact_k66_v0(m: int, macro_rounds: list):
    """Find v == 0 cyclic shifts for all K_{6,6} matches + K_6 orientations minimizing split trips!"""
    n_r = len(macro_rounds)  # m - 1
    hR = 6 * n_r + 5
    R = 2 * hR
    sh = 1 % n_r

    model = cp_model.CpModel()
    # One-hot shift variable x[half][r][idx][rot] for each K_{6,6} match in Half 1 & Half 2
    # Constraint: in Half 2, match (a, b) is the EXACT reverse of Half 1 -> every slot's H/A is flipped!
    # Wait: if Half 1 uses shift `rot1`, Half 2 can use ANY shift `rot2` (because we reverse H/A of every pair,
    # so the 6 games of Half 2 are the exact reverses of Half 1, just permuted in slots 0..5!).
    x = {}
    for hlf in (0, 1):
        for r in range(n_r):
            for idx in range(m // 2):
                vars_r = [model.NewBoolVar("") for _ in range(6)]
                model.AddExactlyOne(vars_r)
                x[hlf, r, idx] = vars_r

    # K_6 pair orientations: 15 pairs per block g (in Half 1; Half 2 is the exact opposite!)
    k6_ori = {}
    for g in range(m):
        for r5 in range(5):
            for p_i in range(3):
                k6_ori[g, r5, p_i] = model.NewBoolVar("")

    # Build H/A bit is_h[g, u, s] for each block g, local team u in 0..5, slot s in 0..R-1
    # Note: in K_{6,6}, ALL 6 teams in block g share the exact same H/A pattern!
    block_h = {}
    for g in range(m):
        for hlf in (0, 1):
            off = hlf * hR
            for r in range(n_r):
                ro = r if hlf == 0 else (r + sh) % n_r
                for idx, (ba, bb) in enumerate(macro_rounds[ro]):
                    if ba == g or bb == g:
                        is_a = (ba == g)
                        for t_off in range(6):
                            v = model.NewBoolVar("")
                            # v == sum_{rot} x[hlf, r, idx][rot] * (PATS[rot][t_off] if is_a else 1-PATS[rot][t_off])
                            terms = []
                            for rot in range(6):
                                bit = PATS[rot][t_off] if is_a else (1 - PATS[rot][t_off])
                                if bit == 1:
                                    terms.append(x[hlf, r, idx][rot])
                            model.Add(v == sum(terms))
                            block_h[g, off + 6 * r + t_off] = v

    # Enforce CA3 (every 4 consecutive slots has 1 <= sum(H) <= 3) for every (g, u in 0..5)!
    for g in range(m):
        for u in range(6):
            row_h = [None] * R
            for hlf in (0, 1):
                off = hlf * hR
                for s in range(6 * n_r):
                    row_h[off + s] = block_h[g, off + s]
                koff = off + 6 * n_r
                for r5 in range(5):
                    for p_i, (a, b) in enumerate(K6_ROUNDS[r5]):
                        ov = k6_ori[g, r5, p_i]
                        if a == u:
                            row_h[koff + r5] = ov if hlf == 0 else ov.Not()
                        elif b == u:
                            row_h[koff + r5] = ov.Not() if hlf == 0 else ov
            for s0 in range(R - 3):
                ws = sum(row_h[s0 + k] for k in range(4))
                model.Add(ws >= 1)
                model.Add(ws <= 3)

    # Objective: minimize split trips (rot in {1,2,4,5} costs 1; rot in {0,3} costs 0!)
    pen = []
    for hlf in (0, 1):
        for r in range(n_r):
            for idx in range(m // 2):
                for rot in (1, 2, 4, 5):
                    pen.append(x[hlf, r, idx][rot])
    model.Minimize(sum(pen))

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = 5.0
    sv.parameters.num_workers = 6
    st = sv.Solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), f"Infeasible for m={m}: {st}"

    rots = {}
    for hlf in (0, 1):
        for r in range(n_r):
            for idx in range(m // 2):
                for rot in range(6):
                    if sv.Value(x[hlf, r, idx][rot]):
                        rots[hlf, r, idx] = rot
    k6_o = {(g, r5, p_i): sv.Value(k6_ori[g, r5, p_i]) for g in range(m) for r5 in range(5) for p_i in range(3)}
    return int(round(sv.ObjectiveValue())), sh, rots, k6_o


def build_p3_6m_exact(D, n: int, rot_tour: int = 0, custom_tour=None, polish_swaphomes: bool = True):
    assert n % 12 == 0 and n >= 12
    m = n // 6
    hR = n - 1
    R = 2 * hR

    if custom_tour is not None:
        tour = list(custom_tour)
    else:
        tour, is_1d, _ = rts._base_geo_cycle(D, n)
        if not is_1d and rot_tour:
            tour = tour[rot_tour % n :] + tour[: rot_tour % n]

    blocks = [(tour[6 * g : 6 * g + 3], tour[6 * g + 3 : 6 * g + 6]) for g in range(m)]
    macro_rounds = []
    for r in range(m - 1):
        mr = []
        for k in range(m // 2):
            a = (m - 1) if k == 0 else (r + k) % (m - 1)
            b = r if k == 0 else (r - k + (m - 1)) % (m - 1)
            mr.append((a, b))
        macro_rounds.append(mr)

    splits, sh, rots, k6_o = solve_exact_k66_v0(m, macro_rounds)
    rows = [[0] * R for _ in range(n)]

    def set_g(h, a, slot):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)

    for hlf in (0, 1):
        off = hlf * hR
        n_r = m - 1
        for r in range(n_r):
            ro = r if hlf == 0 else (r + sh) % n_r
            s0 = off + 6 * r
            for idx, (ba, bb) in enumerate(macro_rounds[ro]):
                rot = rots[hlf, r, idx]
                ca0, ca1 = blocks[ba]
                cb0, cb1 = blocks[bb]
                # Base unrotated games for Half 0:
                #   t=0..2: ca0 hosts cb0, ca1 hosts cb1 (ba=H, bb=A)
                #   t=3..5: cb0 hosts ca1, cb1 hosts ca0 (ba=A, bb=H)
                # For Half 1 (EXACT reverse of Half 0):
                #   t=0..2: cb0 hosts ca0, cb1 hosts ca1 (ba=A, bb=H)
                #   t=3..5: ca1 hosts cb0, ca0 hosts cb1 (ba=H, bb=A)
                # Map each game to slot (t + rot) % 6 (if hlf==0) or (t + 3 + rot) % 6 (if hlf==1) so H/A matches PATS[rot]!
                for base_t in range(6):
                    # In PATS[rot], slot `sl_off` has ba=H iff PATS[rot][sl_off]==1.
                    # For base_t in 0..2: (ba=H in hlf=0, ba=A in hlf=1)
                    # Notice PATS[rot][sl_off] == PATS[0][(sl_off + rot) % 6]!
                    # Wait: PATS[1] = [1,1,0,0,0,1] = PATS[0][(sl + 1) % 6]!
                    # So slot `sl_off` uses base_t = (sl_off + rot) % 6 for hlf=0, and (sl_off + rot + 3) % 6 for hlf=1!
                    pass
                for sl_off in range(6):
                    bt = (sl_off + rot + (3 if hlf == 1 else 0)) % 6
                    if bt < 3:
                        t_off = bt
                        for p in range(3):
                            q = (p + t_off) % 3
                            if hlf == 0:
                                set_g(ca0[p], cb0[q], s0 + sl_off)
                                set_g(ca1[p], cb1[q], s0 + sl_off)
                            else:
                                set_g(ca1[p], cb0[q], s0 + sl_off)
                                set_g(ca0[p], cb1[q], s0 + sl_off)
                    else:
                        t_off = bt - 3
                        for p in range(3):
                            q = (p + t_off) % 3
                            if hlf == 0:
                                set_g(cb0[p], ca1[q], s0 + sl_off)
                                set_g(cb1[p], ca0[q], s0 + sl_off)
                            else:
                                set_g(cb0[p], ca0[q], s0 + sl_off)
                                set_g(cb1[p], ca1[q], s0 + sl_off)

        koff = off + 6 * n_r
        for g in range(m):
            t6 = blocks[g][0] + blocks[g][1]
            for r5, pairs in enumerate(K6_ROUNDS):
                for p_i, (a, b) in enumerate(pairs):
                    ov = k6_o[g, r5, p_i]
                    if (ov == 1) ^ (hlf == 1):
                        set_g(t6[a], t6[b], koff + r5)
                    else:
                        set_g(t6[b], t6[a], koff + r5)

    ok_raw, v_raw, tr_raw = sc1.check_valid_and_travel(D, rows)
    if polish_swaphomes and ok_raw:
        opt_rows, opt_tr = pol.solve_global_swaphomes(D, rows, secs=3.0, workers=6)
        ok, vc, tr = sc1.check_valid_and_travel(D, opt_rows)
        return opt_rows, tr, ok, vc, tr_raw, v_raw, splits
    return rows, tr_raw, ok_raw, v_raw, tr_raw, v_raw, splits


def main():
    bmap = tio.load_board_map()
    for nm in ["CIRC24", "LINE24", "INCR24", "GAL24", "BRA24", "CIRC36", "LINE36", "INCR36"]:
        n = bmap[nm]["n"]
        ub = bmap[nm]["target_ub"]
        D = tio.TC.load(tio.inst_xml_path(nm))["D"]
        rows, tr, ok, vc, tr_raw, v_raw, sp = build_p3_6m_exact(D, n, polish_swaphomes=True)
        print(f"{nm:7s} n={n:2d} splits={sp:2d} raw={tr_raw:7d}(v={v_raw:2d}) -> valid={ok} tr={tr:7d} vs UB={ub:7d} ({tr-ub:+7d}, {100*(tr-ub)/ub:+6.2f}%)", flush=True)


if __name__ == "__main__":
    main()
