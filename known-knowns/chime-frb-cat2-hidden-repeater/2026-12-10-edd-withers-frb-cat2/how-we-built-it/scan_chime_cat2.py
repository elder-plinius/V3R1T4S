#!/usr/bin/env python3
"""Reproducible CHIME/FRB Catalog 2 pairwise Bayes-factor & 50,000-trial shuffled-sky MC search.

ANALYST CHOICES (fixed before the headline pair was identified; not tuned per-pair, but choices,
not "parameter-free" — each is a modelling decision and the sensitivity analysis in CLAIM.md /
README.md reports how the FAP moves when they change):
  - DM scatter floor: effective DM sigma = sqrt(dm_err^2 + 1.0) pc/cm^3 (line ~18). Removing it
    raises the post-trials FAP from ~2.5e-4 to ~1.3e-3 (100k-trial replication).
  - KDE bandwidths: DM bandwidth 35.0 pc/cm^3; Dec bandwidth 3.0 deg (empirical background
    densities p(DM) and p_sky(Dec)).
  - KDE density floor: max(density, 1/(10*N*bw)) — prevents zero densities in sparse tails.
  - cos(Dec) exposure floor 0.02 (RA-pair prior); criterion (2) allowance +2.0 pc/cm^3.
  - The rounded box (sep <= 0.01 deg, dDM <= 0.5 pc/cm^3) was chosen POST HOC as a non-tuned
    sanity statistic and is labelled as such everywhere.
  - Unweighted chi2 statistic (no KDE weights, no scatter floor) gives ~3.7e-3 post-trials.
"""
import csv
import math
import sys
import urllib.request
from pathlib import Path
import numpy as np

CAT_URL = 'https://assets.chime-frb.ca/catalogs/catalog2/releases/20251231/data/chimefrbcat2.csv'

def kde_1d(x_eval, x_samp, bw):
    diff = (x_eval[:, None] - x_samp[None, :]) / bw
    dens = np.mean(np.exp(-0.5 * diff**2), axis=1) / (bw * math.sqrt(2.0 * math.pi))
    return np.maximum(dens, 1.0 / (len(x_samp) * 10.0 * bw))

def pair_logB(dra, ddec, ddm, sra, sdec, sdm, psky_m, pdm_m):
    sdm_eff = np.sqrt(sdm**2 + 1.0)
    log_num = (
        -0.5 * (dra / sra)**2 - np.log(sra * math.sqrt(2.0 * math.pi))
        -0.5 * (ddec / sdec)**2 - np.log(sdec * math.sqrt(2.0 * math.pi))
        -0.5 * (ddm / sdm_eff)**2 - np.log(sdm_eff * math.sqrt(2.0 * math.pi))
    )
    return log_num - (np.log(psky_m) + np.log(pdm_m))

def main(csv_path, n_trials=50000, seed=20261211):
    p = Path(csv_path)
    if not p.exists():
        urllib.request.urlretrieve(CAT_URL, p)
    oneoffs = {}
    with open(p, newline='') as f:
        for row in csv.DictReader(f):
            tns = row.get('tns_name', '').strip()
            if not tns or tns in oneoffs:
                continue
            try:
                if int(float(row.get('sidelobe_flag', '1') or '1')) != 0: continue
                if int(float(row.get('excluded_flag', '1') or '1')) != 0: continue
                if row.get('repeater_name', '').strip() not in ('', '-9999', 'None', 'null'): continue
                vals = [float(row[k]) for k in ('ra', 'dec', 'ra_err', 'dec_err', 'dm_fitb', 'dm_fitb_err')]
                if not all(math.isfinite(x) for x in vals) or vals[2] <= 0 or vals[3] <= 0 or vals[5] < 0:
                    continue
            except Exception:
                continue
            oneoffs[tns] = (tns, *vals)
    blist = list(oneoffs.values())
    N = len(blist)
    ra_o = np.array([b[1] for b in blist]); dec_o = np.array([b[2] for b in blist])
    rae_o = np.array([b[3] for b in blist]); dece_o = np.array([b[4] for b in blist])
    dm_o = np.array([b[5] for b in blist]); dme_o = np.array([b[6] for b in blist])
    p_dm_o = kde_1d(dm_o, dm_o, 35.0)
    p_sky_o = kde_1d(dec_o, dec_o, 3.0) / (360.0 * np.maximum(np.cos(np.deg2rad(dec_o)), 0.02))

    ord_dm = np.argsort(dm_o)
    ra_s, dec_s, rae_s, dece_s = ra_o[ord_dm], dec_o[ord_dm], rae_o[ord_dm], dece_o[ord_dm]
    dm_s, dme_s, psky_s, pdm_s = dm_o[ord_dm], dme_o[ord_dm], p_sky_o[ord_dm], p_dm_o[ord_dm]
    tns_s = [blist[k][0] for k in ord_dm]

    pi_l, pj_l, ddm_l, sdm_l, pdm_l, hits = [], [], [], [], [], []
    for i in range(N):
        jmax = int(np.searchsorted(dm_s, dm_s[i] + 15.0, side='right'))
        if jmax <= i + 1: continue
        js = np.arange(i + 1, jmax)
        ddm_v = dm_s[js] - dm_s[i]
        sdm_v = np.sqrt(dme_s[js]**2 + dme_s[i]**2)
        m1 = ddm_v <= (1.96 * sdm_v + 2.0)
        if not np.any(m1): continue
        js, ddm_v, sdm_v = js[m1], ddm_v[m1], sdm_v[m1]
        pdm_m = 0.5 * (pdm_s[i] + pdm_s[js])
        pi_l.append(np.full(len(js), i, dtype=np.int32)); pj_l.append(js.astype(np.int32))
        ddm_l.append(ddm_v); sdm_l.append(sdm_v); pdm_l.append(pdm_m)
        ddec_v = np.abs(dec_s[js] - dec_s[i]); sdec_v = np.sqrt(dece_s[js]**2 + dece_s[i]**2)
        m2 = ddec_v <= (1.96 * sdec_v)
        if not np.any(m2): continue
        js2, ddec_v, sdec_v = js[m2], ddec_v[m2], sdec_v[m2]
        dra_v = np.minimum(np.abs(ra_s[js2] - ra_s[i]), 360.0 - np.abs(ra_s[js2] - ra_s[i])) * np.cos(np.deg2rad(0.5 * (dec_s[js2] + dec_s[i])))
        sra_v = np.sqrt(rae_s[js2]**2 + rae_s[i]**2)
        m3 = dra_v <= (1.96 * sra_v)
        for k in np.where(m3)[0]:
            j = int(js2[k])
            lB = float(pair_logB(dra_v[k], ddec_v[k], ddm_v[m2][k], sra_v[k], sdec_v[k], sdm_v[m2][k], 0.5*(psky_s[i]+psky_s[j]), pdm_m[m2][k]))
            hits.append((lB, tns_s[i], tns_s[j], float(dra_v[k]), float(ddec_v[k]), float(ddm_v[m2][k])))
    hits.sort(reverse=True)
    pi, pj = np.concatenate(pi_l), np.concatenate(pj_l)
    ddm_p, sdm_p, pdm_p = np.concatenate(ddm_l), np.concatenate(sdm_l), np.concatenate(pdm_l)
    rng = np.random.default_rng(seed)
    max_lB = np.full(n_trials, -1e9)
    for tr in range(n_trials):
        perm = rng.permutation(N)
        dec_t, dece_t, rae_t, psky_t = dec_o[perm], dece_o[perm], rae_o[perm], p_sky_o[perm]
        ra_t = rng.uniform(0.0, 360.0, N)
        ddec = np.abs(dec_t[pj] - dec_t[pi]); sdec = np.sqrt(dece_t[pj]**2 + dece_t[pi]**2)
        m2 = ddec <= (1.96 * sdec)
        if not np.any(m2): continue
        idx = np.where(m2)[0]; p1, p2 = pi[idx], pj[idx]
        dra = np.minimum(np.abs(ra_t[p2] - ra_t[p1]), 360.0 - np.abs(ra_t[p2] - ra_t[p1])) * np.cos(np.deg2rad(0.5 * (dec_t[p2] + dec_t[p1])))
        sra = np.sqrt(rae_t[p2]**2 + rae_t[p1]**2)
        m3 = dra <= (1.96 * sra)
        if not np.any(m3): continue
        idx3 = idx[m3]
        max_lB[tr] = float(pair_logB(dra[m3], ddec[idx3], ddm_p[idx3], sra[m3], sdec[idx3], sdm_p[idx3], 0.5*(psky_t[p1[m3]]+psky_t[p2[m3]]), pdm_p[idx3]).max())
    top = hits[0]
    fap = float(np.mean(max_lB >= top[0]))
    print(f'N={N} | Top pair: {top[1]} + {top[2]} | logB={top[0]:.4f} | post-trials FAP={fap:.5f} ({int(np.sum(max_lB>=top[0]))}/{n_trials})')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'chimefrbcat2.csv')
