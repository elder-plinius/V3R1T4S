#!/usr/bin/env python3
"""Push unpanelled best states (223, 249, 212, 241, 236, 239) with fresh tiling carves using dls."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
U = os.path.dirname(R)
DLS = os.path.join(R, 'lib', 'dls')
OUT = os.path.join(R, 'attempts', 'unpanelled-push', 'states')
os.makedirs(OUT, exist_ok=True)

SEEDS = {
    223: [f'{U}/2026-12-20-0706/attempts/merge/states/223_m401',
          f'{U}/2026-12-19-0706/attempts/sigma-deep/followup/223_s92'],
    249: [f'{U}/2026-12-19-0706/attempts/sigma-deep/followup/249_s91',
          f'{U}/2026-12-20-0706/attempts/merge/states/249_m401'],
    212: [f'{U}/2026-12-19-0706/attempts/sigma-deep/followup/212_s92'],
    241: [f'{U}/2026-12-19-0706/attempts/sigma-deep/followup/241_s92'],
    236: [f'{U}/2026-12-21-0706/attempts/merge-deep/states/236_m502'],
    239: [f'{U}/2026-12-21-0706/attempts/merge-deep/states/239_m502'],
}

# Build job list: (N, secs, seed, outpath, parents)
jobs = []
for N, pars in SEEDS.items():
    pars = [p for p in pars if os.path.exists(p)]
    n_seeds = 4 if N in (223, 249) else 2
    for s in range(1, n_seeds + 1):
        jobs.append((N, 120, 600 + s, f'{OUT}/{N}_push_s{600+s}', pars))

def run_job(j):
    N, secs, seed, out, pars = j
    cmd = [DLS, str(N), str(secs), str(seed), out] + pars
    p = subprocess.run(cmd, capture_output=True, text=True)
    end_lines = [l for l in p.stdout.splitlines() if l.startswith('END')]
    return f'{N} s{seed}: ' + (end_lines[-1] if end_lines else p.stdout.strip()[-120:])

with ThreadPoolExecutor(max_workers=6) as ex:
    res = list(ex.map(run_job, jobs))

for line in res:
    print(line, flush=True)
