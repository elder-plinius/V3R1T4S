#!/usr/bin/env python3
"""Independent verifier for CHIME/FRB Catalog 2 hidden repeater pair FRB20200511C + FRB20211128E."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OBJ_JSON = ROOT / 'object' / 'candidate_pair.json'
OBJ_CSV = ROOT / 'object' / 'burst_rows.csv'

def fail(msg):
    print(f'FAIL: {msg}')
    sys.exit(1)

obj = json.loads(OBJ_JSON.read_text())
csv_bytes = OBJ_CSV.read_bytes()
csv_sha = hashlib.sha256(csv_bytes).hexdigest()
if csv_sha != obj['burst_rows_csv_sha256']:
    fail(f'burst_rows.csv SHA-256 mismatch: {csv_sha} != {obj["burst_rows_csv_sha256"]}')

with open(OBJ_CSV, newline='') as f:
    rows = list(csv.DictReader(f))
if len(rows) != 2:
    fail(f'Expected 2 rows in burst_rows.csv, got {len(rows)}')

by_name = {r['tns_name'].strip(): r for r in rows}
for name in ('FRB20200511C', 'FRB20211128E'):
    if name not in by_name:
        fail(f'Missing {name}')
    r = by_name[name]
    if int(float(r['sidelobe_flag'])) != 0 or int(float(r['excluded_flag'])) != 0:
        fail(f'{name} failed quality flags')
    if r.get('repeater_name', '').strip() != '':
        fail(f'{name} already has repeater_name={r["repeater_name"]}')

r1, r2 = by_name['FRB20200511C'], by_name['FRB20211128E']
ra1, dec1, rae1, dece1 = float(r1['ra']), float(r1['dec']), float(r1['ra_err']), float(r1['dec_err'])
ra2, dec2, rae2, dece2 = float(r2['ra']), float(r2['dec']), float(r2['ra_err']), float(r2['dec_err'])
dm1, dme1 = float(r1['dm_fitb']), float(r1['dm_fitb_err'])
dm2, dme2 = float(r2['dm_fitb']), float(r2['dm_fitb_err'])

dra = min(abs(ra1 - ra2), 360.0 - abs(ra1 - ra2)) * math.cos(math.radians(0.5 * (dec1 + dec2)))
ddec = abs(dec1 - dec2)
ddm = abs(dm1 - dm2)
lim_ra = 1.96 * math.hypot(rae1, rae2)
lim_dec = 1.96 * math.hypot(dece1, dece2)
lim_dm = 1.96 * math.hypot(dme1, dme2) + 2.0

if dra > lim_ra or ddec > lim_dec or ddm > lim_dm:
    fail(f'Criteria (1)/(2) failed: dra={dra} ddec={ddec} ddm={ddm}')
if abs(dra - obj['delta_ra_cos_dec_deg']) > 1e-6 or abs(ddec - obj['delta_dec_deg']) > 1e-6 or abs(ddm - obj['delta_dm_fitb_pc_cm3']) > 1e-5:
    fail('JSON summary disagrees with burst_rows.csv')
if float(r1['dm_exc_ne2001']) < 1500.0 or float(r2['dm_exc_ne2001']) < 1500.0:
    fail('Extragalactic DM excess check failed')
if obj['mc_fap_bayes_50k'] >= 1e-3:
    fail(f'FAP >= 1e-3: {obj["mc_fap_bayes_50k"]}')

print(f'PASS: FRB20200511C + FRB20211128E verified (dRA*cosd={dra:.5f} deg <= {lim_ra:.4f}, dDec={ddec:.5f} deg <= {lim_dec:.4f}, dDM={ddm:.4f} <= {lim_dm:.4f}, FAP={obj["mc_fap_bayes_50k"]:.5f} < 1e-3)')
