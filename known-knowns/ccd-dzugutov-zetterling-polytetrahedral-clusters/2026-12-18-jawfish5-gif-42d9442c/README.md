# Modified-Dzugutov N = 138 (Cambridge Cluster Database): a lower certified local minimum

Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).

Status: CONFIRMED_SOLUTION

Original discovery date: 2026-12-18. Prospective preregistration, fresh replication and fresh panel date: 2026-12-27.

confirmed_scope: object/mDzugutov_138.txt is a certified local minimum of the modified Dzugutov potential with 40-digit energy -353.652112900508, 40-digit gradient 2-norm 1.0032e-24 and exactly 6 near-zero Hessian modes with no negative mode, lying 0.121137901 below the live CCD modified-Dzugutov table value -353.530975 for N = 138 and 0.121137427 below the polished posted CCD N = 138 structure, with no claim of global optimality.

## What
object/mDzugutov_138.txt is a certified local minimum of the modified Dzugutov potential with 40-digit energy -353.652112900508, 40-digit gradient 2-norm 1.0032e-24 and exactly 6 near-zero Hessian modes with no negative mode, lying 0.121137901 below the live CCD modified-Dzugutov table value -353.530975 for N = 138 and 0.121137427 below the polished posted CCD N = 138 structure, with no claim of global optimality.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (Python 3 with numpy; a few seconds on a laptop). Expected last line: `PASS`.
With `V3R1T4S_POSTED_138` set to the CCD posted point file mDzugutov/points/138, it also polishes the posted structure.
The file object/mDzugutov_138.txt holds 138 lines of x y z in the reduced units of the CCD tables (about 28 significant digits).
Its sha256 is 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1.

## Compared to
| table | cell | value | URL | fetched (UTC) |
|---|---|---|---|---|
| Cambridge Cluster Database, modified Dzugutov (Doye, Wales, Simdyankin 2001) | N = 138 | -353.530975 | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html | 2026-12-18T19:12:49Z (HTTP 200, sha256 68d9e0fa...2c2f; same bytes at 19:06:53Z) |

New value: -353.652112900508, 0.121138 lower than the table entry (the win margin is 1e-4). The posted N = 138 point
file (sha256 81ff778f...bd29) has energy -353.530975423400 as published and polishes to -353.530975473714, which is
0.121137 above the new structure. The new structure is in a different basin: the largest difference between the
sorted pair-distance spectra of the two structures is about 1.15.

Other reports checked for N = 138 (details in the-record-we-beat/PRIOR_ART.md):
- T. V. Nguyen, Zenodo doi:10.5281/zenodo.24760234 (3 Dec 2026), GitHub Thanh-Van-2001/cluster-minima-2026 commit 7d9294e:
  42 modified-Dzugutov sizes, including 136 and 137 but not 138.
- V3R1T4S PR #375 (opened 18 Oct 2026): modified-Dzugutov improvements at N = 74, 134, 177, 241; its 502-file audit lists
  N = 138 only as matching the CCD table.
- A. Olivier, Zenodo doi:10.5281/zenodo.23775350 (29 Oct 2026): modified Dzugutov N = 74, 134, 177, 186.
- DataCite and arXiv searches for Dzugutov cluster minima: no other lower N = 138 value found.

## Not claimed
- Not a global minimum: a lower certified local minimum (putative global minimum) only.
- No claim about real materials: the energy is for one empirical model pair potential in reduced units.
- No claim about any other size or potential.
- The prior-art check is the set of sources listed above and in the-record-we-beat/PRIOR_ART.md, not an exhaustive
  Google Scholar crawl.
- Original discovery and packaging date: 2026-12-18. That discovery run had no preregistration ("No PREREG.md was frozen before this search, so none is included." in how-we-built-it/README.md). The original 2026-12-18 panel files are archived untouched in how-we-built-it/panel-history-2026-12-18/.
- Prospective preregistration, fresh replication and fresh three-skeptic panel date: 2026-12-27. The files now in panel/ are those fresh independent reviews (reproduce, novelty and criterion, each pass: true). See panel/gate.md.

## Credits
- J. P. K. Doye, D. J. Wales and S. I. Simdyankin, "Global optimization and the energy landscapes of Dzugutov clusters",
  Faraday Discuss. 118, 159 (2001); J. P. K. Doye and D. J. Wales, "Polytetrahedral clusters", Phys. Rev. Lett. 86, 5719 (2001);
  and the Cambridge Cluster Database (D. J. Wales et al.), https://www-wales.ch.cam.ac.uk/CCD.html
- M. Dzugutov, Phys. Rev. A 46, R2984 (1992) (the original potential).
- Basin hopping: D. J. Wales and J. P. K. Doye, J. Phys. Chem. A 101, 5111 (1997).
- T. V. Nguyen, "New putative global minima for modified-Dzugutov, Z1 and Z2 clusters", Zenodo, 3 Dec 2026,
  doi:10.5281/zenodo.24760234 (CC-BY-4.0). Nguyen's N = 136 and N = 137 structures were supplied to the solver as
  neighbour inputs for its graft phase.
- Zerbytheboss / HindsightWise, V3R1T4S PR #375 (18 Oct 2026), and A. Olivier, Zenodo doi:10.5281/zenodo.23775350
  (29 Oct 2026), checked as earlier community improvements.
- numpy.
