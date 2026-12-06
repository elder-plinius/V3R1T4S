# Novelty skeptic verdict: Zn (Gupta, Cleri-Rosato) N = 107

context: subagent (Claude Code Agent tool, fresh context)

Object under test: result/Zn107.xyz (107 atoms, reduced units). Claimed E = -143.291815546716 eV.
My own evaluation (numpy, potential and parameters as in CLAIM.md): E = -143.29181554671595 eV, max|g| = 1.19e-12;
L-BFGS polish leaves it at -143.291815547 eV.

## 1. Live status (one plain curl each, User-Agent "V3R1T4S-panel (research checker)", no retries)

| UTC fetch time | HTTP | bytes | sha256 | URL |
|---|---|---|---|---|
| 2026-12-06T07:17:49Z | 200 | 19989 | 965d83b51b85fe897e0c5e5ee4a549ac32775c6e201bb59ede030d389b59c601 | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/table.html |
| 2026-12-06T07:17:50Z | 200 | 2696 | 519a73cbf87cf7dc6ddcb814ea35754c61fadd3873e302b7985e8c4f12a862ca | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta.html |
| 2026-12-06T07:17:51Z | 200 | 15051 | 9662d9a7fcf599815e22d6dae7fbdeac8b71cf7892f836284f2d0769383183c8 | https://www-wales.ch.cam.ac.uk/CCD.html (front page) |

(A first attempt at 07:17:45Z failed inside the local shell, a zsh word-splitting error, before any request left the machine; curl reported "blank argument". The fetches above are the first real requests.)

- Live table, N = 107 row: `107  C1  -143.279843` eV. This is byte-identical (same sha256) to the claim's copy data/Gupta_Zn_table.html.
- Status page (Gupta.html): unchanged since 26/3/2003. It invites improvements by email and lists no Zn update.
- CCD front page: the Gupta-related links are the Zn/Cd/Pb/Na page, Pb_Gupta.rar, Co, Ag141-310, alkaline-earth, LiNa and NaK. There is **no Zn improvement file**.
- To relabel neighbour cells I made one plain fetch each, all HTTP 200: Gupta/Cd/points/107 (07:19:03Z, sha256 8d2121a6...), Gupta/Cd/points/108 (07:19:04Z, 8438f4e3...), Gupta/Pb/points/107 (07:19:05Z, 7b96d77a...).

## 2. Literature and code searched

- Doye, PRB 68, 195418 (2003) / arXiv:cond-mat/0306225: the source of the table (-143.279843).
- Aguado et al., Nanoscale 2018 (C8NR05517C): Zn clusters up to N = 73 with refitted parameters / DFT. Not N = 107 and not the same potential.
- Lai, Hao, Guo, Wen, Fu, CPC (2025) 109655, author copy (LaietalCOMPHY2025.pdf, sha256 9bc75370...). The text was extracted and searched: it covers **silver only** (Ag11 to Ag310). There is no Zn, Cd or N = 107 Zn value.
- Web searches (2024 to 2026) for Zn/Cd Gupta global minima newer than Doye 2003 found nothing reporting Zn N = 107 or lower Zn Gupta energies.
- GitHub code search for the parameter triple "9.689 4.602 0.1477" returned 0 hits. A repo search for "zinc gupta cluster" returned 0 hits.
- V3R1T4S repo (read-only via gh api; pushed_at 2026-12-05T19:18:30Z):
  - TROPHY_CASE.md (100 lines): no Zn, Gupta or cluster entry.
  - known-knowns/ccd-gupta-murrell-mottram-metal-clusters/2026-10-17-zerbytheboss-8a42d501 (PR #374, merged): records for Zn_106 (-141.9309047390), Cd_71, Cd_84, Cd_94 and Cd_106. **No Zn_107 or Zn_108 record.** The Zn_106 record is a published neighbour-cell object, so I tested it below.
  - known-unknowns/.../ccd-gupta-murrell-mottram-metal-clusters.md: the bank entry. It reports no Zn 107 value.
  - Releases: none.
  - Pull requests: all 1295, open and closed. The only Gupta Zn PR is #374. A search for "Zn 107" matched only the unrelated PR #107.

## 3. Trivial-edit test (own code: numpy energy/gradient, gradient checked by finite differences; scipy L-BFGS-B, gtol 1e-9)

Relaxed posted CCD files: 106 = -141.928489351, 107 = -143.279843019, 108 = -144.635048170.

| Edit (all relaxed under the Zn potential) | trials | best E (eV) | trials landing on the result |
|---|---|---|---|
| (a) posted 108 minus each atom | 108 | -143.272886114 | 0 |
| (b) posted 106 plus one atom at random surface sites | 600 | -143.279843019 | 0 |
| (c1) posted 107, one atom moved to a surface site | 2500 | -143.279843019 | 0 |
| (c2) posted 107, two atoms moved | 1200 | -143.279843019 | 0 |
| repo Zn_106 record (-141.930904739) plus one atom | 800 | -143.279843019 | 0 |
| relabel: Cd posted 107 relaxed under Zn | 1 | -143.279843019 | 0 |
| relabel: Pb posted 107 relaxed under Zn | 1 | -143.176433932 | 0 |
| relabel: Cd posted 108 minus each atom, under Zn | 108 | -143.268496732 | 0 |
| relabel: repo Cd_106 record plus one atom, under Zn | 300 | -143.279843019 | 0 |

Program output line: `BEST trivial edit = -143.279843019; result = -143.291815547; margin = 0.011973 eV`.
The best trivial edit only gets back to the posted 107 basin. The result beats it by **0.011973 eV**, about 120 times the 1e-4 eV threshold.
That also holds against the named seed: posted 106 plus one atom relaxes to the posted 107 basin.

Structural distinctness from the polished posted 107:
- Sorted pair-distance spectra differ by up to 0.143 r0 (rms 0.0194).
- Coordination histograms (counts at CN 5..13) differ: posted [4,13,22,21,19,3,0,18,7], result [1,19,16,30,15,0,0,20,6].
- Inertia eigenvalues differ: posted 1.337/1.478/1.706, result 1.319/1.460/1.786.
- The energies differ by 0.012 eV.
These show a distinct minimum, not a relabelling or polish of the posted one.

## Verdict

- The result is 0.011973 eV below the live CCD value (-143.279843).
- No hosted CCD improvement file, published value (2003 to 2026 search) or V3R1T4S record for Zn N = 107 is lower or equal.
- Every trivial edit of the seed and of the neighbouring published objects tested here (CCD Zn 106/107/108, repo Zn_106, Cd/Pb relabels, repo Cd_106) gives at best -143.279843019. The result strictly beats that by much more than 1e-4 eV.
- The structure is distinct from the posted 107.

novelty: CONFIRMED (strict improvement, not a trivial edit)

pass: true
