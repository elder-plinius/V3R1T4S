"""
Option 1 Prototype: Exact Geographic Super-Cluster (`3`-Team Block) TTP Constructions
(`scans/2026-11-28-ttp-charlie/supercluster_proto.py`)

100% Fresh-Start Mathematical Constructions (ZERO record XMLs read):
  1. `build_k4_apex(D, n)` for `n = 6m + 4` (`n = 10, 16, 22, 28, 34, 40` -> 15 Tier 1 rows):
     - Partitions `n - 1 = 3Q` (`Q = 2m + 1` odd) teams along the 1D line / circle / 2-opt TSP ring
       into `Q` contiguous triples `C_0..C_{Q-1}` plus `1` apex team `x_apex`.
     - Uses de Werra's 0-break odd-`Q` canonical macro-schedule (`Q` macro-rounds of 3 slots each):
       - In macro-round `r`, `C_r u {x_apex}` plays an exact 3-slot `K_4` 1RR.
       - The other `2m` triples pair into `m` exact 3-slot `K_{3,3}` blocks (`AAA` vs `HHH`),
         choosing the optimal travel-minimizing 3x3 Latin square for each `(C_a -> C_b)` block!
     - Half 2 flips macro-orientations and shifts macro-rounds (`sh != 0`) to avoid SE1 at the seam.
     - Exact CP-SAT `solve_global_swaphomes` repairs boundary CA3 parity to `v == 0`!

  2. `build_k6_block(D, n)` for `n = 6m` (`n = 12, 18, 24, 30, 36` -> 14 Tier 1 rows):
     - Partitions `n` teams into `K = 2m` contiguous triples `C_0..C_{2m-1}`, paired into `m`
       6-team local clusters `B_g = C_{2g} u C_{2g+1}`.
     - Schedules the `2m - 2` inter-cluster `K_{3,3}` macro-rounds (per half) via canonical `K_{2m}`
       (permuted so round 0 is the adjacent pairing `B_g`, then removed), plus 5-slot `K_6` 1RR
       at the end of Half 1 and reversed 5-slot `K_6` 1RR at the end of Half 2 (`12m - 2 = 2(n-1)` slots exact!).
     - Exact CP-SAT `solve_global_swaphomes` repairs the <=1 macro-break per triple to `v == 0`!
"""
import itertools
import os
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402

# All 12 3x3 Latin squares (each row i gives the 3 opponents from B visited by A[i] in slots 0,1,2)
LATIN_3X3 = []
for p0 in itertools.permutations([0, 1, 2]):
    for p1 in itertools.permutations([0, 1, 2]):
        if any(p0[k] == p1[k] for k in range(3)):
            continue
        p2 = tuple(3 - p0[k] - p1[k] for k in range(3))
        if len(set(p2)) == 3:
            LATIN_3X3.append((p0, p1, p2))

# Canonical K_4 1-factorization (3 slots over 4 teams [0,1,2,3], where 3 is x_apex)
K4_SLOTS = [
    [(0, 3), (1, 2)],
    [(1, 3), (2, 0)],
    [(2, 3), (0, 1)],
]

# Canonical K_6 1-factorization (5 slots over 6 teams [0..5])
K6_SLOTS = []
for _r in range(5):
    _m = []
    for _k in range(3):
        _a = 5 if _k == 0 else (_r + _k) % 5
        _b = _r if _k == 0 else (_r - _k + 5) % 5
        _m.append((_a, _b))
    K6_SLOTS.append(_m)


def best_latin_k33(D, away_c: list, home_c: list):
    """Pick the 3x3 Latin square minimizing exact round-trip travel for `away_c` visiting `home_c`."""
    best_ls = LATIN_3X3[0]
    best_cost = 10**18
    for ls in LATIN_3X3:
        c = 0
        for i, u in enumerate(away_c):
            b0, b1, b2 = home_c[ls[i][0]], home_c[ls[i][1]], home_c[ls[i][2]]
            c += D[(u, b0)] + D[(b0, b1)] + D[(b1, b2)] + D[(b2, u)]
        if c < best_cost:
            best_cost = c
            best_ls = ls
    return best_ls


def build_k4_apex(D, n: int, apex_pos: int = -1, sh_h2: int = 1, swaphomes_secs: float = 12.0):
    """Exact Super-Cluster K_4-Apex construction for `n = 6m + 4`."""
    assert (n - 4) % 6 == 0, f"n={n} is not 6m+4"
    Q = (n - 1) // 3  # odd!
    m = (Q - 1) // 2
    hR = n - 1
    R = 2 * hR

    tour, is_1d, is_circ = rts._base_geo_cycle(D, n)
    if apex_pos < 0:
        apex_pos = n // 2 if is_1d else 0
    apex = tour[apex_pos]
    rem = [tour[k] for k in range(n) if k != apex_pos]
    # Rotate rem if circular so C_0..C_{Q-1} stays contiguous around the ring
    if not is_1d:
        rem = [tour[(apex_pos + 1 + k) % n] for k in range(n - 1)]
    clusters = [rem[3 * c : 3 * c + 3] for c in range(Q)]

    # Precompute optimal Latin squares for all ordered cluster pairs (away -> home)
    ls_cache = {}
    for a in range(Q):
        for b in range(Q):
            if a != b:
                ls_cache[(a, b)] = best_latin_k33(D, clusters[a], clusters[b])

    rows = [[0] * R for _ in range(n)]
    # Half 1: Q macro-rounds r = 0..Q-1 (each 3 slots)
    # De Werra 0-break orientation for odd Q:
    #   macro-round r: bye = r (plays K_4 with apex); for k=1..m: pair (r+k)%Q and (r-k)%Q
    #   if k odd: (r+k) HOME, (r-k) AWAY; if k even: (r+k) AWAY, (r-k) HOME
    first_host = {}  # (min(u,v), max(u,v)) -> host in Half 1

    def place_game(h, a, slot, record_h1=False):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)
        if record_h1:
            first_host[(min(h, a), max(h, a))] = h

    # Macro-round ordering: stepping r by 1 makes every cluster strictly alternate H/A!
    for r in range(Q):
        s0 = 3 * r
        # 1. K_4 on clusters[r] + [apex]
        k4_teams = clusters[r] + [apex]
        for sub_s, pairs in enumerate(K4_SLOTS):
            for idx_a, idx_b in pairs:
                u, v = k4_teams[idx_a], k4_teams[idx_b]
                # Alternate H/A inside K_4 so no team gets 3 straight inside K_4
                if (sub_s % 2 == 0):
                    place_game(u, v, s0 + sub_s, record_h1=True)
                else:
                    place_game(v, u, s0 + sub_s, record_h1=True)
        # 2. m K_{3,3} matches
        for k in range(1, m + 1):
            c_plus = (r + k) % Q
            c_minus = (r - k + Q) % Q
            if k % 2 == 1:
                hc, ac = c_plus, c_minus
            else:
                hc, ac = c_minus, c_plus
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    h_team = clusters[hc][ls[i][sub_s]]
                    place_game(h_team, u, s0 + sub_s, record_h1=True)

    # Half 2: shift macro-rounds by sh_h2 (1..Q-1) and reverse every game's H/A!
    sh = sh_h2 % Q
    if sh == 0:
        sh = 1
    for r2_idx in range(Q):
        r = (r2_idx + sh) % Q
        s0 = hR + 3 * r2_idx
        # 1. K_4 reversed
        k4_teams = clusters[r] + [apex]
        for sub_s, pairs in enumerate(K4_SLOTS):
            for idx_a, idx_b in pairs:
                u, v = k4_teams[idx_a], k4_teams[idx_b]
                h1 = first_host[(min(u, v), max(u, v))]
                h, a = (v, u) if h1 == u else (u, v)
                place_game(h, a, s0 + sub_s)
        # 2. m K_{3,3} reversed (now old hc visits old ac using optimal Latin square for hc -> ac!)
        for k in range(1, m + 1):
            c_plus = (r + k) % Q
            c_minus = (r - k + Q) % Q
            if k % 2 == 1:
                ac, hc = c_plus, c_minus  # reversed from Half 1!
            else:
                ac, hc = c_minus, c_plus
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    h_team = clusters[hc][ls[i][sub_s]]
                    place_game(h_team, u, s0 + sub_s)

    # Repair boundary CA3 parity and globally optimize H/A orientations via exact CP-SAT!
    opt_rows, opt_tr = pol.solve_global_swaphomes(D, rows, secs=swaphomes_secs, workers=6)
    return opt_rows, opt_tr


def build_k6_block(D, n: int, sh_h2: int = 1, swaphomes_secs: float = 12.0):
    """Exact Super-Cluster K_6-Block construction for `n = 6m` (`n = 12, 18, 24, 30, 36`)."""
    assert n % 6 == 0, f"n={n} is not 6m"
    m = n // 6
    K = 2 * m  # even number of 3-team triples
    hR = n - 1
    R = 2 * hR

    tour, is_1d, is_circ = rts._base_geo_cycle(D, n)
    clusters = [tour[3 * c : 3 * c + 3] for c in range(K)]

    ls_cache = {}
    for a in range(K):
        for b in range(K):
            if a != b:
                ls_cache[(a, b)] = best_latin_k33(D, clusters[a], clusters[b])

    # Build canonical 1-factorization of K_K (K-1 = 2m-1 rounds)
    # Permute vertex labels so round 0 pairs (0,1), (2,3), ..., (K-2, K-1) = the m contiguous 6-team blocks!
    r0_pairs = []
    for k in range(K // 2):
        a = (K - 1) if k == 0 else k % (K - 1)
        b = 0 if k == 0 else (K - 1 - k) % (K - 1)
        r0_pairs.append((a, b))
    # Map polygon vertex -> cluster index so r0_pairs[g] maps to (2g, 2g+1)!
    v_to_c = [0] * K
    for g, (va, vb) in enumerate(r0_pairs):
        v_to_c[va] = 2 * g
        v_to_c[vb] = 2 * g + 1

    # Macro-rounds 1 .. K-2 (there are 2m - 2 of them!) are ALL inter-6-cluster K_{3,3} rounds!
    macro_rounds = []
    for r in range(1, K - 1):
        mr = []
        for k in range(K // 2):
            va = (K - 1) if k == 0 else (r + k) % (K - 1)
            vb = r if k == 0 else (r - k + (K - 1)) % (K - 1)
            ca, cb = v_to_c[va], v_to_c[vb]
            # De Werra minimum-break orientation on canonical K_{2m}:
            if k == 0:
                hc, ac = (ca, cb) if (r % 2 == 0) else (cb, ca)
            else:
                hc, ac = (ca, cb) if (k % 2 == 1) else (cb, ca)
            mr.append((hc, ac))
        macro_rounds.append(mr)

    rows = [[0] * R for _ in range(n)]
    first_host = {}

    def place_game(h, a, slot, record_h1=False):
        rows[h][slot] = a + 1
        rows[a][slot] = -(h + 1)
        if record_h1:
            first_host[(min(h, a), max(h, a))] = h

    n_mr = len(macro_rounds)  # 2m - 2
    # Half 1: `n_mr` macro-rounds (3*(2m-2) = 6m-6 slots) + 5-slot K_6 1RR inside each B_g = 6m-1 slots!
    for r_idx, mr in enumerate(macro_rounds):
        s0 = 3 * r_idx
        for hc, ac in mr:
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    h_team = clusters[hc][ls[i][sub_s]]
                    place_game(h_team, u, s0 + sub_s, record_h1=True)

    s_k6_h1 = 3 * n_mr
    for g in range(m):
        b6 = clusters[2 * g] + clusters[2 * g + 1]
        for sub_s, pairs in enumerate(K6_SLOTS):
            for ia, ib in pairs:
                u, v = b6[ia], b6[ib]
                if (sub_s % 2 == 0):
                    place_game(u, v, s_k6_h1 + sub_s, record_h1=True)
                else:
                    place_game(v, u, s_k6_h1 + sub_s, record_h1=True)

    # Half 2: `n_mr` reversed macro-rounds (shifted by sh_h2) + 5-slot reversed K_6 1RR!
    # Notice: Half 1 ends with K_6, Half 2 starts with macro-rounds -> ZERO SE1 clash at seam!
    sh = (sh_h2 % n_mr) if n_mr > 0 else 0
    for r2_idx in range(n_mr):
        mr = macro_rounds[(r2_idx + sh) % n_mr]
        s0 = hR + 3 * r2_idx
        for old_hc, old_ac in mr:
            ac, hc = old_hc, old_ac  # reversed!
            ls = ls_cache[(ac, hc)]
            for i, u in enumerate(clusters[ac]):
                for sub_s in range(3):
                    h_team = clusters[hc][ls[i][sub_s]]
                    place_game(h_team, u, s0 + sub_s)

    s_k6_h2 = hR + 3 * n_mr
    for g in range(m):
        b6 = clusters[2 * g] + clusters[2 * g + 1]
        for sub_s, pairs in enumerate(K6_SLOTS):
            for ia, ib in pairs:
                u, v = b6[ia], b6[ib]
                h1 = first_host[(min(u, v), max(u, v))]
                h, a = (v, u) if h1 == u else (u, v)
                place_game(h, a, s_k6_h2 + sub_s)

    opt_rows, opt_tr = pol.solve_global_swaphomes(D, rows, secs=swaphomes_secs, workers=6)
    return opt_rows, opt_tr


def check_valid_and_travel(D, rows):
    n = len(rows)
    R = len(rows[0])
    v = 0
    tr = 0
    for t in range(n):
        prev = t
        run = 0
        ph = -1
        po = -1
        seen_h = set()
        seen_a = set()
        for s in range(R):
            val = rows[t][s]
            assert val != 0
            ih = 1 if val > 0 else 0
            op = abs(val) - 1
            assert op != t
            if ih:
                assert rows[op][s] == -(t + 1)
                seen_h.add(op)
                loc = t
            else:
                assert rows[op][s] == (t + 1)
                seen_a.add(op)
                loc = op
            tr += D[(prev, loc)]
            prev = loc
            if ih == ph:
                run += 1
                if run > 3:
                    v += 1
            else:
                ph = ih
                run = 1
            if op == po:
                v += 1
            po = op
        tr += D[(prev, t)]
        assert len(seen_h) == n - 1 and len(seen_a) == n - 1
    return (v == 0), v, tr


def main():
    bmap = tio.load_board_map()
    targets = [
        # n = 6m + 4 (15 Tier 1 rows!)
        "LINE10", "LINE16", "INCR16",
        "LINE22", "INCR22", "CIRC22",
        "LINE28", "INCR28", "CIRC28",
        "LINE34", "INCR34", "CIRC34",
        "LINE40", "INCR40", "CIRC40",
        # n = 6m (14 Tier 1 rows!)
        "LINE12", "INCR12",
        "LINE18", "INCR18",
        "LINE24", "INCR24", "CIRC24", "BRA24",
        "LINE30", "INCR30", "CIRC30",
        "LINE36", "INCR36", "CIRC36",
    ]
    print(f"{'Instance':8s} {'n':>2s} {'Type':8s} | {'ILB':>7s} {'TargetUB':>8s} | {'t=0 SC':>8s} {'Valid':>5s} | {'vs UB':>9s} {'vs ILB':>8s} | {'sec':>5s}", flush=True)
    print("-" * 92, flush=True)
    for name in targets:
        t0 = time.time()
        bi = bmap[name]
        n = bi["n"]
        I = tio.TC.load(tio.inst_xml_path(name))
        D = I["D"]
        if (n - 4) % 6 == 0:
            kind = "K4-Apex"
            ap = 0 if name.startswith("INCR") else (n // 2 if name.startswith("LINE") else 0)
            rows, tr = build_k4_apex(D, n, apex_pos=ap, sh_h2=1, swaphomes_secs=8.0)
        else:
            kind = "K6-Blk"
            rows, tr = build_k6_block(D, n, sh_h2=1, swaphomes_secs=8.0)
        ok, vcnt, tr = check_valid_and_travel(D, rows)
        ub = bi["target_ub"]
        ilb = bi["eff_lb"]
        el = time.time() - t0
        vs_ub = 100.0 * (tr - ub) / ub
        vs_ilb = 100.0 * (tr - ilb) / ilb
        mark = " ***WIN***" if (ok and tr < ub) else (f" (v={vcnt})" if not ok else "")
        print(f"{name:8s} {n:2d} {kind:8s} | {ilb:7d} {ub:8d} | {tr:8d} {str(ok):>5s} | {vs_ub:+8.2f}% {vs_ilb:+7.2f}% | {el:5.1f}s{mark}", flush=True)


if __name__ == "__main__":
    main()
