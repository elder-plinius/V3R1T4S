# Gupta Zn N = 107 (Cambridge Cluster Database): a lower certified local minimum

## What
The 107-atom structure in result/Zn107.xyz is a certified local minimum (30-digit ||g|| = 5.8e-12, exactly 6 Hessian zero modes, no negative modes) of the Cleri-Rosato zinc Gupta potential that reproduces all 123 posted Cambridge Cluster Database Zn energies to 5e-7 eV, with energy -143.291815546716 eV, 0.011973 eV below both the live CCD table N = 107 entry (-143.279843 eV, re-fetched 2026-12-06T07:08:45Z) and the polished posted N = 107 structure, and below every hosted improvement or published value my search found; it is not shown to be a global minimum.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (Python 3 with numpy; about 30-60 s on a laptop). Expected last line: `PASS`.
With `V3R1T4S_POSTED_107` set to the CCD posted point file 107 (and scipy), it also polishes the posted structure.
The file object/Zn107.txt (the panel's claim/result/Zn107.xyz, same bytes) is in reduced units (r0), 25 significant digits.

## Compared to
| table | cell | value | URL | fetched (UTC) |
|---|---|---|---|---|
| Cambridge Cluster Database, Gupta Zn (Doye 2003) | N = 107 | -143.279843 eV | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/table.html | 2026-12-06T07:06:55Z (HTTP 200; same bytes in the panel's fetches) |

New value: -143.291815546716 eV, 0.011973 eV lower (the bank margin is 1e-4 eV). The posted N = 107 structure polishes
to -143.279843018878 eV. No hosted Zn improvement file; Lai et al. (CPC 2025) cover Ag only; the V3R1T4S record for
this target (known-knowns/ccd-gupta-murrell-mottram-metal-clusters/2026-10-17-zerbytheboss-8a42d501) has Zn 106 but
not Zn 107, and adding one atom to its Zn_106 does not reach this structure (novelty panel).

## Not claimed
- Not a global minimum: a lower certified local minimum (putative global minimum) only.
- No claim about real zinc clusters: an energy under one empirical model potential (Cleri-Rosato Gupta parameters).
- No claim about any other size or metal. The same structure relaxed under the Cd parameters lies below the Cd 107
  row; that is a separate cell, not panelled here.
- The published-value check is a web/arXiv search plus the CCD and this repo, not an exhaustive Google Scholar crawl.

## Credits
- J. P. K. Doye, "Identifying structural patterns in disordered metal clusters", Phys. Rev. B 68, 195418 (2003),
  arXiv:cond-mat/0306225, and the Cambridge Cluster Database (D. J. Wales et al.), https://www-wales.ch.cam.ac.uk/CCD.html
- F. Cleri and V. Rosato, Phys. Rev. B 48, 22 (1993) (parameters); R. P. Gupta, Phys. Rev. B 23, 6265 (1981).
- Basin hopping: D. J. Wales and J. P. K. Doye, J. Phys. Chem. A 101, 5111 (1997).
- Zerbytheboss, the earlier V3R1T4S Zn/Cd Gupta record (2026-10-17), checked as a neighbour.
- numpy, scipy, mpmath.
