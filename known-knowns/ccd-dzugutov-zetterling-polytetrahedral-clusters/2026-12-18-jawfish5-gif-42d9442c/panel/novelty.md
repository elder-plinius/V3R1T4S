# Novelty review: modified-Dzugutov N = 138 (PR 1512)

context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle (claim/) and the novelty task; public sources and the public elder-plinius/V3R1T4S repository were queried as the novelty mandate requires. No prior panel files were read.

role: novelty
target: ccd-dzugutov-zetterling-polytetrahedral-clusters
cell: modified Dzugutov (mDzugutov), N = 138
object: claim/object/mDzugutov_138.txt
object sha256: 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1
claimed energy: -353.652112900508 (certified local minimum; not claimed to be a global minimum)

## 1. Primary table and status page (fetched once each, no retries)

| URL | fetch time (UTC) | HTTP | result |
|---|---|---|---|
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html | 2026-12-27T17:44:03Z | 200 | row N = 138: -353.530975 (sha256 68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f, identical to the 2026-12-18 snapshot cited in claim/prereg/PREREG.md) |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html | 2026-12-27T17:44:04Z | 200 | status page still invites improvements by email; lists no updated values (sha256 80789f7bb6b5b54307f9bb53a025ec3c54430fcb30bdcd272cfba8921b7367ad) |

Neighbouring rows on the same table: N = 136 -347.997584, N = 137 -350.766455, N = 139 -356.286129.

Margin of the object against the live table row: -353.530975 - (-353.652112900508) = 0.121137901, which rounds to the claimed 0.121138.

## 2. Literature, code and repository search (last 24 months)

- arXiv API (Dzugutov AND cluster, newest first): newest hits are cond-mat/0610395 (2006), cond-mat/0205374, cond-mat/0109057, cond-mat/0011018. No arXiv paper from the last 24 months reports modified-Dzugutov cluster minima.
- DataCite query "Dzugutov": three relevant deposits of lower modified-Dzugutov minima, none covering N = 138:
  - 10.5281/zenodo.23775349 / .23775350 (Olivier, 2026-10-29): mDz N = 74, 134, 177, 186 (and Z1 54, 68).
  - 10.5281/zenodo.24760234 / .24760235 (Nguyen, Thanh Van, 2026-12-02): 42 modified-Dzugutov sizes. The GitHub mirror Thanh-Van-2001/cluster-minima-2026 (master, pushed 2026-12-02) lists xyz/mDzugutov_136, _137, _142 and no _138 or _139. Its N = 137 structure has E = -351.272890085654 (a different cell; it cannot give an N = 138 structure by deletion, restriction, relabelling, symmetry or polish).
  - 10.5281/zenodo.25502316 / .25502317 (Faafiti, 2026-12-21): release zip downloaded and inspected; modified-Dzugutov N = 74, 97, 98, 99, 103, 134, 177, 188, 241. No N = 138.
- GitHub arhancanli/quantavane-cluster-records (pushed 2026-12-12, no releases): records.tsv lists modified-Dzugutov N = 204, 205, 206 only.
- Web search for modified-Dzugutov cluster minima returned the CCD table and the deposits above.
- elder-plinius/V3R1T4S TROPHY_CASE.md (main): no Dzugutov entry.
- elder-plinius/V3R1T4S known-knowns/: no ccd-dzugutov-zetterling-polytetrahedral-clusters directory on the default branch (98 family directories listed).
- elder-plinius/V3R1T4S pull requests matching "Dzugutov" (open and closed, 6 hits): 1512 (this claim, excluded), 375 (mDzugutov N = 74, 134, 177, 241 plus Z1/Z2), 1524 (N = 231), 1525 (N = 195), 1530 (N = 246), 1543 (N = 223). A search for "N = 138" with Dzugutov returns only 1512. No other PR claims a modified-Dzugutov N = 138 value.

No competing or lower published or submitted modified-Dzugutov N = 138 value was found.

## 3. Comparison with published structures for this cell and neighbouring cells

Posted CCD point files, fetched 2026-12-27T17:44:04Z to 17:44:06Z, all HTTP 200:

| file | sha256 | header energy |
|---|---|---|
| mDzugutov/points/137 | 45fedffb3e5c32a3dbba46a605bcf7bb1d4e6b743d36c612ddb929fb3eaed3c6 | -350.7664552889 |
| mDzugutov/points/138 | 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29 | -353.5309754234 |
| mDzugutov/points/139 | 024dbd0a069ce44c3c924ada26f9ae0a93144f9c5d87cc4f94b723ff8b47f90b | -356.2861286341 |

Energies use the CCD modified-Dzugutov constants (A 3.00, m 4, c 0.52, a 1.65, B 2.109, d 0.55, b 1.94); local polish is scipy L-BFGS-B with the analytic gradient, vectorized NumPy.

- Object as given: E = -353.652112900508; polished: -353.652112900508 (max gradient component 4.5e-14).
- CCD 138 as posted: -353.530975423400; polished: -353.530975473714. The object is lower by 0.121137427, which rounds to the claimed 0.121137.
- CCD 137 polished: -350.766455361400. CCD 139 polished: -356.286128660245.
- Sorted pair-distance spectrum (9453 pairs), object vs polished CCD 138: max absolute difference 1.146649, RMS 0.210095. The object is not the CCD 138 structure, nor a relabelling, rigid motion, symmetry copy or local polish of it (all of those preserve the pair-distance spectrum).

Single-atom deletion plus local polish (all 139 deletions, L-BFGS-B maxiter 300, gtol 1e-6; no deletion landed within 0.05 of the claim, so none needed tightening):

| source | deletions | lowest polished energy | deleted atom index | best minus claim |
|---|---|---|---|---|
| CCD 139 polished | 139 | -353.481698576102 | 2 | +0.170414324 |
| CCD 139 as posted | 139 | -353.481698576102 | 2 | +0.170414324 |

Best eight deletion energies: -353.481698576, -353.216558714, -353.184369543, -353.171193379, -353.148666102, -353.145700212, -353.142708724, -353.140906928. No deletion reaches or beats -353.652112900508. The best deletion is even above the CCD 138 table value -353.530975, so this edit does not improve on the published N = 138 structure either.

The claim does not present the object as seeded from a published object, and no trivial edit of a published structure checked here (polish of CCD 138, or any single-atom deletion of CCD 139 followed by polish) reproduces or beats it.

## 4. Verdict

The object energy -353.652112900508 is strictly below the live CCD table row -353.530975, the polished CCD N = 138 point file -353.530975473714, and the best single-atom deletion of CCD N = 139 after local polish, -353.481698576. No lower or equal modified-Dzugutov N = 138 value was found in the literature, code deposits, TROPHY_CASE.md, known-knowns/ or the open and closed pull requests. The result strictly beats everything known for this cell. This verdict covers novelty only; certification of the local minimum belongs to the other reviews.

pass: true
