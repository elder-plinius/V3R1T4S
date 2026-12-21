#!/usr/bin/env python3
"""Independent verifier for TIC 279323859 hierarchical triple ETV solution."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SOL_PATH = ROOT / 'object' / 'etv_solution.json'
CSV_PATH = ROOT / 'object' / 'eclipse_times.csv'

def fail(msg):
    print(f'FAIL: {msg}')
    sys.exit(1)

sol = json.loads(SOL_PATH.read_text())
csv_sha = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
if csv_sha != sol['eclipse_times_csv_sha256']:
    fail(f'eclipse_times.csv SHA-256 mismatch: {csv_sha} != {sol["eclipse_times_csv_sha256"]}')

with open(CSV_PATH, newline='') as f:
    rows = list(csv.DictReader(f))
if len(rows) != sol['n_total'] or len(rows) < 700:
    fail(f'Unexpected eclipse count: {len(rows)}')

E = np.array([float(r['epoch']) for r in rows])
T = np.array([float(r['t_mid_btjd']) for r in rows])
is_sec = np.array([1.0 if r['type'] == 'secondary' else 0.0 for r in rows])

def kepler_ltte(t_arr, P_out, T_p, e, w_deg, A_s):
    w = math.radians(w_deg)
    M = 2.0 * np.pi * (t_arr - T_p) / P_out
    Ea = M.copy()
    for _ in range(12):
        Ea = Ea - (Ea - e * np.sin(Ea) - M) / (1.0 - e * np.cos(Ea))
    nu = 2.0 * np.arctan2(np.sqrt(1.0 + e) * np.sin(0.5 * Ea), np.sqrt(1.0 - e) * np.cos(0.5 * Ea))
    return (A_s / 86400.0) * ((1.0 - e**2) / (1.0 + e * np.cos(nu)) * np.sin(nu + w))

ltte = kepler_ltte(T, sol['p_out_d'], sol['t_periastron_btjd'], sol['e_out'], sol['omega_deg'], sol['A_ltte_s'])
pred = sol['t_ref_btjd'] + sol['p_inner_d'] * E + (sol['dt_sec_s'] / 86400.0) * is_sec + ltte
rms_s = float(np.std(T - pred)) * 86400.0
if abs(rms_s - sol['rms_ltte_s']) > 0.5:
    fail(f'RMS mismatch: {rms_s:.2f} vs {sol["rms_ltte_s"]:.2f}')

sig_eff = rms_s / 86400.0
X_q = np.vstack([np.ones_like(E), E, E**2, is_sec]).T
c_q = np.linalg.lstsq(X_q, T, rcond=None)[0]
chi2_q = float(np.sum(((T - X_q @ c_q) / sig_eff)**2))
chi2_k = float(np.sum(((T - pred) / sig_eff)**2))
dbic = (chi2_q + 4 * math.log(len(E))) - (chi2_k + 8 * math.log(len(E)))
if dbic < 20.0:
    fail(f'dBIC too small: {dbic:.1f}')

m1 = (is_sec == 0); m2 = (is_sec == 1)
oc1 = (T[m1] - (sol['t_ref_btjd'] + sol['p_inner_d'] * E[m1])) * 86400.0
oc2 = (T[m2] - (sol['t_ref_btjd'] + sol['p_inner_d'] * E[m2] + sol['dt_sec_s'] / 86400.0)) * 86400.0
r1 = float(np.corrcoef(oc1, ltte[m1] * 86400.0)[0, 1])
r2 = float(np.corrcoef(oc2, ltte[m2] * 86400.0)[0, 1])
if r1 < 0.99 or r2 < 0.99:
    fail(f'In-phase correlation failed: r1={r1:.4f}, r2={r2:.4f}')

phase_cov = (float(T.max()) - float(T.min())) / sol['p_out_d']
if phase_cov < 0.60 or sol['A_ltte_snr'] < 10.0:
    fail(f'Criterion 3 failed: phase_cov={phase_cov:.3f}, snr={sol["A_ltte_snr"]}')

print(f'PASS: TIC 279323859 verified ({len(E)} eclipses, P_out={sol["p_out_d"]:.2f} d, phase_cov={100*phase_cov:.1f}%, e={sol["e_out"]:.4f}, A={sol["A_ltte_s"]:.1f} s ({sol["A_ltte_snr"]:.1f} sigma), dBIC={dbic:.1f}, r_prim={r1:.4f}, r_sec={r2:.4f}, RMS={rms_s:.1f} s)')
