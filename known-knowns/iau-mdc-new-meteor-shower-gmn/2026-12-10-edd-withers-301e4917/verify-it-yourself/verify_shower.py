#!/usr/bin/env python3
"""Standalone stdlib-only verifier for the October South-Polar GMN meteor shower claim."""
import csv
import hashlib
import json
import math
import statistics
import sys
from pathlib import Path


def d_sh(q1, e1, i1_d, w1_d, o1_d, q2, e2, i2_d, w2_d, o2_d):
    """Exact Southworth & Hawkins (1963) orbital dissimilarity criterion D_SH."""
    i1, i2 = math.radians(i1_d), math.radians(i2_d)
    w1, w2 = math.radians(w1_d), math.radians(w2_d)
    o1, o2 = math.radians(o1_d), math.radians(o2_d)

    do = o2 - o1
    sin_half_I2 = math.sin((i2 - i1) / 2.0) ** 2 + math.sin(i1) * math.sin(i2) * (math.sin(do / 2.0) ** 2)
    sin_half_I2 = max(0.0, min(1.0, sin_half_I2))
    I21 = 2.0 * math.asin(math.sqrt(sin_half_I2))

    # Southworth & Hawkins (1963) Eq. (2) for Pi_21 (angle between perihelia measured from mutual node)
    cos_half_I = math.cos(I21 / 2.0)
    if cos_half_I < 1e-12:
        Pi21 = math.pi
    else:
        arg = math.cos((i2 + i1) / 2.0) * math.sin(do / 2.0) / cos_half_I
        arg = max(-1.0, min(1.0, arg))
        shift = 2.0 * math.asin(arg)
        # Sign convention: + when |o2 - o1| <= pi, - when |o2 - o1| > pi
        do_mod = abs(do) % (2.0 * math.pi)
        if do_mod > math.pi:
            Pi21 = (w2 - w1) - shift
        else:
            Pi21 = (w2 - w1) + shift

    t1 = (e2 - e1) ** 2
    t2 = (q2 - q1) ** 2
    t3 = (2.0 * math.sin(I21 / 2.0)) ** 2
    t4 = (((e2 + e1) / 2.0) * 2.0 * math.sin(Pi21 / 2.0)) ** 2
    return math.sqrt(t1 + t2 + t3 + t4)


def ang_sep_deg(ra1, dec1, ra2, dec2):
    r1, d1 = math.radians(ra1), math.radians(dec1)
    r2, d2 = math.radians(ra2), math.radians(dec2)
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2)
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def main():
    pkg = Path(__file__).resolve().parent.parent
    csv_path = pkg / 'object' / 'cluster_2026_members.csv'
    sum_path = pkg / 'object' / 'cluster_summary.json'

    if not csv_path.exists() or not sum_path.exists():
        print('ERROR: missing object files')
        print('FAIL')
        return 1

    try:
        summary = json.loads(sum_path.read_text(encoding='utf-8'))
    except Exception as exc:
        print(f'ERROR: invalid JSON: {exc}')
        print('FAIL')
        return 1

    rows = []
    try:
        with csv_path.open('r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append({
                    'id': row['id'].strip(),
                    'jd': float(row['jd']),
                    'utc': row['utc'].strip(),
                    'iau_no': int(row['iau_no']),
                    'sol': float(row['sol_deg']),
                    'ra': float(row['ra_deg']),
                    'dec': float(row['dec_deg']),
                    'vg': float(row['vg_kms']),
                    'e': float(row['e']),
                    'incl': float(row['incl_deg']),
                    'peri': float(row['peri_deg']),
                    'node': float(row['node_deg']),
                    'q': float(row['q_au']),
                    'qc': float(row['qc_deg']),
                    'fit_err': float(row['med_fit_err_arcsec']),
                    'nstat': int(row['nstat']),
                    'stations': [s.strip() for s in row['stations'].split(',') if s.strip()],
                })
    except Exception as exc:
        print(f'ERROR: malformed CSV row: {exc}')
        print('FAIL')
        return 1

    if len(rows) < 15:
        print(f'ERROR: fewer than 15 members ({len(rows)})')
        print('FAIL')
        return 1
    if len({r['id'] for r in rows}) != len(rows):
        print('ERROR: duplicate trajectory IDs')
        print('FAIL')
        return 1
    jds = sorted(r['jd'] for r in rows)
    min_dt = min((jds[i + 1] - jds[i]) * 86400.0 for i in range(len(jds) - 1))
    if min_dt <= 2.0:
        print(f'ERROR: duplicate meteor timing detected (min dt={min_dt:.3f}s)')
        print('FAIL')
        return 1

    for r in rows:
        if r['iau_no'] != -1:
            print(f"ERROR: member {r['id']} is already assigned IAU No {r['iau_no']}")
            print('FAIL')
            return 1
        if r['qc'] < 10.0 or r['fit_err'] > 180.0 or r['nstat'] < 2:
            print(f"ERROR: member {r['id']} fails quality cut")
            print('FAIL')
            return 1
        if len(r['stations']) != r['nstat']:
            print(f"ERROR: station count mismatch on {r['id']}")
            print('FAIL')
            return 1

    mq = statistics.median(r['q'] for r in rows)
    me = statistics.median(r['e'] for r in rows)
    mi = statistics.median(r['incl'] for r in rows)
    mp = statistics.median(r['peri'] for r in rows)
    mn = statistics.median(r['node'] for r in rows)
    msol = statistics.median(r['sol'] for r in rows)
    mvg = statistics.median(r['vg'] for r in rows)

    vx = sum(math.cos(math.radians(r['dec'])) * math.cos(math.radians(r['ra'])) for r in rows)
    vy = sum(math.cos(math.radians(r['dec'])) * math.sin(math.radians(r['ra'])) for r in rows)
    vz = sum(math.sin(math.radians(r['dec'])) for r in rows)
    vnorm = math.sqrt(vx * vx + vy * vy + vz * vz)
    mra = math.degrees(math.atan2(vy, vx)) % 360.0
    mdec = math.degrees(math.asin(vz / vnorm))

    dvals = [d_sh(mq, me, mi, mp, mn, r['q'], r['e'], r['incl'], r['peri'], r['node']) for r in rows]
    max_d = max(dvals)
    if max_d >= 0.10:
        print(f'ERROR: member exceeds D_SH < 0.10 threshold (max D_SH = {max_d:.5f})')
        print('FAIL')
        return 1

    # Strict cross-checks against cluster_summary.json
    actual_sha = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    if actual_sha != summary.get('cluster_2026_members_csv_sha256'):
        print(f'ERROR: cluster_2026_members.csv SHA-256 mismatch ({actual_sha})')
        print('FAIL')
        return 1
    em = summary.get('exact_median_orbit_2026', {})
    checks = [
        ('sol_deg', msol, 0.01), ('vg_kms', mvg, 0.01), ('q_au', mq, 0.001),
        ('e', me, 0.001), ('incl_deg', mi, 0.05), ('peri_deg', mp, 0.05), ('node_deg', mn, 0.05),
    ]
    for key, val, tol in checks:
        if abs(val - em.get(key, -999)) > tol:
            print(f'ERROR: median {key} mismatch ({val:.5f} vs {em.get(key)})')
            print('FAIL')
            return 1
    if len(rows) != summary.get('n_members_2026'):
        print('ERROR: member count disagrees with cluster_summary.json')
        print('FAIL')
        return 1

    stations = {s for r in rows for s in r['stations']}
    countries = sorted({s[:2] for s in stations if len(s) >= 2})
    n_ge3 = sum(1 for r in rows if r['nstat'] >= 3)
    if len(stations) < 3 or len(countries) < 2 or n_ge3 < 15:
        print(f'ERROR: station/country diversity failed (stations={len(stations)}, countries={countries}, n_ge3={n_ge3})')
        print('FAIL')
        return 1

    evo = summary['nearest_mdc_entry']
    d_evo = d_sh(mq, me, mi, mp, mn, evo['q_au'], evo['e'], evo['incl_deg'], evo['peri_deg'], evo['node_deg'])
    if d_evo < 0.20 or abs(d_evo - evo['d_sh_to_median']) > 0.001:
        print(f'ERROR: MDC D_SH(EVO) check failed ({d_evo:.5f} vs {evo["d_sh_to_median"]})')
        print('FAIL')
        return 1

    olv = summary['nearest_mdc_within_5deg_sol']
    sep_olv = ang_sep_deg(mra, mdec, olv['ra_deg'], olv['dec_deg'])
    if sep_olv <= 5.0 or abs(sep_olv - olv['radiant_sep_deg_3d_mean']) > 0.05:
        print(f'ERROR: MDC radiant separation check failed ({sep_olv:.2f} vs {olv["radiant_sep_deg_3d_mean"]})')
        print('FAIL')
        return 1

    print(f'Verified {len(rows)} distinct unassigned GMN 2026 meteors ({n_ge3} with >=3 stations)')
    print(f'Unique stations: {len(stations)} across {len(countries)} countries ({", ".join(countries)})')
    print(f'Median orbit: sol={msol:.4f} q={mq:.5f} e={me:.5f} i={mi:.4f} peri={mp:.4f} node={mn:.4f}')
    print(f'3D mean radiant: RA={mra:.4f} Dec={mdec:+.4f}')
    print(f'Compactness: all {len(rows)}/{len(rows)} have D_SH < 0.10 (max={max_d:.5f}, min_dt={min_dt:.1f}s)')
    print(f'MDC separation: D_SH(EVO)={d_evo:.4f} (>=0.20), radiant_sep(OLV, +-5deg sol)={sep_olv:.2f} deg (>5 deg)')
    print('PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
