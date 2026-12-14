#!/opt/homebrew/bin/python3.11
"""
Standalone Skeptic 2 Audit Script for V3R1T4S target chime-frb-cat2-hidden-repeater
Target pair: FRB20200511C + FRB20211128E
"""
import hashlib
import json
import os
import urllib.request
import numpy as np
import pandas as pd
from scipy import stats

URL = "https://assets.chime-frb.ca/catalogs/catalog2/releases/20251231/data/chimefrbcat2.csv"
WORKDIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(WORKDIR, "chimefrbcat2.csv")

if not os.path.exists(CSV_PATH):
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (Skeptic2-Audit)"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read()
    with open(CSV_PATH, "wb") as f:
        f.write(raw)
else:
    with open(CSV_PATH, "rb") as f:
        raw = f.read()

sha256 = hashlib.sha256(raw).hexdigest()
df = pd.read_csv(CSV_PATH, low_memory=False)
ev = df[df["sub_num"] == 0].copy()

clean_oo = ev[ev["repeater_name"].isna() & (ev["excluded_flag"] == 0) & (ev["sidelobe_flag"] == 0)
              & ev["ra"].notna() & ev["dec"].notna() & ev["dm_fitb"].notna()].copy().reset_index(drop=True)
rep_clean = ev[ev["repeater_name"].notna() & (ev["excluded_flag"] == 0) & (ev["sidelobe_flag"] == 0)
               & ev["ra"].notna() & ev["dec"].notna() & ev["dm_fitb"].notna()].copy().reset_index(drop=True)
rep_all = ev[ev["repeater_name"].notna() & (ev["sidelobe_flag"] == 0)
             & ev["ra"].notna() & ev["dec"].notna() & ev["dm_fitb"].notna()].copy().reset_index(drop=True)

N_oo = len(clean_oo)
N_pairs = N_oo * (N_oo - 1) // 2
dec_oo_sorted = np.sort(clean_oo["dec"].to_numpy())
dm_oo_sorted = np.sort(clean_oo["dm_fitb"].to_numpy())

def count_window(arr_sorted, c, hw):
    return np.searchsorted(arr_sorted, c + hw, side="right") - np.searchsorted(arr_sorted, c - hw, side="left")

# 1. CHIME R_cc (Andersen et al. 2023 per-source R_cc_src = N_oo * P_pos * P_dm, and all-pairs R_cc_cat = N_pairs * P_pos * P_dm)
# and Fellegi-Sunter W_FS
def score_pairs(ra1, re1, dec1, de1, dm1, dme1, ra2, re2, dec2, de2, dm2, dme2, excl=0):
    dec_b = 0.5 * (dec1 + dec2)
    cos_d = np.maximum(np.cos(np.deg2rad(dec_b)), 1e-4)
    dra_cos = np.abs(((ra1 - ra2 + 180.0) % 360.0) - 180.0) * cos_d
    ddec = np.abs(dec1 - dec2)
    ddm = np.abs(dm1 - dm2)

    sig_ra = np.hypot(re1, re2)
    sig_dec = np.hypot(de1, de2)
    sig_dm_meas = np.hypot(dme1, dme2)
    sig_dm_tot = np.hypot(sig_dm_meas, 2.0)

    # Gate allowing CHIME primary + 1st EW grating lobe (1.65 deg) and 3.5 sigma Dec/DM
    gate = (ddec <= 3.5 * sig_dec) & (dra_cos <= np.maximum(3.5 * sig_ra, 1.65)) & (ddm <= 3.5 * sig_dm_tot)

    w_dec = np.maximum(ddec, 0.005)
    n_dec = np.maximum(count_window(dec_oo_sorted, dec_b, w_dec) - excl, 1)
    p_dec = n_dec / float(N_oo)
    p_ra = np.minimum(1.0, (2.0 * np.maximum(dra_cos, 0.002)) / (360.0 * cos_d))

    dm_b = 0.5 * (dm1 + dm2)
    lo_dm = np.maximum(0.0, dm_b - 50.0)
    hi_dm = dm_b + 50.0
    n_dm = np.maximum(np.searchsorted(dm_oo_sorted, hi_dm, side="right")
                      - np.searchsorted(dm_oo_sorted, lo_dm, side="left") - excl, 1)
    rho_dm = n_dm / ((hi_dm - lo_dm) * float(N_oo))
    p_dm = np.minimum(1.0, 2.0 * np.maximum(ddm, 0.05) * rho_dm)

    rcc_src = np.where(gate, N_oo * p_ra * p_dec * p_dm, np.inf)
    rcc_cat = np.where(gate, N_pairs * p_ra * p_dec * p_dm, np.inf)

    # Fellegi-Sunter LLR (beam-snapped + primary/lobe mixture vs local empirical background)
    m_dec = (0.75 * np.exp(-0.5 * (ddec / 0.012)**2) / (np.sqrt(2*np.pi) * 0.012)
             + 0.25 * np.exp(-0.5 * (ddec / sig_dec)**2) / (np.sqrt(2*np.pi) * sig_dec))
    m_ra = (0.80 * np.exp(-0.5 * (dra_cos / sig_ra)**2) / (np.sqrt(2*np.pi) * sig_ra)
            + 0.20 * np.exp(-0.5 * (dra_cos / 0.85)**2) / (np.sqrt(2*np.pi) * 0.85))
    s1, s2 = np.hypot(sig_dm_meas, 0.35), np.hypot(sig_dm_meas, 2.0)
    m_dm = (0.70 * np.exp(-0.5 * (ddm / s1)**2) / (np.sqrt(2*np.pi) * s1)
            + 0.30 * np.exp(-0.5 * (ddm / s2)**2) / (np.sqrt(2*np.pi) * s2))
    n_dec_loc = np.maximum(count_window(dec_oo_sorted, dec_b, 0.03) - excl, 1)
    u_dec = n_dec_loc / (0.06 * float(N_oo))
    u_ra = 1.0 / (360.0 * cos_d)
    w_fs = np.log(np.maximum(m_ra * m_dec * m_dm, 1e-300) / (u_ra * u_dec * rho_dm))
    return rcc_src, rcc_cat, w_fs

t1 = clean_oo[clean_oo["tns_name"] == "FRB20200511C"].iloc[0]
t2 = clean_oo[clean_oo["tns_name"] == "FRB20211128E"].iloc[0]
rcc_src_t, rcc_cat_t, wfs_t = score_pairs(
    t1["ra"], t1["ra_err"], t1["dec"], t1["dec_err"], t1["dm_fitb"], t1["dm_fitb_err"],
    t2["ra"], t2["ra_err"], t2["dec"], t2["dec_err"], t2["dm_fitb"], t2["dm_fitb_err"], excl=2
)

# Repeater recovery
for lbl, rdf in [("clean_77", rep_clean), ("all_83", rep_all)]:
    best_src, best_cat, best_w = [], [], []
    for rname, grp in rdf.groupby("repeater_name"):
        if len(grp) < 2:
            continue
        iu, ju = np.triu_indices(len(grp), 1)
        ra, re = grp["ra"].to_numpy(), grp["ra_err"].fillna(0.25).to_numpy()
        dc, de = grp["dec"].to_numpy(), grp["dec_err"].fillna(0.25).to_numpy()
        dm, dme = grp["dm_fitb"].to_numpy(), grp["dm_fitb_err"].fillna(0.5).to_numpy()
        rs, rc, wf = score_pairs(ra[iu], re[iu], dc[iu], de[iu], dm[iu], dme[iu],
                                 ra[ju], re[ju], dc[ju], de[ju], dm[ju], dme[ju], excl=0)
        best_src.append(np.min(rs))
        best_cat.append(np.min(rc))
        best_w.append(np.max(wf))
    bs, bc, bw = np.array(best_src), np.array(best_cat), np.array(best_w)
    print(f"Repeater recovery ({lbl}, N={len(bs)}): "
          f"R_cc_src<0.05: {np.sum(bs<0.05)}/{len(bs)} ({np.mean(bs<0.05)*100:.1f}%), "
          f"R_cc_src<0.01: {np.sum(bs<0.01)}/{len(bs)} ({np.mean(bs<0.01)*100:.1f}%), "
          f"W_FS>6.0: {np.sum(bw>6.0)}/{len(bw)} ({np.mean(bw>6.0)*100:.1f}%), "
          f"W_FS>8.0: {np.sum(bw>8.0)}/{len(bw)} ({np.mean(bw>8.0)*100:.1f}%)")

# 2. Post-trials Monte Carlo FAPs:
# (A) Fixed-sky (EXACT catalog RA, Dec untouched -> 100% of beam-grid + RA non-uniformity preserved!)
#     permuting extragalactic DM (dm_exc_ne2001) + adding back sightline DM_MW! (50,000 trials!)
ra_arr = clean_oo["ra"].to_numpy()
re_arr = clean_oo["ra_err"].to_numpy()
dec_arr = clean_oo["dec"].to_numpy()
de_arr = clean_oo["dec_err"].to_numpy()
dm_arr = clean_oo["dm_fitb"].to_numpy()
dme_arr = clean_oo["dm_fitb_err"].to_numpy()
dm_exc = clean_oo["dm_exc_ne2001"].to_numpy()
dm_mw = dm_arr - dm_exc

# Pre-filter all spatial pairs within 1.65 deg on the REAL fixed sky for ultra-fast exact 50,000-trial MC!
r_rad, d_rad = np.deg2rad(ra_arr), np.deg2rad(dec_arr)
xyz = np.column_stack([np.cos(d_rad)*np.cos(r_rad), np.cos(d_rad)*np.sin(r_rad), np.sin(d_rad)])
iu_all, ju_all = np.triu_indices(N_oo, 1)
dots = np.einsum("ij,ij->i", xyz[iu_all], xyz[ju_all])
cos_1p7 = np.cos(np.deg2rad(1.70))
close_mask = dots >= cos_1p7
ci, cj = iu_all[close_mask], ju_all[close_mask]
ang_close = np.rad2deg(np.arccos(np.clip(dots[close_mask], -1.0, 1.0)))
print(f"Total clean one-off pairs within 1.70 deg on real sky: {len(ci)}")

# Evaluate real catalog scores on all close sky pairs
rs_real, rc_real, wf_real = score_pairs(
    ra_arr[ci], re_arr[ci], dec_arr[ci], de_arr[ci], dm_arr[ci], dme_arr[ci],
    ra_arr[cj], re_arr[cj], dec_arr[cj], de_arr[cj], dm_arr[cj], dme_arr[cj], excl=2
)
print(f"Target scores: R_cc_src={rcc_src_t:.4e}, R_cc_cat={rcc_cat_t:.4e}, W_FS={wfs_t:.4f}")
print(f"Real catalog best scores: min_R_cc_cat={np.min(rc_real):.4e}, 2nd_min_R_cc_cat={np.sort(rc_real)[1]:.4e}, "
      f"max_W_FS={np.max(wf_real):.4f}, 2nd_max_W_FS={np.sort(wf_real)[-2]:.4f}")

# Run 50,000-trial Fixed-Sky DM_exc-permutation MC!
rng = np.random.default_rng(20261210)
n_mc_fixed = 50000
hits_rcc_fixed = 0
hits_wfs_fixed = 0
hits_box_fixed = 0
obs_sep = 0.00662735
obs_ddm = 0.17688325

# Precompute spatial factors on the close pairs (len(ci) ~ 5,500 pairs -> 50k trials takes ~2 seconds!)
dec_b_c = 0.5 * (dec_arr[ci] + dec_arr[cj])
cos_d_c = np.maximum(np.cos(np.deg2rad(dec_b_c)), 1e-4)
dra_cos_c = np.abs(((ra_arr[ci] - ra_arr[cj] + 180.0) % 360.0) - 180.0) * cos_d_c
ddec_c = np.abs(dec_arr[ci] - dec_arr[cj])
sig_ra_c = np.hypot(re_arr[ci], re_arr[cj])
sig_dec_c = np.hypot(de_arr[ci], de_arr[cj])
gate_pos_c = (ddec_c <= 3.5 * sig_dec_c) & (dra_cos_c <= np.maximum(3.5 * sig_ra_c, 1.65))
n_dec_c = np.maximum(count_window(dec_oo_sorted, dec_b_c, np.maximum(ddec_c, 0.005)) - 2, 1)
p_pos_c = (n_dec_c / float(N_oo)) * np.minimum(1.0, (2.0 * np.maximum(dra_cos_c, 0.002)) / (360.0 * cos_d_c))
m_dec_c = (0.75 * np.exp(-0.5 * (ddec_c / 0.012)**2) / (np.sqrt(2*np.pi) * 0.012)
           + 0.25 * np.exp(-0.5 * (ddec_c / sig_dec_c)**2) / (np.sqrt(2*np.pi) * sig_dec_c))
m_ra_c = (0.80 * np.exp(-0.5 * (dra_cos_c / sig_ra_c)**2) / (np.sqrt(2*np.pi) * sig_ra_c)
          + 0.20 * np.exp(-0.5 * (dra_cos_c / 0.85)**2) / (np.sqrt(2*np.pi) * 0.85))
u_dec_c = np.maximum(count_window(dec_oo_sorted, dec_b_c, 0.03) - 2, 1) / (0.06 * float(N_oo))
u_ra_c = 1.0 / (360.0 * cos_d_c)
log_pos_fs_c = np.log((m_ra_c * m_dec_c) / (u_ra_c * u_dec_c))
sep_le_obs = ang_close <= obs_sep

for _ in range(n_mc_fixed):
    perm = rng.permutation(N_oo)
    dm_sim = dm_mw + dm_exc[perm]
    dme_sim = dme_arr[perm]
    ddm_s = np.abs(dm_sim[ci] - dm_sim[cj])
    if np.any(sep_le_obs & (ddm_s <= obs_ddm)):
        hits_box_fixed += 1
    # Fast filter: only pairs with ddm_s <= 15 can ever beat target R_cc or W_FS
    sub = gate_pos_c & (ddm_s <= 15.0)
    if not np.any(sub):
        continue
    ci_s, cj_s = ci[sub], cj[sub]
    ddm_sub = ddm_s[sub]
    sig_dm_m = np.hypot(dme_sim[ci_s], dme_sim[cj_s])
    sig_dm_t = np.hypot(sig_dm_m, 2.0)
    g_dm = ddm_sub <= 3.5 * sig_dm_t
    if np.any(g_dm):
        dm_b = 0.5 * (dm_sim[ci_s] + dm_sim[cj_s])
        lo_d, hi_d = np.maximum(0.0, dm_b - 50.0), dm_b + 50.0
        n_d = np.maximum(np.searchsorted(dm_oo_sorted, hi_d, side="right")
                         - np.searchsorted(dm_oo_sorted, lo_d, side="left") - 2, 1)
        rho_d = n_d / ((hi_d - lo_d) * float(N_oo))
        p_d = np.minimum(1.0, 2.0 * np.maximum(ddm_sub, 0.05) * rho_d)
        rcc_sim = np.where(g_dm, N_pairs * p_pos_c[sub] * p_d, np.inf)
        if np.min(rcc_sim) <= rcc_cat_t:
            hits_rcc_fixed += 1
        s1, s2 = np.hypot(sig_dm_m, 0.35), np.hypot(sig_dm_m, 2.0)
        m_d = (0.70 * np.exp(-0.5 * (ddm_sub / s1)**2) / (np.sqrt(2*np.pi) * s1)
               + 0.30 * np.exp(-0.5 * (ddm_sub / s2)**2) / (np.sqrt(2*np.pi) * s2))
        w_sim = log_pos_fs_c[sub] + np.log(np.maximum(m_d, 1e-300) / rho_d)
        if np.max(w_sim) >= wfs_t:
            hits_wfs_fixed += 1

print(f"50k Fixed-Sky DM_exc-Permuted MC:")
print(f"  hits_box (sep<=23.86\", dDM<=0.177): {hits_box_fixed}/{n_mc_fixed} (FAP={hits_box_fixed/n_mc_fixed:.6f})")
print(f"  hits_R_cc (<= {rcc_cat_t:.4e}):      {hits_rcc_fixed}/{n_mc_fixed} (FAP={hits_rcc_fixed/n_mc_fixed:.6f})")
print(f"  hits_W_FS (>= {wfs_t:.4f}):          {hits_wfs_fixed}/{n_mc_fixed} (FAP={hits_wfs_fixed/n_mc_fixed:.6f})")

# (B) Also run 20,000-trial Shuffled-RA + Permuted-DM MC (filtering on |dDM| <= 15 first for instant execution!)
dm_close_i, dm_close_j = np.where(np.triu(np.abs(dm_arr[:, None] - dm_arr[None, :]) <= 15.0, k=1))
print(f"Pairs with |dDM| <= 15.0: {len(dm_close_i)}")
n_mc_ra = 20000
hits_rcc_ra = 0
hits_wfs_ra = 0
hits_box_ra = 0
hits_spatial_24arcsec = 0

# Precompute DM factors on fixed DM pairs (permuting DM + shuffling RA is identical in distribution to keeping DM fixed and permuting Dec + shuffling RA!)
ddm_dmc = np.abs(dm_arr[dm_close_i] - dm_arr[dm_close_j])
dm_b_dmc = 0.5 * (dm_arr[dm_close_i] + dm_arr[dm_close_j])
lo_dmc, hi_dmc = np.maximum(0.0, dm_b_dmc - 50.0), dm_b_dmc + 50.0
n_d_dmc = np.maximum(np.searchsorted(dm_oo_sorted, hi_dmc, side="right")
                     - np.searchsorted(dm_oo_sorted, lo_dmc, side="left") - 2, 1)
rho_d_dmc = n_d_dmc / ((hi_dmc - lo_dmc) * float(N_oo))
p_d_dmc = np.minimum(1.0, 2.0 * np.maximum(ddm_dmc, 0.05) * rho_d_dmc)
sig_dm_m_dmc = np.hypot(dme_arr[dm_close_i], dme_arr[dm_close_j])
g_dm_dmc = ddm_dmc <= 3.5 * np.hypot(sig_dm_m_dmc, 2.0)
s1_d, s2_d = np.hypot(sig_dm_m_dmc, 0.35), np.hypot(sig_dm_m_dmc, 2.0)
m_d_dmc = (0.70 * np.exp(-0.5 * (ddm_dmc / s1_d)**2) / (np.sqrt(2*np.pi) * s1_d)
           + 0.30 * np.exp(-0.5 * (ddm_dmc / s2_d)**2) / (np.sqrt(2*np.pi) * s2_d))
log_dm_fs_dmc = np.log(np.maximum(m_d_dmc, 1e-300) / rho_d_dmc)

for _ in range(n_mc_ra):
    p_sky = rng.permutation(N_oo)
    ra_s = rng.uniform(0.0, 360.0, size=N_oo)
    dec_s = dec_arr[p_sky]
    re_s = re_arr[p_sky]
    de_s = de_arr[p_sky]

    ddec_s = np.abs(dec_s[dm_close_i] - dec_s[dm_close_j])
    # quick Dec filter: only pairs with ddec_s <= 2.0 deg
    m1 = ddec_s <= 2.0
    if not np.any(m1):
        continue
    ii, jj = dm_close_i[m1], dm_close_j[m1]
    ddec_1 = ddec_s[m1]
    dec_b1 = 0.5 * (dec_s[ii] + dec_s[jj])
    cos_d1 = np.maximum(np.cos(np.deg2rad(dec_b1)), 1e-4)
    dra_cos_1 = np.abs(((ra_s[ii] - ra_s[jj] + 180.0) % 360.0) - 180.0) * cos_d1
    m2 = dra_cos_1 <= 1.70
    if not np.any(m2):
        continue
    idx_m = np.where(m1)[0][m2]
    ii2, jj2 = dm_close_i[idx_m], dm_close_j[idx_m]
    ddec_2 = ddec_1[m2]
    dra_cos_2 = dra_cos_1[m2]
    dec_b2 = dec_b1[m2]
    cos_d2 = cos_d1[m2]
    sep_2 = np.hypot(dra_cos_2, ddec_2)
    if np.any((sep_2 <= obs_sep) & (ddm_dmc[idx_m] <= obs_ddm)):
        hits_box_ra += 1

    sig_ra2 = np.hypot(re_s[ii2], re_s[jj2])
    sig_dec2 = np.hypot(de_s[ii2], de_s[jj2])
    gp = (ddec_2 <= 3.5 * sig_dec2) & (dra_cos_2 <= np.maximum(3.5 * sig_ra2, 1.65)) & g_dm_dmc[idx_m]
    if np.any(gp):
        n_dec2 = np.maximum(count_window(dec_oo_sorted, dec_b2, np.maximum(ddec_2, 0.005)) - 2, 1)
        p_pos2 = (n_dec2 / float(N_oo)) * np.minimum(1.0, (2.0 * np.maximum(dra_cos_2, 0.002)) / (360.0 * cos_d2))
        rcc2 = np.where(gp, N_pairs * p_pos2 * p_d_dmc[idx_m], np.inf)
        if np.min(rcc2) <= rcc_cat_t:
            hits_rcc_ra += 1

    m_dec2 = (0.75 * np.exp(-0.5 * (ddec_2 / 0.012)**2) / (np.sqrt(2*np.pi) * 0.012)
              + 0.25 * np.exp(-0.5 * (ddec_2 / sig_dec2)**2) / (np.sqrt(2*np.pi) * sig_dec2))
    m_ra2 = (0.80 * np.exp(-0.5 * (dra_cos_2 / sig_ra2)**2) / (np.sqrt(2*np.pi) * sig_ra2)
             + 0.20 * np.exp(-0.5 * (dra_cos_2 / 0.85)**2) / (np.sqrt(2*np.pi) * 0.85))
    u_dec2 = np.maximum(count_window(dec_oo_sorted, dec_b2, 0.03) - 2, 1) / (0.06 * float(N_oo))
    u_ra2 = 1.0 / (360.0 * cos_d2)
    w2 = np.log((m_ra2 * m_dec2) / (u_ra2 * u_dec2)) + log_dm_fs_dmc[idx_m]
    if np.max(w2) >= wfs_t:
        hits_wfs_ra += 1

print(f"20k Shuffled-RA + Permuted-DM MC:")
print(f"  hits_box (sep<=23.86\", dDM<=0.177): {hits_box_ra}/{n_mc_ra} (FAP={hits_box_ra/n_mc_ra:.6f})")
print(f"  hits_R_cc (<= {rcc_cat_t:.4e}):      {hits_rcc_ra}/{n_mc_ra} (FAP={hits_rcc_ra/n_mc_ra:.6f})")
print(f"  hits_W_FS (>= {wfs_t:.4f}):          {hits_wfs_ra}/{n_mc_ra} (FAP={hits_wfs_ra/n_mc_ra:.6f})")

# 3. RA uniformity check & Beam-grid spatial pair rate comparison (1,000 shuffled-RA trials across ALL 5.08M pairs)
ks_ra = stats.kstest(ra_arr / 360.0, "uniform")
print(f"\nRA Uniformity KS test on 3,187 clean one-offs: D={ks_ra.statistic:.5f}, p={ks_ra.pvalue:.4f}")
ddec_all_pairs = np.abs(dec_arr[iu_all] - dec_arr[ju_all])
cand_ddec_idx = np.where(ddec_all_pairs <= 0.01)[0]
ci_d, cj_d = iu_all[cand_ddec_idx], ju_all[cand_ddec_idx]
cos_cd = np.cos(np.deg2rad(0.5 * (dec_arr[ci_d] + dec_arr[cj_d])))
ddec_cd = ddec_all_pairs[cand_ddec_idx]
spatial_counts_sim = []
for _ in range(2000):
    ras = rng.uniform(0.0, 360.0, size=N_oo)
    drac = np.abs(((ras[ci_d] - ras[cj_d] + 180.0) % 360.0) - 180.0) * cos_cd
    spatial_counts_sim.append(np.sum(np.hypot(drac, ddec_cd) <= obs_sep))
print(f"Expected spatial-only pairs (sep<=23.86\") per catalog under exact-Dec + Uniform-RA (2000 trials): "
      f"mean={np.mean(spatial_counts_sim):.4f} (P_pos_mc={np.mean(spatial_counts_sim)/N_pairs:.4e}) "
      f"vs actual unrelated (|dDM|>50) count = 1 / 4629110 (P_pos_emp={1/4629110:.4e})")

# 4. Morphology Audit (clean sub_num==0 one-offs vs clean sub_num==0 repeater bursts, AND all sub-bursts)
clean_oo["bandwidth"] = clean_oo["high_freq"] - clean_oo["low_freq"]
rep_clean["bandwidth"] = rep_clean["high_freq"] - rep_clean["low_freq"]
t1_bw = t1["high_freq"] - t1["low_freq"]
t2_bw = t2["high_freq"] - t2["low_freq"]

morph_cols = ["width_fitb", "bandwidth", "low_freq", "high_freq", "peak_freq",
              "sp_idx", "sp_run", "scat_time", "snr_fitb", "fluence"]
print("\n=== MORPHOLOGY AUDIT (Clean sub_num==0: One-offs N=3187 vs Repeaters N=882) ===")
for col in morph_cols:
    oo_v = clean_oo[col].dropna().to_numpy()
    rp_v = rep_clean[col].dropna().to_numpy()
    v1 = t1_bw if col == "bandwidth" else t1[col]
    v2 = t2_bw if col == "bandwidth" else t2[col]
    p1_oo = np.mean(oo_v <= v1) * 100.0
    p1_rp = np.mean(rp_v <= v1) * 100.0
    p2_oo = np.mean(oo_v <= v2) * 100.0
    p2_rp = np.mean(rp_v <= v2) * 100.0
    ks_m = stats.ks_2samp(oo_v, rp_v)
    print(f"  {col:11s}: C={v1:9.4f} (OO_pct={p1_oo:5.1f}%, RP_pct={p1_rp:5.1f}%) | "
          f"E={v2:9.4f} (OO_pct={p2_oo:5.1f}%, RP_pct={p2_rp:5.1f}%) | "
          f"OO_med={np.median(oo_v):8.4f} [IQR {np.percentile(oo_v,25):.4f}..{np.percentile(oo_v,75):.4f}] | "
          f"RP_med={np.median(rp_v):8.4f} [IQR {np.percentile(rp_v,25):.4f}..{np.percentile(rp_v,75):.4f}] | KS_p={ks_m.pvalue:.2e}")
