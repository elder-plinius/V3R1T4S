#!python3
"""
VeritasX Space Fast Lane — GMN 2026 Unlisted Meteor Shower & Outburst Scanner.
Scans traj_summary_yearly_2026.txt against the complete live IAU MDC streamfulldata2026.txt.
"""
from __future__ import annotations

import json
import math
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

BASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
GMN_PATH = BASE / 'traj_summary_yearly_2026.txt'
MDC_PATH = BASE / 'streamfulldata2026.txt'


def ang_diff_deg(a: np.ndarray | float, b: np.ndarray | float) -> np.ndarray | float:
    d = (a - b + 180.0) % 360.0 - 180.0
    return np.abs(d)


def d_sh_vec(q1, e1, i1_d, peri1_d, node1_d, q2, e2, i2_d, peri2_d, node2_d) -> np.ndarray:
    """Exact Southworth & Hawkins (1963) D_SH orbital dissimilarity criterion."""
    i1 = np.deg2rad(i1_d)
    i2 = np.deg2rad(i2_d)
    o1 = np.deg2rad(node1_d)
    o2 = np.deg2rad(node2_d)
    w1 = np.deg2rad(peri1_d)
    w2 = np.deg2rad(peri2_d)

    # Mutual inclination I_21
    sin_half_I2 = np.sin((i2 - i1) / 2.0) ** 2 + np.sin(i1) * np.sin(i2) * (np.sin((o2 - o1) / 2.0) ** 2)
    sin_half_I2 = np.clip(sin_half_I2, 0.0, 1.0)
    I_21 = 2.0 * np.arcsin(np.sqrt(sin_half_I2))

    # Exact Southworth & Hawkins (1963) Eq. (2) for Pi_21
    dnode = o2 - o1
    sec_half_I = 1.0 / np.maximum(np.cos(I_21 / 2.0), 1e-12)
    arg = np.clip(np.cos((i2 + i1) / 2.0) * np.sin(dnode / 2.0) * sec_half_I, -1.0, 1.0)
    shift = 2.0 * np.arcsin(arg)
    do_mod = np.abs(dnode) % (2.0 * np.pi)
    Pi_21 = np.where(do_mod > np.pi, (w2 - w1) - shift, (w2 - w1) + shift)

    term1 = (e2 - e1) ** 2
    term2 = (q2 - q1) ** 2
    term3 = (2.0 * np.sin(I_21 / 2.0)) ** 2
    term4 = (((e2 + e1) / 2.0) * 2.0 * np.sin(Pi_21 / 2.0)) ** 2
    return np.sqrt(term1 + term2 + term3 + term4)


def ang_sep_deg(ra1_d, dec1_d, ra2_d, dec2_d) -> np.ndarray:
    r1, d1 = np.deg2rad(ra1_d), np.deg2rad(dec1_d)
    r2, d2 = np.deg2rad(ra2_d), np.deg2rad(dec2_d)
    c = np.sin(d1) * np.sin(d2) + np.cos(d1) * np.cos(d2) * np.cos(r1 - r2)
    return np.rad2deg(np.arccos(np.clip(c, -1.0, 1.0)))


def load_mdc() -> dict:
    rows = []
    with MDC_PATH.open(encoding='latin-1') as f:
        for line in f:
            if line.startswith(':') or '|' not in line:
                continue
            parts = [x.strip().strip('"').strip() for x in line.split('|')]
            if len(parts) < 28:
                continue
            try:
                los = float(parts[10])
                ra = float(parts[11])
                dec = float(parts[12])
                vg = float(parts[15])
                q = float(parts[23])
                e = float(parts[24])
                peri = float(parts[25])
                node = float(parts[26])
                incl = float(parts[27])
            except ValueError:
                continue
            rows.append((parts[1], parts[3], parts[4], parts[6], los, ra, dec, vg, q, e, peri, node, incl))
    arr = {
        'iau_no': [r[0] for r in rows],
        'code': [r[1] for r in rows],
        'status': [r[2] for r in rows],
        'name': [r[3] for r in rows],
        'los': np.array([r[4] for r in rows], dtype=np.float64),
        'ra': np.array([r[5] for r in rows], dtype=np.float64),
        'dec': np.array([r[6] for r in rows], dtype=np.float64),
        'vg': np.array([r[7] for r in rows], dtype=np.float64),
        'q': np.array([r[8] for r in rows], dtype=np.float64),
        'e': np.array([r[9] for r in rows], dtype=np.float64),
        'peri': np.array([r[10] for r in rows], dtype=np.float64),
        'node': np.array([r[11] for r in rows], dtype=np.float64),
        'incl': np.array([r[12] for r in rows], dtype=np.float64),
    }
    return arr


def load_gmn_unassigned() -> dict:
    ids, jds, utcs, sols, ras, decs, lams, bets, vgs = [], [], [], [], [], [], [], [], []
    qs, es, incls, peris, nodes, nstats, stations = [], [], [], [], [], [], []
    total_rows = 0
    kept_rows = 0
    with GMN_PATH.open('r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            if not line or line[0] == '#' or ';' not in line:
                continue
            total_rows += 1
            parts = line.split(';')
            if len(parts) < 86:
                continue
            # Filter unassigned (IAU No == -1) and quality cuts
            if parts[3].strip() != '-1':
                continue
            try:
                qc = float(parts[80])
                med_err = float(parts[81])
                nstat = int(parts[84])
                if qc < 10.0 or med_err > 180.0 or nstat < 2:
                    continue
                jd = float(parts[1])
                sol = float(parts[5])
                ra = float(parts[7])
                dec = float(parts[9])
                lam = float(parts[11])
                bet = float(parts[13])
                vg = float(parts[15])
                e = float(parts[25])
                incl = float(parts[27])
                peri = float(parts[29])
                node = float(parts[31])
                q = float(parts[37])
                if not (0.0 < q < 1.2 and 0.0 <= e < 1.15 and 5.0 <= vg <= 75.0):
                    continue
            except ValueError:
                continue
            kept_rows += 1
            ids.append(parts[0].strip())
            jds.append(jd)
            utcs.append(parts[2].strip())
            sols.append(sol)
            ras.append(ra)
            decs.append(dec)
            lams.append(lam)
            bets.append(bet)
            vgs.append(vg)
            qs.append(q)
            es.append(e)
            incls.append(incl)
            peris.append(peri)
            nodes.append(node)
            nstats.append(nstat)
            stations.append(parts[85].strip())
    return {
        'total_rows': total_rows,
        'kept_rows': kept_rows,
        'id': ids,
        'jd': np.array(jds, dtype=np.float64),
        'utc': utcs,
        'sol': np.array(sols, dtype=np.float64),
        'ra': np.array(ras, dtype=np.float64),
        'dec': np.array(decs, dtype=np.float64),
        'lam': np.array(lams, dtype=np.float64),
        'bet': np.array(bets, dtype=np.float64),
        'vg': np.array(vgs, dtype=np.float64),
        'q': np.array(qs, dtype=np.float64),
        'e': np.array(es, dtype=np.float64),
        'incl': np.array(incls, dtype=np.float64),
        'peri': np.array(peris, dtype=np.float64),
        'node': np.array(nodes, dtype=np.float64),
        'nstat': np.array(nstats, dtype=np.int32),
        'stations': stations,
    }


def circ_mean_deg(angles_deg: np.ndarray) -> float:
    r = np.deg2rad(angles_deg)
    return float(np.rad2deg(np.arctan2(np.mean(np.sin(r)), np.mean(np.cos(r)))) % 360.0)


def main():
    t0 = time.time()
    mdc = load_mdc()
    print(f'Loaded MDC entries: {len(mdc["code"])} ({time.time()-t0:.1f}s)', flush=True)

    gmn = load_gmn_unassigned()
    print(f'Loaded GMN 2026: total={gmn["total_rows"]:,}, quality_unassigned={gmn["kept_rows"]:,} ({time.time()-t0:.1f}s)', flush=True)

    # Sun-centred ecliptic coordinates + scaled velocity + solar longitude (360-deg wrapped via cos/sin)
    slam = np.deg2rad((gmn['lam'] - gmn['sol']) % 360.0)
    bet = np.deg2rad(gmn['bet'])
    # Unit vector on sun-centred radiant sphere (chord distance for 3.5 deg ~ 0.061)
    # Scale so radius 1.0 corresponds to ~3.5 deg radiant, ~2.5 km/s velocity, ~3.5 deg solar longitude
    rad_scale = 1.0 / np.deg2rad(3.5)
    vg_scale = 1.0 / 2.5
    sol_r = np.deg2rad(gmn['sol'])
    sol_scale = 1.0 / np.deg2rad(3.5)

    X = np.column_stack([
        np.cos(bet) * np.cos(slam) * rad_scale,
        np.cos(bet) * np.sin(slam) * rad_scale,
        np.sin(bet) * rad_scale,
        gmn['vg'] * vg_scale,
        np.cos(sol_r) * sol_scale,
        np.sin(sol_r) * sol_scale,
    ])

    tree = cKDTree(X)
    print(f'Built 6D KD-tree ({time.time()-t0:.1f}s); finding dense cores...', flush=True)
    # Count neighbors within radius 1.35 (~4.7 deg rad, ~3.4 km/s vg, ~4.7 deg sol)
    counts = tree.query_ball_point(X, r=1.35, return_length=True, workers=-1)
    core_idx = np.where(counts >= 10)[0]
    # Sort cores by density descending
    order = core_idx[np.argsort(-counts[core_idx])]
    print(f'Dense core meteors (deg>=10): {len(order):,} ({time.time()-t0:.1f}s)', flush=True)

    visited = np.zeros(len(X), dtype=bool)
    candidates = []

    for seed in order:
        if visited[seed]:
            continue
        nbrs = np.array(tree.query_ball_point(X[seed], r=1.5), dtype=np.int64)
        # Refine by exact D_SH < 0.10 to seed / median orbit
        d0 = d_sh_vec(
            gmn['q'][seed], gmn['e'][seed], gmn['incl'][seed], gmn['peri'][seed], gmn['node'][seed],
            gmn['q'][nbrs], gmn['e'][nbrs], gmn['incl'][nbrs], gmn['peri'][nbrs], gmn['node'][nbrs]
        )
        m1 = nbrs[d0 < 0.12]
        if len(m1) < 10:
            visited[seed] = True
            continue
        # Recompute median orbit
        mq = float(np.median(gmn['q'][m1]))
        me = float(np.median(gmn['e'][m1]))
        mi = float(np.median(gmn['incl'][m1]))
        mp = circ_mean_deg(gmn['peri'][m1])
        mn = circ_mean_deg(gmn['node'][m1])
        d1 = d_sh_vec(mq, me, mi, mp, mn,
                      gmn['q'][nbrs], gmn['e'][nbrs], gmn['incl'][nbrs], gmn['peri'][nbrs], gmn['node'][nbrs])
        members = nbrs[d1 < 0.10]
        visited[members] = True
        if len(members) < 10:
            continue

        # Cluster summary
        c_sol = circ_mean_deg(gmn['sol'][members])
        c_ra = circ_mean_deg(gmn['ra'][members])
        c_dec = float(np.median(gmn['dec'][members]))
        c_vg = float(np.median(gmn['vg'][members]))
        c_q = float(np.median(gmn['q'][members]))
        c_e = float(np.median(gmn['e'][members]))
        c_i = float(np.median(gmn['incl'][members]))
        c_peri = circ_mean_deg(gmn['peri'][members])
        c_node = circ_mean_deg(gmn['node'][members])

        # Time span & 6-hour outburst check
        jds_m = np.sort(gmn['jd'][members])
        span_h = float((jds_m[-1] - jds_m[0]) * 24.0)
        best_6h = 0
        j = 0
        for i in range(len(jds_m)):
            while jds_m[i] - jds_m[j] > 0.25:
                j += 1
            if i - j + 1 > best_6h:
                best_6h = i - j + 1

        # Unique stations & countries
        st_set = set()
        cc_set = set()
        for idx in members:
            for st in gmn['stations'][idx].split(','):
                s = st.strip()
                if len(s) >= 2:
                    st_set.add(s)
                    cc_set.add(s[:2])

        # Check distance to EVERY entry in IAU MDC streamfulldata2026.txt
        d_mdc = d_sh_vec(c_q, c_e, c_i, c_peri, c_node,
                         mdc['q'], mdc['e'], mdc['incl'], mdc['peri'], mdc['node'])
        min_idx = int(np.argmin(d_mdc))
        min_dsh = float(d_mdc[min_idx])

        # Also check radiant separation for MDC entries within +/- 5 deg solar longitude
        sol_mask = ang_diff_deg(mdc['los'], c_sol) <= 5.0
        if np.any(sol_mask):
            seps = ang_sep_deg(c_ra, c_dec, mdc['ra'][sol_mask], mdc['dec'][sol_mask])
            min_rad_sep = float(np.min(seps))
            nearest_rad_code = mdc['code'][int(np.where(sol_mask)[0][int(np.argmin(seps))])]
        else:
            min_rad_sep = 999.0
            nearest_rad_code = 'NONE'

        # Keep genuinely novel candidates (D_SH >= 0.18 and rad_sep >= 4.0)
        if min_dsh >= 0.18 and min_rad_sep >= 4.0 and len(st_set) >= 3 and len(cc_set) >= 2:
            # Quick local background estimate in same radiant box across other solar longitudes
            # (radiant + Vg match, |sol - c_sol| > 15 deg)
            sol_far = ang_diff_deg(gmn['sol'], c_sol) > 15.0
            rad_box = (
                (np.abs(gmn['bet'] - float(np.median(gmn['bet'][members]))) < 4.0) &
                (ang_diff_deg((gmn['lam'] - gmn['sol']) % 360.0, circ_mean_deg((gmn['lam'][members] - gmn['sol'][members]) % 360.0)) < 4.0) &
                (np.abs(gmn['vg'] - c_vg) < 3.0) &
                sol_far
            )
            bg_total = int(np.sum(rad_box))
            sol_width = max(float(np.max(ang_diff_deg(gmn['sol'][members], c_sol)) * 2.0), 1.0)
            bg_expected = bg_total * (sol_width / 330.0)
            z_score = (len(members) - bg_expected) / math.sqrt(max(bg_expected, 1.0))

            candidates.append({
                'n_members': int(len(members)),
                'best_6h_count': int(best_6h),
                'span_hours': round(span_h, 2),
                'n_stations': len(st_set),
                'n_countries': len(cc_set),
                'countries': sorted(cc_set),
                'sol_deg': round(c_sol, 3),
                'ra_deg': round(c_ra, 3),
                'dec_deg': round(c_dec, 3),
                'vg_kms': round(c_vg, 2),
                'q_au': round(c_q, 4),
                'e': round(c_e, 4),
                'incl_deg': round(c_i, 2),
                'peri_deg': round(c_peri, 2),
                'node_deg': round(c_node, 2),
                'min_mdc_dsh': round(min_dsh, 4),
                'nearest_mdc_code': mdc['code'][min_idx],
                'nearest_mdc_name': mdc['name'][min_idx],
                'min_mdc_rad_sep_deg': round(min_rad_sep, 2),
                'nearest_rad_code': nearest_rad_code,
                'bg_expected': round(bg_expected, 2),
                'z_approx': round(z_score, 2),
                'utc_first': gmn['utc'][members[0]],
                'utc_last': gmn['utc'][members[-1]],
                'sample_ids': [gmn['id'][i] for i in members[:20]],
            })

    candidates.sort(key=lambda c: (-c['z_approx'], -c['n_members']))
    out_json = BASE / 'CANDIDATES_2026.json'
    out_json.write_text(json.dumps(candidates, indent=2))
    print(f'DONE in {time.time()-t0:.1f}s — novel candidates found: {len(candidates)}', flush=True)
    for idx, c in enumerate(candidates[:15], 1):
        print(
            f"  #{idx:2d}: N={c['n_members']:3d} (6h={c['best_6h_count']:2d}) | "
            f"sol={c['sol_deg']:6.2f} RA={c['ra_deg']:6.2f} Dec={c['dec_deg']:+6.2f} Vg={c['vg_kms']:5.2f} | "
            f"min_Dsh={c['min_mdc_dsh']:.3f} ({c['nearest_mdc_code']}) radSep={c['min_mdc_rad_sep_deg']:.1f}deg | "
            f"z~{c['z_approx']:.1f} | {c['n_countries']}cc {c['n_stations']}st | {c['utc_first'][:10]}"
        )


if __name__ == '__main__':
    main()
