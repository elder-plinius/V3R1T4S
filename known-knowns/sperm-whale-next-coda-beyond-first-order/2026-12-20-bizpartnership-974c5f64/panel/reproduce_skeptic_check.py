#!/usr/bin/env python3
"""
Independent reproduction of the claim in CLAIM.md, built only from
data/sperm-whale-dialogues.csv and the definitions quoted below (copied
verbatim from CLAIM.md so the implementation can be checked line by line
against its source). Standard library only.

--- Definitions (quoted from CLAIM.md) ---

Streams: rows grouped by REC, ordered by TsTo, ties in file order. Folds: sort
the distinct REC strings, the i-th goes to fold i mod 5. For held-out fold f,
the training folds are the other four.

Bin edges (per outer fold): sort the Duration of every coda in the training
folds (all rows of those RECs), n of them; edges = d[floor(k*n/5)] for
k = 1,2,3,4 (0-based index). Bin = number of edges <= Duration (0..4).

Token = (min(nClicks,10) - 1) * 5 + bin, token space of 50. Click-count-only
variant: token = (min(nClicks,10)-1)*5.

Test positions: index t >= 2 in its stream, Whale(t) != Whale(t-1), and
Whale(t) occurs at some index < t in that stream. s = token of the latest
index < t with Whale == Whale(t); o = token of t-1; lag = token of the
latest index < t-1 with Whale != Whale(t) (missing if none).

Components at a position, for its true token x (tokens use the edges of the
fold being trained or scored):
U(x) = (count of x over every coda of the fitting folds + 0.5) / (number of
those codas + 25).
C(x) = (count of x among stream indices < t + U(x)) / (t + 1).
S(x|s) = (n_S(s,x) + U(x)) / (n_S(s) + 1), counts over test positions of the
fitting folds; same form for O(x|o) and L(x|lag); a missing lag, or a
context never seen in fitting, gives U(x).
Models: M_rep = mix(U,C), M_self = mix(U,C,S), M_other = mix(U,C,O),
M_full = mix(U,C,S,O), M_lagfull = mix(U,C,S,L).

Weights per outer fold: for each training fold g, fit U, S, O, L on the
other three training folds (with the outer fold's edges) and compute
component probabilities at g's test positions; pool over the four g; EM
from uniform weights, at most 200 iterations, stop when no weight moves by
more than 1e-10. Then refit U, S, O, L on all four training folds and score
the held-out fold with those weights.

CE = mean of -log2 p(true token) over all test positions of all five
held-out folds.

Interval: resample REC groups with replacement (10,000 resamples),
statistic = sum of per-position differences in the resample divided by the
number of positions in it; percentile 2.5% and 97.5%.

--- Ambiguities resolved (see reproduce.md for discussion) ---
1. "Bin edges (per outer fold)" + "tokens use the edges of the fold being
   trained or scored" is read as: edges are computed ONCE per outer fold f
   (from f's 4-fold training union) and reused unchanged for every inner
   leave-one-fold-out step and the final refit/scoring inside that same
   outer pass. No separate inner-level edge recomputation is defined
   anywhere in CLAIM.md, so none is implemented.
2. A test position missing lag, or an S/O context value never seen while
   counting, falls back to U(x) -- this is already what the S/O/L formula
   gives when n_ctx(context)==0, so "missing" is only special-cased for L
   when lag_idx does not exist at all (no context value to look up).
3. A test position with missing lag does not contribute to any L(.|lag)
   counting bucket while it is itself part of a fitting set (it has no lag
   context to be counted under), but it is still scored normally (via
   U(x)) when it appears as a scoring position for M_lagfull.
4. REC sort for fold assignment uses plain Python string ordering.
5. Bootstrap resampling universe = the distinct RECs that contain at least
   one test position (RECs with zero qualifying positions neither add to
   the numerator nor the denominator, so including or excluding them from
   the draw universe only changes the effective within-resample dilution,
   not the quantity being estimated; we use the REC groups that actually
   carry data).
"""

import csv
import math
import random
import sys
import time
from collections import Counter, defaultdict

CSV_PATH = "data/sperm-whale-dialogues.csv"
TOKEN_SPACE = 50
N_FOLDS = 5


def load_rows(path):
    rows = []
    with open(path, newline="") as f:
        r = csv.DictReader(f)
        for i, row in enumerate(r):
            rows.append(
                {
                    "i": i,
                    "REC": row["REC"],
                    "nClicks": int(row["nClicks"]),
                    "Duration": float(row["Duration"]),
                    "Whale": row["Whale"],
                    "TsTo": float(row["TsTo"]),
                }
            )
    return rows


def build_streams(rows):
    """REC -> list of row indices (into `rows`), ordered by TsTo, ties in file order."""
    by_rec = defaultdict(list)
    for row in rows:
        by_rec[row["REC"]].append(row["i"])
    streams = {}
    for rec, idxs in by_rec.items():
        streams[rec] = sorted(idxs, key=lambda i: rows[i]["TsTo"])  # stable sort -> ties keep file order
    return streams


def build_folds(streams):
    recs_sorted = sorted(streams.keys())
    fold_of_rec = {rec: i % N_FOLDS for i, rec in enumerate(recs_sorted)}
    recs_by_fold = defaultdict(list)
    for rec, f in fold_of_rec.items():
        recs_by_fold[f].append(rec)
    return fold_of_rec, recs_by_fold


class Position:
    __slots__ = ("REC", "t", "true_row", "s_row", "o_row", "lag_row")

    def __init__(self, REC, t, true_row, s_row, o_row, lag_row):
        self.REC = REC
        self.t = t
        self.true_row = true_row
        self.s_row = s_row
        self.o_row = o_row
        self.lag_row = lag_row


def build_test_positions(rows, streams):
    positions = []
    for rec, stream in streams.items():
        L = len(stream)
        whales = [rows[i]["Whale"] for i in stream]
        for t in range(2, L):
            if whales[t] == whales[t - 1]:
                continue
            s_idx = None
            for idx in range(t - 1, -1, -1):
                if whales[idx] == whales[t]:
                    s_idx = idx
                    break
            if s_idx is None:
                continue  # not a test position: Whale(t) never occurred before t
            lag_idx = None
            for idx in range(t - 2, -1, -1):
                if whales[idx] != whales[t]:
                    lag_idx = idx
                    break
            positions.append(
                Position(
                    rec,
                    t,
                    stream[t],
                    stream[s_idx],
                    stream[t - 1],
                    stream[lag_idx] if lag_idx is not None else None,
                )
            )
    return positions


def compute_edges(rows, training_row_idxs):
    durations = sorted(rows[i]["Duration"] for i in training_row_idxs)
    n = len(durations)
    edges = [durations[math.floor(k * n / 5)] for k in (1, 2, 3, 4)]
    return edges


def make_main_token_fn(rows, edges):
    tok = [0] * len(rows)
    for row in rows:
        b = sum(1 for e in edges if e <= row["Duration"])
        tok[row["i"]] = (min(row["nClicks"], 10) - 1) * 5 + b
    return tok


def make_cc_token_fn(rows):
    tok = [0] * len(rows)
    for row in rows:
        tok[row["i"]] = (min(row["nClicks"], 10) - 1) * 5
    return tok


def compute_U(fitting_row_idxs, tok):
    counts = Counter(tok[i] for i in fitting_row_idxs)
    total = len(fitting_row_idxs)
    return [(counts.get(x, 0) + 0.5) / (total + 25) for x in range(TOKEN_SPACE)]


def compute_ctx_counts(fitting_positions, ctx_of, true_of):
    n_ctx_x = defaultdict(lambda: [0] * TOKEN_SPACE)
    n_ctx = defaultdict(int)
    for p in fitting_positions:
        c = ctx_of(p)
        if c is None:
            continue
        x = true_of(p)
        n_ctx_x[c][x] += 1
        n_ctx[c] += 1
    return n_ctx_x, n_ctx


def ctx_prob(x, c, n_ctx_x, n_ctx, U):
    if c is None:
        return U[x]
    nx = n_ctx_x[c][x] if c in n_ctx_x else 0
    n = n_ctx.get(c, 0)
    return (nx + U[x]) / (n + 1)


def eval_components(scoring_positions, fitting_row_idxs, fitting_positions, tok, streams, need):
    U = compute_U(fitting_row_idxs, tok)
    n_s_x = n_s = n_o_x = n_o = n_l_x = n_l = None
    if "S" in need:
        n_s_x, n_s = compute_ctx_counts(fitting_positions, lambda p: tok[p.s_row], lambda p: tok[p.true_row])
    if "O" in need:
        n_o_x, n_o = compute_ctx_counts(fitting_positions, lambda p: tok[p.o_row], lambda p: tok[p.true_row])
    if "L" in need:
        n_l_x, n_l = compute_ctx_counts(
            fitting_positions,
            lambda p: (tok[p.lag_row] if p.lag_row is not None else None),
            lambda p: tok[p.true_row],
        )
    out = {}
    for p in scoring_positions:
        x = tok[p.true_row]
        entry = {"U": U[x]}
        if "C" in need:
            stream = streams[p.REC]
            cnt = sum(1 for idx in range(p.t) if tok[stream[idx]] == x)
            entry["C"] = (cnt + U[x]) / (p.t + 1)
        if "S" in need:
            entry["S"] = ctx_prob(x, tok[p.s_row], n_s_x, n_s, U)
        if "O" in need:
            entry["O"] = ctx_prob(x, tok[p.o_row], n_o_x, n_o, U)
        if "L" in need:
            lag_c = tok[p.lag_row] if p.lag_row is not None else None
            entry["L"] = U[x] if lag_c is None else ctx_prob(x, lag_c, n_l_x, n_l, U)
        out[id(p)] = entry
    return out


def em_fit_weights(pooled_entries, components, max_iter=200, tol=1e-10):
    k = len(components)
    w = [1.0 / k] * k
    P = [[e[c] for c in components] for e in pooled_entries]
    n = len(P)
    for _ in range(max_iter):
        new_w = [0.0] * k
        for row in P:
            denom = sum(w[i] * row[i] for i in range(k))
            for i in range(k):
                new_w[i] += w[i] * row[i] / denom
        new_w = [v / n for v in new_w]
        diff = max(abs(new_w[i] - w[i]) for i in range(k))
        w = new_w
        if diff <= tol:
            break
    return dict(zip(components, w))


MODEL_COMPONENTS = {
    "rep": ["U", "C"],
    "self": ["U", "C", "S"],
    "other": ["U", "C", "O"],
    "full": ["U", "C", "S", "O"],
    "lagfull": ["U", "C", "S", "L"],
}


def run_pipeline(rows, streams, fold_of_rec, recs_by_fold, positions, tok_builder, models):
    """tok_builder(f) -> token array for outer fold f (list indexed by row id).
    Returns dict model_name -> dict pos_id -> probability, plus the pos objects by id."""
    pos_by_fold = defaultdict(list)
    for p in positions:
        pos_by_fold[fold_of_rec[p.REC]].append(p)

    final_probs = {m: {} for m in models}

    for f in range(N_FOLDS):
        tok = tok_builder(f)
        held_recs = set(recs_by_fold[f])
        training_recs = set(streams.keys()) - held_recs
        training_rows = [row["i"] for row in rows if row["REC"] in training_recs]
        held_positions = pos_by_fold[f]
        training_positions = [p for ff in range(N_FOLDS) if ff != f for p in pos_by_fold[ff]]

        for model in models:
            need = MODEL_COMPONENTS[model]

            # --- Step 4: inner leave-one-training-fold-out pooling for EM weights ---
            pooled = []
            for g in range(N_FOLDS):
                if g == f:
                    continue
                g_recs = set(recs_by_fold[g])
                fs_recs = training_recs - g_recs
                fs_rows = [row["i"] for row in rows if row["REC"] in fs_recs]
                fs_positions = [p for p in training_positions if p.REC in fs_recs]
                scoring_g = [p for p in training_positions if p.REC in g_recs]
                res = eval_components(scoring_g, fs_rows, fs_positions, tok, streams, need)
                for p in scoring_g:
                    pooled.append(res[id(p)])
            weights = em_fit_weights(pooled, need)

            # --- Step 5: refit on full training set, score held-out fold ---
            res_held = eval_components(held_positions, training_rows, training_positions, tok, streams, need)
            for p in held_positions:
                e = res_held[id(p)]
                prob = sum(weights[c] * e[c] for c in need)
                final_probs[model][(p.REC, p.t)] = prob

    return final_probs


def ce(probs_by_posid, positions):
    vals = [-math.log2(probs_by_posid[(p.REC, p.t)]) for p in positions]
    return sum(vals) / len(vals), vals


def percentile(sorted_vals, pct):
    n = len(sorted_vals)
    if n == 1:
        return sorted_vals[0]
    idx = pct / 100 * (n - 1)
    lo = math.floor(idx)
    hi = math.ceil(idx)
    if lo == hi:
        return sorted_vals[int(lo)]
    frac = idx - lo
    return sorted_vals[int(lo)] * (1 - frac) + sorted_vals[int(hi)] * frac


def rec_group_bootstrap(diff_by_rec, n_resamples=10000, seed=777):
    recs = [r for r, vals in diff_by_rec.items() if vals]
    rng = random.Random(seed)
    m = len(recs)
    stats = []
    for _ in range(n_resamples):
        total = 0.0
        count = 0
        for _ in range(m):
            r = recs[rng.randrange(m)]
            vals = diff_by_rec[r]
            total += sum(vals)
            count += len(vals)
        stats.append(total / count)
    stats.sort()
    return percentile(stats, 2.5), percentile(stats, 97.5)


def main():
    t0 = time.time()
    rows = load_rows(CSV_PATH)
    streams = build_streams(rows)
    fold_of_rec, recs_by_fold = build_folds(streams)
    positions = build_test_positions(rows, streams)
    print(f"n_rows={len(rows)} n_recs={len(streams)} n_test_positions={len(positions)}")

    def main_tok_builder(f):
        held_recs = set(recs_by_fold[f])
        training_recs = set(streams.keys()) - held_recs
        training_rows = [row["i"] for row in rows if row["REC"] in training_recs]
        edges = compute_edges(rows, training_rows)
        return make_main_token_fn(rows, edges)

    cc_tok = make_cc_token_fn(rows)

    def cc_tok_builder(f):
        return cc_tok

    main_models = ["rep", "self", "other", "full", "lagfull"]
    probs_main = run_pipeline(rows, streams, fold_of_rec, recs_by_fold, positions, main_tok_builder, main_models)

    cc_models = ["self", "full"]
    probs_cc = run_pipeline(rows, streams, fold_of_rec, recs_by_fold, positions, cc_tok_builder, cc_models)

    ces = {}
    per_pos_vals = {}
    for m in main_models:
        c, vals = ce(probs_main[m], positions)
        ces[m] = c
        per_pos_vals[m] = vals
    cc_ces = {}
    cc_per_pos_vals = {}
    for m in cc_models:
        c, vals = ce(probs_cc[m], positions)
        cc_ces[m] = c
        cc_per_pos_vals[m] = vals

    G = ces["self"] - ces["full"]
    lag_diff = ces["lagfull"] - ces["full"]
    G_cc = cc_ces["self"] - cc_ces["full"]

    print(f"n_test_positions = {len(positions)}")
    print(f"CE(M_rep)     = {ces['rep']:.6f}")
    print(f"CE(M_self)    = {ces['self']:.6f}")
    print(f"CE(M_other)   = {ces['other']:.6f}")
    print(f"CE(M_full)    = {ces['full']:.6f}")
    print(f"CE(M_lagfull) = {ces['lagfull']:.6f}")
    print(f"G = CE(M_self) - CE(M_full) = {G:.6f}")
    print(f"CE(M_lagfull) - CE(M_full) = {lag_diff:.6f}")
    print(f"click-count-only CE(M_self) = {cc_ces['self']:.6f}")
    print(f"click-count-only CE(M_full) = {cc_ces['full']:.6f}")
    print(f"click-count-only G = {G_cc:.6f}")

    # Per-position diffs grouped by REC, for bootstrap
    diff_by_rec_G = defaultdict(list)
    diff_by_rec_lag = defaultdict(list)
    for i, p in enumerate(positions):
        d = -math.log2(probs_main["self"][(p.REC, p.t)]) - (-math.log2(probs_main["full"][(p.REC, p.t)]))
        diff_by_rec_G[p.REC].append(d)
        dl = -math.log2(probs_main["lagfull"][(p.REC, p.t)]) - (-math.log2(probs_main["full"][(p.REC, p.t)]))
        diff_by_rec_lag[p.REC].append(dl)
    diff_by_rec_cc = defaultdict(list)
    for p in positions:
        dc = -math.log2(probs_cc["self"][(p.REC, p.t)]) - (-math.log2(probs_cc["full"][(p.REC, p.t)]))
        diff_by_rec_cc[p.REC].append(dc)

    lo_g, hi_g = rec_group_bootstrap(diff_by_rec_G, seed=777)
    lo_l, hi_l = rec_group_bootstrap(diff_by_rec_lag, seed=777)
    lo_c, hi_c = rec_group_bootstrap(diff_by_rec_cc, seed=777)

    print(f"bootstrap G 95% interval = [{lo_g:.6f}, {hi_g:.6f}]")
    print(f"bootstrap lag-diff 95% interval = [{lo_l:.6f}, {hi_l:.6f}]")
    print(f"bootstrap click-count-only G 95% interval = [{lo_c:.6f}, {hi_c:.6f}]")

    # Compare with object/per_position_probs.csv
    ref = {}
    with open("object/per_position_probs.csv", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            ref[(row["rec"], int(row["t"]))] = {
                "p_rep": float(row["p_rep"]),
                "p_self": float(row["p_self"]),
                "p_other": float(row["p_other"]),
                "p_full": float(row["p_full"]),
            }
    max_abs = {"p_self": 0.0, "p_full": 0.0, "p_rep": 0.0, "p_other": 0.0}
    n_matched = 0
    n_missing = 0
    for p in positions:
        key = (p.REC, p.t)
        if key not in ref:
            n_missing += 1
            continue
        n_matched += 1
        max_abs["p_self"] = max(max_abs["p_self"], abs(probs_main["self"][key] - ref[key]["p_self"]))
        max_abs["p_full"] = max(max_abs["p_full"], abs(probs_main["full"][key] - ref[key]["p_full"]))
        max_abs["p_rep"] = max(max_abs["p_rep"], abs(probs_main["rep"][key] - ref[key]["p_rep"]))
        max_abs["p_other"] = max(max_abs["p_other"], abs(probs_main["other"][key] - ref[key]["p_other"]))

    print(f"per_position_probs.csv rows = {len(ref)}; matched on (rec,t) = {n_matched}; missing = {n_missing}")
    print(f"max_abs_diff p_self  = {max_abs['p_self']:.9f}")
    print(f"max_abs_diff p_full  = {max_abs['p_full']:.9f}")
    print(f"max_abs_diff p_rep   = {max_abs['p_rep']:.9f}")
    print(f"max_abs_diff p_other = {max_abs['p_other']:.9f}")

    print(f"elapsed = {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
