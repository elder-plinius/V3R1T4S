#!/usr/bin/env python3
"""Independent skeptic audit for N=223 candidate:
1. 30-digit mpmath polish + double Hessian certification (lib/certify.py)
2. Polished posted CCD 223 and TV 223 check
3. Pairwise atomic overlaps against packaged/public objects (align_objects.py)
4. Frank-Kasper coordination census & bulk A15/sigma alignment
5. 50-trial random 0.30 A shake + relax basin test from best subset-edit (223_from_own231_dls1)
"""
import json, os, subprocess, sys
import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
U = os.path.dirname(R)
D = R + '/data/'
OLD_CODE = U + '/2026-12-21-0706/attempts/settled-or-ill-posed/code'
PY = 'python'
sys.path.insert(0, R + '/lib')
sys.path.insert(0, OLD_CODE)

import dz, certify, align_objects as ao

cand_path = sys.argv[1] if len(sys.argv) > 1 else R + '/attempts/unpanelled-push/states/223_push_s601'
X0 = dz.read_points(cand_path)
print('=== 1. 30-digit Certification ===', flush=True)
res, X_cert = certify.certify(X0, 'modified')
print(json.dumps(res, indent=2), flush=True)
cert_path = R + '/attempts/settled-or-ill-posed/mdz_223_cert.xyz'
dz.write_points(cert_path, X_cert, res['energy_float'], 'certified 30-digit mpmath local minimum')

print('\n=== 2. Posted & Public 223 Polish Check ===', flush=True)
for name, p in [('CCD_223', D + 'mdz_points/223'), ('TV_223', D + 'tv/223.xyz'), ('unsub_pkg_223', D + 'mdz_223.xyz')]:
    Xp = dz.read_points(p)
    ep_raw = dz.energy(Xp)
    ep_pol, _ = dz.relax(Xp, gtol=1e-10)
    print(f'{name:14s}: raw={ep_raw:.10f} polished={ep_pol:.10f} margin_vs_cand={ep_pol - res["energy_float"]:+.6f}', flush=True)

print('\n=== 3. Alignment Overlaps ===', flush=True)
comps = [
    ('CCD_223', D + 'mdz_points/223'),
    ('TV_223', D + 'tv/223.xyz'),
    ('unsub_pkg_223', D + 'mdz_223.xyz'),
    ('PR1524_231', D + 'packaged_231.xyz'),
    ('PR1530_246', D + 'packaged_246.xyz'),
    ('PR1525_195', D + 'packaged_195.xyz'),
    ('un212', U + '/2026-12-19-0706/attempts/sigma-deep/followup/212_s92'),
    ('un241push', R + '/attempts/unpanelled-push/states/241_push_s601'),
    ('un249', U + '/2026-12-19-0706/attempts/sigma-deep/followup/249_s91'),
]
for name, p in comps:
    Xb = dz.read_points(p)
    cnt, rmax = ao.overlap(X_cert, Xb)
    print(f'overlap vs {name:14s} (N={len(Xb)}): {cnt} of {min(len(X_cert), len(Xb))} within 0.30, max={rmax:.3f}', flush=True)

print('\n=== 4. Motif, Bulk Crystal Alignment, and Tile ID ===', flush=True)
for cmd in [
    [PY, OLD_CODE + '/motif.py', cert_path, D + 'mdz_points/223'],
    [PY, OLD_CODE + '/align_crystal.py', cert_path, 'A15'],
    [PY, OLD_CODE + '/align_crystal.py', cert_path, 'sigma'],
    [PY, OLD_CODE + '/tile_id.py', cert_path],
]:
    print(subprocess.run(cmd, capture_output=True, text=True).stdout.strip(), flush=True)

print('\n=== 5. Shake-Adjacency Test (50 trials x 0.30 A from best subset-edit 223_from_own231_dls1) ===', flush=True)
sub_best = R + '/attempts/edit-bar/subset_v3/223_from_own231_dls1'
if os.path.exists(sub_best):
    Xs = dz.read_points(sub_best)
    rng = np.random.default_rng(123)
    hits = 0
    best_shake = 9e9
    for t in range(50):
        e, _ = dz.relax(Xs + rng.normal(scale=0.30, size=Xs.shape), gtol=1e-6, maxiter=500)
        if e < best_shake:
            best_shake = e
        if e < res['energy_float'] + 1e-4:
            hits += 1
    print(f'50 shakes (0.30 A) of 223_from_own231_dls1: best={best_shake:.8f}, hits<=cand+1e-4: {hits}/50 (cand={res["energy_float"]:.8f})', flush=True)
