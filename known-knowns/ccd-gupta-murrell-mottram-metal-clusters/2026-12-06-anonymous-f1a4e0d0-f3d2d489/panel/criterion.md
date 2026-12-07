# CRITERION skeptic verdict: Zn (Gupta, Cleri-Rosato), N = 107

context: subagent (Claude Code Agent tool, fresh context)

Inputs read: only the claim package (the claim text, RUN_IT_YOURSELF.md, the CCD Zn table and posted point files listed in the-record-we-beat/TABLE.md, and object/Zn107.txt), plus one live fetch of the Zn table and web searches. All code is my own (numpy/scipy/mpmath), written from the formula and parameters in the claim text (A = 0.1477, xi = 0.8900, p = 9.689, q = 4.602, reduced units). object/Zn107.txt sha256 = f3d2d489a948da00ecf9ca0aaf3f0eb92632f1aec6e57425d0b8b52a465b787b, which matches the claim. The file has 107 atoms.

## Clause 1: calibration (ten posted files to 1e-5 eV)
I evaluated all 123 posted point files in the CCD archive https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/points/all.tar (N = 3..125) against the energies I parsed from the CCD Zn table https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/table.html.
- worst |E_mine - E_table| over all 123 files = 4.98e-07 eV. That is 20x under the 1e-5 tolerance, using 123 files where only 10 are required.
- samples: N=106 -141.9284894 vs -141.928489; N=107 -143.2798430 vs -143.279843 (diff -1.9e-08); N=108 -144.6350482 vs -144.635048.
- check of my analytic gradient against finite differences on a perturbed geometry: -0.27859153580 vs -0.27859153562, and 0.47137227007 vs 0.47137227099.
PASS.

## Clause 2a: margin vs the live table, re-fetched immediately before judging
- I fetched the table once with plain curl at 2026-12-06T07:08:45Z: HTTP 200, 19989 bytes, sha256 965d83b5...c601. It is byte-identical to the table copy recorded in the-record-we-beat/TABLE.md and to the Oxford mirror https://doye.chem.ox.ac.uk/jon/structures/Gupta/Zn/table.html.
- live N=107 entry: -143.279843 (point group C1).
- E_claim (double) = -143.291815546716. E_claim (mpmath, 30 digits) = -143.2918155467158692794026.
- margin = 0.011973 eV, which is about 120x the required 1e-4 eV. STRICTLY LOWER. PASS.

## Clause 2b: hosted CCD improvement files
Neither the live Zn table nor the status page https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta.html links to any improvement or update file. The table page contains no "improv/new/lower/update" text, and the only links are the points files and all.tar. I found no hosted improvement for Zn N=107. PASS, to the extent that the pages can be inspected.

## Clause 2c: published values (arXiv / Scholar-style search)
I ran web searches on Zn Gupta / Cleri-Rosato clusters, N=107, and work after Doye 2003. They turned up:
- Doye PRB 68, 195418 (2003) / cond-mat/0306225, which is the table source.
- Aguado et al., Nanoscale 2018 ("Are zinc clusters really amorphous?"), N <= 73 only.
- a 2004 finite-temperature Zn GA/BH study, which does not revisit the N=107 energy.
- Lai et al., CPC 2025 (iterated dynamic lattice search), which is about Ag.
None reports a Zn Gupta N=107 energy below -143.279843. Caveat: this was a web search, not an exhaustive Google Scholar crawl, so the clause holds only as far as a best-effort search can show. PASS (search-limited).

## Clause 3: certification
- 30-digit (mpmath dps=30) gradient at object/Zn107.txt as posted, with no further polish: ||g||_2 = 5.8347e-12, max|g| = 1.1868e-12 (eV per r0). This is below 1e-10. PASS.
- 321x321 Hessian in double precision (central differences of the analytic gradient, h = 1e-5, symmetrized):
  - lowest eigenvalues: -9.157e-10, -8.194e-10, -7.942e-10, -6.782e-13, 1.320e-11, 2.150e-11, then 9.678e-02, 1.576e-01, 1.978e-01.
  - count with |lambda| < 1e-6: 6. Count below -1e-6: 0.
  - the gap to the 7th mode (0.0968) is clean.
  PASS.
- sanity checks: min pair distance 0.9304 r0, max radius 3.030 r0 (the posted file's is 2.927). The cluster is compact, with no evaporated atoms.

## Clause 4: polished posted file margin
I polished the CCD posted point file 107 (member 107 of https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/points/all.tar) with L-BFGS-B (gtol 1e-12).
- raw energy -143.279843019; polished -143.279843018878, max|g| 6.3e-09.
- its Hessian also has 6 zero modes and 0 negative modes (7th eigenvalue 0.1011), so it is a distinct minimum.
- polished posted minus claim = +0.011973 eV, which is at least 1e-4. PASS.

## Null-model and hidden-quantifier checks
- A permutation, rotation or reflection of the posted structure? No. The two energies differ by 0.012 eV and both are true minima, so they are distinct minima.
- Stretched definitions: the claim says "certified local minimum", not global, which is correct. The parameter set is the one that reproduces the table to 5e-7 eV on all 123 files, so it was not changed to fit the result.
- Partial wins: none is needed, because all clauses of the full criterion are met. The one soft point is that the published-value clause rests on a best-effort literature search.

confirmed_scope: The 107-atom structure in object/Zn107.txt is a certified local minimum (30-digit ||g|| = 5.8e-12, exactly 6 Hessian zero modes, no negative modes) of the Cleri-Rosato zinc Gupta potential that reproduces all 123 posted Cambridge Cluster Database Zn energies to 5e-7 eV, with energy -143.291815546716 eV, 0.011973 eV below both the live CCD table N = 107 entry (-143.279843 eV, re-fetched 2026-12-06T07:08:45Z) and the polished posted N = 107 structure, and below every hosted improvement or published value my search found; it is not shown to be a global minimum.

pass: true
