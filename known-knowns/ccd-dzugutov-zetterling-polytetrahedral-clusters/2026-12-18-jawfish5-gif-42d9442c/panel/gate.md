# Honesty gate: modified-Dzugutov N = 138

status: CONFIRMED_SOLUTION
confirmed_scope: object/mDzugutov_138.txt is a certified local minimum of the modified Dzugutov potential with 40-digit energy -353.652112900508, 40-digit gradient 2-norm 1.0032e-24 and exactly 6 near-zero Hessian modes with no negative mode, lying 0.121137901 below the live CCD modified-Dzugutov table value -353.530975 for N = 138 and 0.121137427 below the polished posted CCD N = 138 structure, with no claim of global optimality.

## Fresh independent panel (2026-12-27)

The three files now in panel/ are fresh independent skeptic reviews written on 2026-12-27, each in its own fresh subagent context. Each ends with pass: true.

- reproduce: panel/reproduce.md. context: fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle and the reproduce task. Verdict: pass: true.
- novelty: panel/novelty.md. context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle (claim/) and the novelty task; public sources and the public elder-plinius/V3R1T4S repository were queried as the novelty mandate requires. No prior panel files were read. Verdict: pass: true.
- criterion: panel/criterion.md. context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle and the criterion task. recommended_status: CONFIRMED_SOLUTION. Verdict: pass: true.

The confirmed_scope line above is copied character-for-character from panel/criterion.md.

## Prospective preregistration and fresh replication (2026-12-27)

- Preregistration: how-we-built-it/PREREG.md, frozen_utc 2026-12-27T17:29:43Z, sha256 9d35508cb70d0e83fb42a2a0ba26e4cc7a3c30a885ea713b9200e9dd910be07e. It prospectively registers a replication of the fixed object object/mDzugutov_138.txt (sha256 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1), which was discovered on 2026-12-18. It does not preregister the original discovery search.
- Fresh replication receipt: verify-it-yourself/REPLICATION_RECEIPT_2026-12-27.md, sha256 232ba1dbd7dfe64ecbb00ec73fd696ae5eee7bffc279a494ed0cec9fa3d7b06a. The replication started at 2026-12-27T17:30:08Z, 25 s after the preregistration freeze, and ended at 2026-12-27T17:30:23Z. The frozen checker passed, and the preregistered negative controls were rejected as expected.
- The fresh three-skeptic panel above ran after the replication.

## Historical disclosure (2026-12-18)

The original discovery and packaging date is 2026-12-18, distinct from the prospective preregistration, fresh replication and fresh panel date of 2026-12-27. The original 2026-12-18 discovery and packaging predated PREREG.md: no preregistration was frozen before the discovery search, and how-we-built-it/README.md keeps that original disclosure unchanged ("No PREREG.md was frozen before this search, so none is included."). The 2026-12-27 preregistration does not apply retroactively to the 2026-12-18 discovery. The original 2026-12-18 panel files, reproduce.md, novelty.md, criterion.md and gate.md, as committed in ed02d18c0c75155351bb299e25055bc05156425a, are archived untouched in how-we-built-it/panel-history-2026-12-18/.
