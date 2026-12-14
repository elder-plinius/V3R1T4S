#!/opt/homebrew/bin/python3.11
"""
Skeptic 1 (Independent Catalog & Monte Carlo Reproducer)
Target: chime-frb-cat2-hidden-repeater (FRB20200511C + FRB20211128E)

Standalone from-scratch verification:
1. Independently download CHIME/FRB Catalog 2 CSV, verify SHA-256 and exact rows
   for FRB20200511C and FRB20211128E, and check Criteria (1) and (2).
2. Run an independent 30,000-trial full-catalog shuffled-sky Monte Carlo over all
   N = 3,187 clean finite one-offs (5,076,891 pairs), preserving CHIME's exact
   declination exposure map and shuffling RA uniformly in [0, 360) + permuting
   (DM, DM_err) jointly.
3. Evaluate post-trials FAP across:
   - 9 KDE bandwidth combinations: bw_dm in {25, 35, 60} x bw_dec in {2, 3, 5}
   - Intrinsic DM scatter sensitivity: sigma_dm_int in {0.0, 0.5, 1.0}
   - 3 pure empirical non-KDE local-density estimators:
       * Histogram (dm_bin=100, dec_bin=5)
       * Histogram (dm_bin=200, dec_bin=10)
       * Adaptive 1D k-Nearest-Neighbor (k_dm=20, k_dec=50)
   - Density-free geometric / chi2 statistics:
       * Joint (sep <= sep_obs AND |dDM| <= ddm_obs)
       * Non-tuned rounded box (sep <= 0.01 deg AND |dDM| <= 0.5 pc/cm^3)
       * Volume (sep^2 * |dDM| <= vol_obs)
       * 3D chi2 <= chi2_obs
"""

import hashlib
import json
import math
import os
import time
import urllib.request
import numpy as np
import pandas as pd
from scipy.stats import beta as beta_dist

CATALOG_URL = "https://assets.chime-frb.ca/catalogs/catalog2/releases/20251231/data/chimefrbcat2.csv"
EXPECTED_SHA256 = "5108ada779d279a2547d9f9e73ae25bfdd40d8496d6ba7255ec29c6629057a48"
WORKDIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(WORKDIR, "chimefrbcat2.csv")
OUT_JSON = os.path.join(WORKDIR, "skeptic1_results.json")

N_TRIALS = 30000
MC_SEED = 20261210


def clopper_pearson_upper(k, n, alpha=0.05):
    if k == n:
        return 1.0
    return float(beta_dist.ppf(1.0 - alpha, k + 1, n - k))


def download_and_verify():
    if not os.path.exists(CSV_PATH):
        print(f"Downloading {CATALOG_URL} -> {CSV_PATH} ...")
        urllib.request.urlretrieve(CATALOG_URL, CSV_PATH)
    with open(CSV_PATH, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    match = (sha == EXPECTED_SHA256)
    print(f"SHA-256: {sha} (matches claim: {match})")
    return sha, match


def build_kde_1d_grid(samples, bw, x_min, x_max, n_grid=4001):
    """Precompute 1D Gaussian KDE on a fine grid for fast linear interpolation."""
    grid = np.linspace(x_min, x_max, n_grid)
    # Chunked evaluation to keep memory small
    vals = np.zeros(n_grid, dtype=np.float64)
    inv_bw = 1.0 / bw
    norm = 1.0 / (len(samples) * math.sqrt(2.0 * math.pi) * bw)
    chunk = 512
    for start in range(0, n_grid, chunk):
        end = min(start + chunk, n_grid)
        z = (grid[start:end, None] - samples[None, :]) * inv_bw
        vals[start:end] = np.sum(np.exp(-0.5 * z * z), axis=1) * norm
    return grid, vals


def build_hist_density(samples, bin_width, x_min, x_max):
    """Pure empirical histogram density (no KDE)."""
    edges = np.arange(math.floor(x_min / bin_width) * bin_width,
                      math.ceil(x_max / bin_width) * bin_width + bin_width,
                      bin_width, dtype=np.float64)
    counts, edges = np.histogram(samples, bins=edges)
    # Empirical density = count / (N * bin_width); floor empty bins at 0.5 / (N * bin_width)
    dens = np.maximum(counts.astype(np.float64), 0.5) / (len(samples) * bin_width)
    return edges, dens


def eval_hist_density(x, edges, dens):
    idx = np.searchsorted(edges, x, side="right") - 1
    idx = np.clip(idx, 0, len(dens) - 1)
    return dens[idx]


def build_knn_1d_grid(samples, k, x_min, x_max, n_grid=4001):
    """Pure empirical adaptive 1D k-nearest-neighbor local density (no KDE)."""
    s_sorted = np.sort(samples)
    n = len(s_sorted)
    grid = np.linspace(x_min, x_max, n_grid)
    vals = np.empty(n_grid, dtype=np.float64)
    for idx, x in enumerate(grid):
        # Find k-th nearest neighbor distance in 1D
        d = np.abs(s_sorted - x)
        rk = np.partition(d, k - 1)[k - 1]
        # Avoid zero radius if duplicate values
        rk = max(rk, 1e-6)
        vals[idx] = k / (2.0 * n * rk)
    return grid, vals


def main():
    t0 = time.time()
    sha, sha_match = download_and_verify()

    df = pd.read_csv(CSV_PATH)
    print(f"Total catalog rows: {len(df)}")

    # Verify exact rows for FRB20200511C and FRB20211128E
    pair_names = ["FRB20200511C", "FRB20211128E"]
    rows = {}
    for name in pair_names:
        sub = df[df["tns_name"] == name]
        assert len(sub) == 1, f"Expected 1 row for {name}, got {len(sub)}"
        r = sub.iloc[0]
        rows[name] = {
            "event_id": int(r["event_id"]),
            "mjd_400": float(r["mjd_400"]),
            "ra": float(r["ra"]),
            "ra_err": float(r["ra_err"]),
            "dec": float(r["dec"]),
            "dec_err": float(r["dec_err"]),
            "dm_fitb": float(r["dm_fitb"]),
            "dm_fitb_err": float(r["dm_fitb_err"]),
            "dm_exc_ne2001": float(r["dm_exc_ne2001"]),
            "dm_exc_ymw16": float(r["dm_exc_ymw16"]),
            "width_fitb_ms": float(r["width_fitb"]) * 1e3,
            "width_fitb_err_ms": float(r["width_fitb_err"]) * 1e3,
            "low_freq": float(r["low_freq"]),
            "high_freq": float(r["high_freq"]),
            "peak_freq": float(r["peak_freq"]),
            "sp_run": float(r["sp_run"]),
            "sp_run_err": float(r["sp_run_err"]),
            "scat_time": float(r["scat_time"]),
            "sidelobe_flag": int(r["sidelobe_flag"]),
            "excluded_flag": int(r["excluded_flag"]),
            "repeater_name": "" if pd.isna(r["repeater_name"]) else str(r["repeater_name"]),
            "sub_num": int(r["sub_num"]),
        }

    r1, r2 = rows["FRB20200511C"], rows["FRB20211128E"]
    dec_mean = 0.5 * (r1["dec"] + r2["dec"])
    dm_mean = 0.5 * (r1["dm_fitb"] + r2["dm_fitb"])
    dra_raw = abs(r1["ra"] - r2["ra"])
    if dra_raw > 180.0:
        dra_raw = 360.0 - dra_raw
    dra_cos = dra_raw * math.cos(math.radians(dec_mean))
    ddec = abs(r1["dec"] - r2["dec"])
    ang_sep_deg = math.hypot(dra_cos, ddec)
    ddm = abs(r1["dm_fitb"] - r2["dm_fitb"])

    s_ra = math.hypot(r1["ra_err"], r2["ra_err"])
    s_dec = math.hypot(r1["dec_err"], r2["dec_err"])
    s_dm_stat = math.hypot(r1["dm_fitb_err"], r2["dm_fitb_err"])

    crit1_ra_thresh = 1.96 * s_ra
    crit1_dec_thresh = 1.96 * s_dec
    crit2_dm_thresh = 1.96 * s_dm_stat + 2.0

    obs_vol = (ang_sep_deg ** 2) * ddm
    obs_chi2 = (dra_cos / s_ra) ** 2 + (ddec / s_dec) ** 2 + (ddm / s_dm_stat) ** 2

    print("\n--- Criterion (1) & (2) Verification ---")
    print(f"|dRA*cos(Dec)| = {dra_cos:.6f} deg ({dra_cos*3600:.2f}\") <= {crit1_ra_thresh:.4f} deg ({dra_cos/s_ra:.4f} sigma) -> {dra_cos <= crit1_ra_thresh}")
    print(f"|dDec|         = {ddec:.6f} deg ({ddec*3600:.2f}\") <= {crit1_dec_thresh:.4f} deg ({ddec/s_dec:.4f} sigma) -> {ddec <= crit1_dec_thresh}")
    print(f"Total ang sep  = {ang_sep_deg:.6f} deg ({ang_sep_deg*3600:.2f}\")")
    print(f"|dDM_fitb|     = {ddm:.6f} pc/cm^3 <= {crit2_dm_thresh:.4f} pc/cm^3 ({ddm/s_dm_stat:.4f} sigma) -> {ddm <= crit2_dm_thresh}")
    print(f"obs_vol = {obs_vol:.6e}, obs_chi2 = {obs_chi2:.6f}")

    # Filter clean finite one-offs
    sub0 = df[df["sub_num"] == 0]
    no_rep = sub0[sub0["repeater_name"].isna() | (sub0["repeater_name"].astype(str).str.strip() == "")]
    clean_all = no_rep[(no_rep["sidelobe_flag"] == 0) & (no_rep["excluded_flag"] == 0)]
    clean = clean_all.dropna(subset=["ra", "dec", "dm_fitb", "ra_err", "dec_err", "dm_fitb_err"]).copy()
    clean = clean[(clean["ra_err"] > 0) & (clean["dec_err"] > 0) & (clean["dm_fitb_err"] > 0)].reset_index(drop=True)

    N = len(clean)
    n_pairs_total = N * (N - 1) // 2
    print(f"\nClean one-offs (sub_num=0, no repeater_name, sidelobe=0, excluded=0): {len(clean_all)}")
    print(f"Clean finite one-offs (finite ra,dec,dm_fitb & errs > 0): N = {N} ({n_pairs_total:,} pairs)")

    ra = clean["ra"].values.astype(np.float64)
    dec = clean["dec"].values.astype(np.float64)
    dm = clean["dm_fitb"].values.astype(np.float64)
    ra_err = clean["ra_err"].values.astype(np.float64)
    dec_err = clean["dec_err"].values.astype(np.float64)
    dm_err = clean["dm_fitb_err"].values.astype(np.float64)

    dm_min, dm_max = float(dm.min()), float(dm.max())
    dec_min, dec_max = float(dec.min()), float(dec.max())

    # Build all density estimators (precomputed on fine grids or histogram edges)
    print("\nBuilding density estimators (9 KDE grids + 2 Histograms + 1 kNN grid)...")
    kde_dm_grids = {}
    for bw_dm in [25, 35, 60]:
        kde_dm_grids[bw_dm] = build_kde_1d_grid(dm, float(bw_dm), dm_min - 50.0, dm_max + 50.0, n_grid=4001)

    kde_dec_grids = {}
    for bw_dec in [2, 3, 5]:
        kde_dec_grids[bw_dec] = build_kde_1d_grid(dec, float(bw_dec), dec_min - 5.0, dec_max + 5.0, n_grid=2001)

    hist100_dm = build_hist_density(dm, 100.0, dm_min, dm_max)
    hist5_dec = build_hist_density(dec, 5.0, dec_min, dec_max)

    hist200_dm = build_hist_density(dm, 200.0, dm_min, dm_max)
    hist10_dec = build_hist_density(dec, 10.0, dec_min, dec_max)

    knn_dm_grid = build_knn_1d_grid(dm, 20, dm_min - 50.0, dm_max + 50.0, n_grid=4001)
    knn_dec_grid = build_knn_1d_grid(dec, 50, dec_min - 5.0, dec_max + 5.0, n_grid=2001)

    # Define all Bayes factor configurations: (name, dm_est, dec_est, s_int)
    # dm_est / dec_est are callables taking 1D numpy array -> density array
    def make_interp(g, v):
        return lambda x: np.interp(x, g, v)

    def make_hist(e, d):
        return lambda x: eval_hist_density(x, e, d)

    bf_configs = []
    for bw_dm in [25, 35, 60]:
        for bw_dec in [2, 3, 5]:
            bf_configs.append((
                f"kde_dm{bw_dm}_dec{bw_dec}_sint1.0",
                make_interp(*kde_dm_grids[bw_dm]),
                make_interp(*kde_dec_grids[bw_dec]),
                1.0,
            ))
    # Sensitivity to intrinsic DM scatter at baseline KDE (35, 3)
    bf_configs.append(("kde_dm35_dec3_sint0.5", make_interp(*kde_dm_grids[35]), make_interp(*kde_dec_grids[3]), 0.5))
    bf_configs.append(("kde_dm35_dec3_sint0.0", make_interp(*kde_dm_grids[35]), make_interp(*kde_dec_grids[3]), 0.0))
    # Pure empirical non-KDE estimators (at baseline s_int=1.0)
    bf_configs.append(("hist_dm100_dec5_sint1.0", make_hist(*hist100_dm), make_hist(*hist5_dec), 1.0))
    bf_configs.append(("hist_dm200_dec10_sint1.0", make_hist(*hist200_dm), make_hist(*hist10_dec), 1.0))
    bf_configs.append(("knn_dm20_dec50_sint1.0", make_interp(*knn_dm_grid), make_interp(*knn_dec_grid), 1.0))

    # Compute observed logB for FRB20200511C + FRB20211128E under each config
    LOG_CONST = math.log(360.0) - 1.5 * math.log(2.0 * math.pi)
    obs_logB = {}
    obs_densities = {}
    print("\n--- Observed Pair logB Across All Estimators ---")
    for name, f_dm, f_dec, s_int in bf_configs:
        p_dm = float(f_dm(np.array([dm_mean]))[0])
        p_dec = float(f_dec(np.array([dec_mean]))[0])
        s_dm = math.sqrt(r1["dm_fitb_err"] ** 2 + r2["dm_fitb_err"] ** 2 + s_int ** 2)
        chi2 = (dra_cos / s_ra) ** 2 + (ddec / s_dec) ** 2 + (ddm / s_dm) ** 2
        lb = (LOG_CONST + math.log(math.cos(math.radians(dec_mean)))
              - math.log(s_ra * s_dec * s_dm * p_dec * p_dm) - 0.5 * chi2)
        obs_logB[name] = lb
        obs_densities[name] = {"p_dm": p_dm, "p_dec": p_dec}
        print(f"  {name:28s}: p_dm={p_dm:.3e}, p_dec={p_dec:.4f}, logB={lb:.4f} (B={math.exp(lb):.3e})")

    # Precompute fixed Declination-filtered candidate pairs
    # Because Dec, dec_err, ra_err are FIXED across all MC trials, we precompute pair geometry in Dec once!
    ii, jj = np.triu_indices(N, k=1)
    pair_ddec = np.abs(dec[ii] - dec[jj])
    pair_s_dec = np.hypot(dec_err[ii], dec_err[jj])
    # Conservative pre-filter: |dDec| <= max(8 * s_dec, 0.5 deg)
    # At 8 sigma, -0.5 * 8^2 = -32 penalty in logB, which cannot exceed obs_logB ~ 19.
    # 0.5 deg also covers any vol = sep^2 * ddm <= 3.28e-6 pair with ddm >= 1.3e-5.
    dec_mask = (pair_ddec <= np.maximum(8.0 * pair_s_dec, 0.5))
    pi = ii[dec_mask].astype(np.int32)
    pj = jj[dec_mask].astype(np.int32)
    p_ddec = pair_ddec[dec_mask]
    p_s_dec = pair_s_dec[dec_mask]
    p_s_ra = np.hypot(ra_err[pi], ra_err[pj])
    p_dec_mean = 0.5 * (dec[pi] + dec[pj])
    p_cos_dec = np.cos(np.deg2rad(p_dec_mean))
    p_ddec_chi2 = (p_ddec / p_s_dec) ** 2
    p_log_geom = LOG_CONST + np.log(p_cos_dec) - np.log(p_s_ra * p_s_dec)

    # Precompute p_dec(dec_mean) for every Dec-filtered pair for each dec estimator!
    p_log_pdec = {}
    for name, _, f_dec, _ in bf_configs:
        p_log_pdec[name] = np.log(f_dec(p_dec_mean))

    # Also check real-catalog ranking for baseline KDE (35, 3, s_int=1.0) to verify our pair is #1
    dra_real = np.abs(ra[pi] - ra[pj])
    dra_real = np.minimum(dra_real, 360.0 - dra_real) * p_cos_dec
    ddm_real = np.abs(dm[pi] - dm[pj])
    dm_m_real = 0.5 * (dm[pi] + dm[pj])
    s_dm_real = np.sqrt(dm_err[pi] ** 2 + dm_err[pj] ** 2 + 1.0)
    chi2_real = (dra_real / p_s_ra) ** 2 + p_ddec_chi2 + (ddm_real / s_dm_real) ** 2
    p_dm_real = make_interp(*kde_dm_grids[35])(dm_m_real)
    logB_real = p_log_geom - np.log(s_dm_real) - p_log_pdec["kde_dm35_dec3_sint1.0"] - np.log(p_dm_real) - 0.5 * chi2_real
    top_idx = np.argsort(logB_real)[::-1][:5]
    print("\n--- Real Catalog Top 5 Pairs (kde_dm35_dec3_sint1.0) ---")
    for rank, k_idx in enumerate(top_idx, 1):
        a, b = pi[k_idx], pj[k_idx]
        print(f"  #{rank}: {clean['tns_name'].iloc[a]} + {clean['tns_name'].iloc[b]}  logB={logB_real[k_idx]:.4f}  sep={math.hypot(dra_real[k_idx], p_ddec[k_idx]):.5f} deg  dDM={ddm_real[k_idx]:.4f}")

    print(f"\nPre-filtered Dec pairs: {len(pi):,} / {n_pairs_total:,} ({100.0*len(pi)/n_pairs_total:.2f}%)")
    print(f"Running {N_TRIALS:,} independent shuffled-sky Monte Carlo trials (seed={MC_SEED})...")

    rng = np.random.default_rng(MC_SEED)

    hits_bf = {name: 0 for name, _, _, _ in bf_configs}
    max_logB_samples = {name: [] for name, _, _, _ in bf_configs}
    hits_geom = {
        "sep_and_ddm": 0,
        "round_0p01deg_0p5dm": 0,
        "vol": 0,
        "chi2": 0,
    }

    t_mc_start = time.time()
    for trial in range(N_TRIALS):
        # Shuffle RA uniformly in [0, 360)
        ra_sim = rng.uniform(0.0, 360.0, size=N)
        # Compute |dRA * cos(Dec)| on Dec-filtered pairs
        dra_sim = np.abs(ra_sim[pi] - ra_sim[pj])
        dra_sim = np.minimum(dra_sim, 360.0 - dra_sim) * p_cos_dec

        # RA filter: |dRA*cos(Dec)| <= max(8 * s_ra, 0.5 deg)
        ra_mask = (dra_sim <= np.maximum(8.0 * p_s_ra, 0.5))
        if not np.any(ra_mask):
            continue

        idx_ra = np.nonzero(ra_mask)[0]
        si = pi[idx_ra]
        sj = pj[idx_ra]
        dra_c = dra_sim[idx_ra]
        ddec_c = p_ddec[idx_ra]
        s_ra_c = p_s_ra[idx_ra]
        s_dec_c = p_s_dec[idx_ra]
        ddec_chi2_c = p_ddec_chi2[idx_ra]
        log_geom_c = p_log_geom[idx_ra]

        # Jointly permute (dm, dm_err)
        perm = rng.permutation(N)
        dm_sim = dm[perm]
        dm_err_sim = dm_err[perm]

        ddm_c = np.abs(dm_sim[si] - dm_sim[sj])
        dm_m_c = 0.5 * (dm_sim[si] + dm_sim[sj])
        s_dm_stat_sq = dm_err_sim[si] ** 2 + dm_err_sim[sj] ** 2
        s_dm_stat_c = np.sqrt(s_dm_stat_sq)

        # Geometric / chi2 statistics
        sep_sq_c = dra_c * dra_c + ddec_c * ddec_c
        if np.any((sep_sq_c <= ang_sep_deg ** 2) & (ddm_c <= ddm)):
            hits_geom["sep_and_ddm"] += 1
        if np.any((sep_sq_c <= 0.01 ** 2) & (ddm_c <= 0.5)):
            hits_geom["round_0p01deg_0p5dm"] += 1
        if np.any((sep_sq_c * ddm_c) <= obs_vol):
            hits_geom["vol"] += 1
        chi2_stat_c = (dra_c / s_ra_c) ** 2 + ddec_chi2_c + (ddm_c / s_dm_stat_c) ** 2
        if np.any(chi2_stat_c <= obs_chi2):
            hits_geom["chi2"] += 1

        # Narrow further for Bayes factor: |dDM| <= max(8 * sqrt(s_dm_stat_sq + 1.0), 1.0)
        # Note: if |dDM| > 8 * s_dm, penalty is -32, so logB cannot reach ~19.
        dm_mask = (ddm_c <= 8.0 * np.sqrt(s_dm_stat_sq + 1.0))
        if not np.any(dm_mask):
            continue

        idx_dm = idx_ra[dm_mask]
        dra_d = dra_c[dm_mask]
        s_ra_d = s_ra_c[dm_mask]
        ddec_chi2_d = ddec_chi2_c[dm_mask]
        log_geom_d = log_geom_c[dm_mask]
        ddm_d = ddm_c[dm_mask]
        dm_m_d = dm_m_c[dm_mask]
        s_dm_stat_sq_d = s_dm_stat_sq[dm_mask]

        pos_chi2_d = (dra_d / s_ra_d) ** 2 + ddec_chi2_d

        # Cache dm densities per unique dm estimator
        dm_dens_cache = {}
        for name, f_dm, _, s_int in bf_configs:
            key_dm = id(f_dm)
            if key_dm not in dm_dens_cache:
                dm_dens_cache[key_dm] = np.log(f_dm(dm_m_d))
            log_pdm = dm_dens_cache[key_dm]

            s_dm_d = np.sqrt(s_dm_stat_sq_d + s_int * s_int)
            chi2_d = pos_chi2_d + (ddm_d / s_dm_d) ** 2
            logB_d = log_geom_d - np.log(s_dm_d) - p_log_pdec[name][idx_dm] - log_pdm - 0.5 * chi2_d
            max_lb = float(np.max(logB_d))
            if max_lb >= obs_logB[name]:
                hits_bf[name] += 1

        if (trial + 1) % 5000 == 0:
            elapsed = time.time() - t_mc_start
            print(f"  Trial {trial+1:6d}/{N_TRIALS} ({elapsed:.1f}s) | baseline KDE(35,3) hits={hits_bf['kde_dm35_dec3_sint1.0']} | hist100 hits={hits_bf['hist_dm100_dec5_sint1.0']} | knn hits={hits_bf['knn_dm20_dec50_sint1.0']}")

    elapsed_total = time.time() - t0
    print(f"\nCompleted {N_TRIALS:,} trials in {time.time() - t_mc_start:.1f}s (total {elapsed_total:.1f}s).")

    print("\n=== SUMMARY OF POST-TRIALS FAP (N_trials = %d) ===" % N_TRIALS)
    bf_summary = {}
    for name, _, _, s_int in bf_configs:
        k = hits_bf[name]
        fap = k / N_TRIALS
        ub95 = clopper_pearson_upper(k, N_TRIALS, alpha=0.05)
        bf_summary[name] = {
            "obs_logB": obs_logB[name],
            "obs_B": math.exp(obs_logB[name]),
            "p_dm": obs_densities[name]["p_dm"],
            "p_dec": obs_densities[name]["p_dec"],
            "sigma_dm_int": s_int,
            "hits": k,
            "n_trials": N_TRIALS,
            "fap": fap,
            "fap_95_upper": ub95,
            "pass_lt_1e-3": fap < 1e-3,
        }
        print(f"  {name:28s}: logB={obs_logB[name]:7.4f} | hits={k:3d}/{N_TRIALS} | FAP={fap:.6e} | 95% UB={ub95:.6e} | <1e-3: {fap < 1e-3}")

    geom_summary = {}
    print("\n--- Density-Free Geometric / Chi2 Statistics ---")
    for gname, k in hits_geom.items():
        fap = k / N_TRIALS
        ub95 = clopper_pearson_upper(k, N_TRIALS, alpha=0.05)
        geom_summary[gname] = {
            "hits": k,
            "n_trials": N_TRIALS,
            "fap": fap,
            "fap_95_upper": ub95,
            "pass_lt_1e-3": fap < 1e-3,
        }
        print(f"  {gname:28s}: hits={k:3d}/{N_TRIALS} | FAP={fap:.6e} | 95% UB={ub95:.6e} | <1e-3: {fap < 1e-3}")

    results = {
        "catalog_url": CATALOG_URL,
        "sha256": sha,
        "sha256_matches_claim": sha_match,
        "total_catalog_rows": int(len(df)),
        "clean_oneoffs_all": int(len(clean_all)),
        "clean_oneoffs_finite": int(N),
        "n_pairs_total": int(n_pairs_total),
        "mc_n_trials": N_TRIALS,
        "mc_seed": MC_SEED,
        "pair_rows": rows,
        "criteria": {
            "dra_cos_deg": dra_cos,
            "dra_cos_arcsec": dra_cos * 3600.0,
            "dra_sigma": dra_cos / s_ra,
            "dra_1p96_thresh_deg": crit1_ra_thresh,
            "ddec_deg": ddec,
            "ddec_arcsec": ddec * 3600.0,
            "ddec_sigma": ddec / s_dec,
            "ddec_1p96_thresh_deg": crit1_dec_thresh,
            "ang_sep_deg": ang_sep_deg,
            "ang_sep_arcsec": ang_sep_deg * 3600.0,
            "ddm_pc_cm3": ddm,
            "ddm_sigma": ddm / s_dm_stat,
            "ddm_thresh_pc_cm3": crit2_dm_thresh,
            "obs_vol": obs_vol,
            "obs_chi2": obs_chi2,
            "criterion1_pass": bool(dra_cos <= crit1_ra_thresh and ddec <= crit1_dec_thresh),
            "criterion2_pass": bool(ddm <= crit2_dm_thresh),
        },
        "bayes_factor_mc": bf_summary,
        "geometric_mc": geom_summary,
    }
    with open(OUT_JSON, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved full results to {OUT_JSON}")


if __name__ == "__main__":
    main()
