"""
TTP 87-Instance Mathematical Board Triage (`scans/2026-11-28-ttp-charlie/board_triage.py`)
Read-only analysis of `board.json`, `raw/inst/`, `raw/hist/`, and scalar trip/break stats of `raw/sol/`.
Computes the Exact Independent Team-Tour Lower Bound (`ILB` via exact 1D DP + vectorized HiGHS `<=3`-city
set partitioning across 6 workers) for all 87 open classic TTP instances.
"""
from concurrent.futures import ProcessPoolExecutor
import json
import math
import os
import re
import sys
import time
import numpy as np
from scipy.optimize import LinearConstraint, milp
from scipy.sparse import csc_matrix

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
SCOUT_DIR = os.path.join(os.path.dirname(CHARLIE_DIR), "2026-11-28-ttp-scout")
sys.path.insert(0, os.path.join(SCOUT_DIR, "code"))
import ttp_check as TC  # noqa: E402


def classify_group(row):
    name = row["name"]
    n = row["teams"]
    w = row["winner"]
    if row["lit"] is not None and row["lit"] < row["ub"]:
        return "G4_LitBar"
    if name.startswith("CON") or name in ("LINE6", "LINE8", "INCR6", "INCR8"):
        return "G5_TinyCON"
    if "Frohner" in w:
        return "G3_FrohnerBeam"
    if (name.startswith("LINE") and n >= 10) or (name.startswith("INCR") and n >= 10) or (name.startswith("CIRC") and n >= 22):
        return "G1_Untouched"
    return "G2_VanBulckOther"


def parse_hist(path):
    txt = open(path, encoding="utf-8", errors="ignore").read()
    parts = txt.split("Overview bounds")
    sol_part = parts[0].split("Overview solutions")[-1] if "Overview solutions" in parts[0] else ""
    rows = re.findall(r"<tr>\s*<th[^>]*>(.*?)</th>\s*<td>(.*?)</td>\s*<td>.*?([0-9]+)\).*?</td>\s*</tr>", sol_part, re.S)
    clean = [(d.strip(), re.sub(r"<.*?>", "", c).strip(), int(v)) for d, c, v in rows]
    b_rows = []
    if len(parts) > 1:
        b_rows = re.findall(r"<tr>\s*<th[^>]*>(.*?)</th>\s*<td>(.*?)</td>\s*<td>.*?([0-9]+)\).*?</td>\s*</tr>", parts[1], re.S)
    b_clean = [(d.strip(), re.sub(r"<.*?>", "", c).strip(), int(v)) for d, c, v in b_rows]
    return clean, b_clean


def is_1d_line(D_mat: np.ndarray) -> bool:
    x = D_mat[0, :]
    if not np.all(np.diff(x) >= 0):
        return False
    return bool(np.all(D_mat == np.abs(x[:, None] - x[None, :])))


def exact_team_ilb_1d(n: int, D_mat: np.ndarray, t: int) -> int:
    L = list(range(0, t))
    R = list(range(n - 1, t, -1))
    cost = 0
    while len(L) >= 3:
        cost += 2 * int(D_mat[t, L[0]])
        L = L[3:]
    while len(R) >= 3:
        cost += 2 * int(D_mat[t, R[0]])
        R = R[3:]
    rem = L + R
    if not rem:
        return cost
    m = len(rem)
    dp = [10**18] * (1 << m)
    dp[0] = 0
    trip_c = {}
    for mask in range(1, 1 << m):
        if mask.bit_count() > 3:
            continue
        pts = [rem[i] for i in range(m) if (mask >> i) & 1]
        mn_p, mx_p = min(pts + [t]), max(pts + [t])
        trip_c[mask] = 2 * int(D_mat[mn_p, mx_p])
    for mask in range(1 << m):
        if dp[mask] >= 10**18:
            continue
        rem_bits = ((1 << m) - 1) ^ mask
        if rem_bits == 0:
            continue
        low = rem_bits & -rem_bits
        sub = rem_bits
        while sub:
            if (sub & low) and sub.bit_count() <= 3:
                nv = dp[mask] + trip_c[sub]
                if nv < dp[mask | sub]:
                    dp[mask | sub] = nv
            sub = (sub - 1) & rem_bits
    return cost + dp[(1 << m) - 1]


def exact_team_ilb(n: int, D_mat: np.ndarray, t: int) -> int:
    others = np.array([j for j in range(n) if j != t], dtype=np.int32)
    m = len(others)
    d_sub = D_mat[np.ix_(others, others)]
    dt = D_mat[t, others]
    td = D_mat[others, t]

    r1 = np.arange(m, dtype=np.int32)
    c1 = np.arange(m, dtype=np.int32)
    cost1 = dt + td

    i1, i2 = np.triu_indices(m, k=1)
    n2 = len(i1)
    cost2 = np.minimum(dt[i1] + d_sub[i1, i2] + td[i2], dt[i2] + d_sub[i2, i1] + td[i1])
    r2 = np.concatenate([i1, i2]).astype(np.int32)
    c2 = np.tile(np.arange(m, m + n2, dtype=np.int32), 2)

    idx = np.arange(m, dtype=np.int32)
    g1, g2, g3 = np.meshgrid(idx, idx, idx, indexing="ij")
    sel = (g1 < g2) & (g2 < g3)
    k1, k2, k3 = g1[sel], g2[sel], g3[sel]
    n3 = len(k1)
    cost3 = np.minimum.reduce([
        dt[k1] + d_sub[k1, k2] + d_sub[k2, k3] + td[k3],
        dt[k1] + d_sub[k1, k3] + d_sub[k3, k2] + td[k2],
        dt[k2] + d_sub[k2, k1] + d_sub[k1, k3] + td[k3],
        dt[k2] + d_sub[k2, k3] + d_sub[k3, k1] + td[k1],
        dt[k3] + d_sub[k3, k1] + d_sub[k1, k2] + td[k2],
        dt[k3] + d_sub[k3, k2] + d_sub[k2, k1] + td[k1],
    ])
    r3 = np.concatenate([k1, k2, k3]).astype(np.int32)
    c3 = np.tile(np.arange(m + n2, m + n2 + n3, dtype=np.int32), 3)

    tot_cols = m + n2 + n3
    rows_all = np.concatenate([r1, r2, r3])
    cols_all = np.concatenate([c1, c2, c3])
    c_vec = np.concatenate([cost1, cost2, cost3]).astype(np.float64)

    A = csc_matrix((np.ones(len(rows_all), dtype=np.float64), (rows_all, cols_all)), shape=(m, tot_cols))
    res = milp(
        c=c_vec,
        integrality=np.ones(tot_cols, dtype=np.int8),
        constraints=LinearConstraint(A, np.ones(m), np.ones(m)),
        options={"disp": False},
    )
    assert res.success, f"MILP failed for n={n}, t={t}: {res.message}"
    return int(round(res.fun))


def sol_scalar_stats(I, games):
    n = len(I["teams"])
    R = len(I["slots"])
    ha = [[None] * R for _ in range(n)]
    for h, a, s in games:
        ha[h][s] = "H"
        ha[a][s] = "A"
    trip_lens = {1: 0, 2: 0, 3: 0}
    breaks = 0
    for t in range(n):
        cur_a = 0
        for s in range(R):
            if s > 0 and ha[t][s] == ha[t][s - 1]:
                breaks += 1
            if ha[t][s] == "A":
                cur_a += 1
            else:
                if cur_a > 0:
                    trip_lens[cur_a] = trip_lens.get(cur_a, 0) + 1
                    cur_a = 0
        if cur_a > 0:
            trip_lens[cur_a] = trip_lens.get(cur_a, 0) + 1
    tot_trips = sum(trip_lens.values())
    min_trips = n * math.ceil((n - 1) / 3)
    return {
        "tot_trips": tot_trips,
        "min_trips": min_trips,
        "excess_trips": tot_trips - min_trips,
        "t1": trip_lens.get(1, 0),
        "t2": trip_lens.get(2, 0),
        "t3": trip_lens.get(3, 0),
        "breaks": breaks,
    }


def analyze_one(r):
    name = r["name"]
    n = r["teams"]
    inst_path = os.path.join(SCOUT_DIR, "raw", "inst", f"{name}.xml")
    sol_path = os.path.join(SCOUT_DIR, "raw", "sol", f"{name}.xml")
    hist_path = os.path.join(SCOUT_DIR, "raw", "hist", f"{name}.html")

    I = TC.load(inst_path)
    D_mat = np.zeros((n, n), dtype=np.int64)
    for (i, j), d in I["D"].items():
        D_mat[i, j] = d

    tri_ok = bool(np.all(D_mat <= (D_mat[:, :, None] + D_mat[None, :, :]).min(axis=1)))
    line_1d = is_1d_line(D_mat)

    if line_1d:
        ilb = sum(exact_team_ilb_1d(n, D_mat, t) for t in range(n))
    elif name.startswith("CON") or name.startswith("CIRC"):
        ilb = n * exact_team_ilb(n, D_mat, 0)
    else:
        ilb = sum(exact_team_ilb(n, D_mat, t) for t in range(n))

    hist_sols, hist_bnds = parse_hist(hist_path)
    s_stats = sol_scalar_stats(I, TC.games_of(sol_path))

    lb = r["lb"]
    ub = r["ub"]
    lit = r["lit"]
    target = r["best"]
    eff_lb = max(lb, ilb)
    return {
        "name": name,
        "group": classify_group(r),
        "n": n,
        "mod3_away": (n - 1) % 3,
        "winner": r["winner"],
        "board_lb": lb,
        "ilb": ilb,
        "eff_lb": eff_lb,
        "board_ub": ub,
        "lit_ub": lit,
        "target_ub": target,
        "board_gap": target - lb,
        "board_gap_pct": round(100.0 * (target - lb) / lb, 2),
        "eff_gap": target - eff_lb,
        "eff_gap_pct": round(100.0 * (target - eff_lb) / eff_lb, 2),
        "ub_vs_ilb_pct": round(100.0 * (ub - ilb) / ilb, 2),
        "metric": tri_ok,
        "is_1d_line": line_1d,
        "hist_n_sols": len(hist_sols),
        "hist_contribs": sorted({c for _, c, _ in hist_sols}),
        "hist_first_ub": hist_sols[0][2] if hist_sols else None,
        "hist_last_date": hist_sols[-1][0] if hist_sols else None,
        "excess_trips": s_stats["excess_trips"],
        "t1_t2_t3": [s_stats["t1"], s_stats["t2"], s_stats["t3"]],
        "breaks": s_stats["breaks"],
    }


def main():
    t0 = time.time()
    board = json.load(open(os.path.join(SCOUT_DIR, "board.json")))
    open_classic = [r for r in board if r["cls"] == "2RR, C, \u2205 | CA3, SE1 | TR" and r["open"]]
    assert len(open_classic) == 87
    with ProcessPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(analyze_one, open_classic))
    out_json = os.path.join(CHARLIE_DIR, "triage_87.json")
    open(out_json, "w").write(json.dumps(results, indent=2))
    print(f"Computed all 87 exact ILBs & triage stats in {time.time()-t0:.1f}s -> {out_json}", flush=True)


if __name__ == "__main__":
    main()
