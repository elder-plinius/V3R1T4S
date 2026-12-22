# Modified-Dzugutov cluster, N = 223: an A15-type Frank-Kasper packing 3.406 below the Cambridge Cluster Database row

## What
Partial win p1 is confirmed for the single N = 223 cluster in object/mdz_223.xyz as a certified modified-Dzugutov local minimum with 30-digit polished energy -593.92414488825532626 (3.405897 below the re-fetched CCD table row -590.518248, 3.405897 below polished posted 223, and 3.138298 below data/tv_223.xyz at -590.78584647) exhibiting an A15-type Frank-Kasper polytetrahedral packing motif, while the full success criterion is not claimed or met because the required Google Scholar search was not performed.

Status: CONFIRMED_PARTIAL (partial win p1). The full criterion is not claimed: its Google Scholar clause was not searched.

## Check it yourself
Run `sh verify-it-yourself/run_checks.sh` from this folder with Python 3 and NumPy (`V3R1T4S_PYTHON` pointing at a Python that has NumPy if `python3` does not). Expected last line: `PASS`.
Standard-library Python checks the energy, gradient, and margin, and reports `INCOMPLETE` with `FAIL` (exit 2) when NumPy is missing; with NumPy it also checks the 669 x 669 finite-difference Hessian (requiring 6 zero modes and 0 negative modes).

## Compared to
Cambridge Cluster Database, modified-Dzugutov table (Doye and Wales, Phys. Rev. Lett. 86, 5719, 2001), row N = 223,
-590.518248, https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html, fetched 2026-12-22T12:02:14Z,
re-fetched 2026-12-22T12:44:58Z, and independently fetched by NOVELTY at 2026-12-22T12:46:36Z (all HTTP 200, byte-identical).
Lowest known public N = 223 object: T. V. Nguyen (github.com/Thanh-Van-2001/cluster-minima-2026, Zenodo 10.5281/zenodo.24760235),
N = 223 at -590.7858464717 (3.138298 above this object).
Other public mDz objects: V3R1T4S PR #375 (74, 134, 177, 241), PR #1512 (138), PRs #1524, #1525, and #1530 (231, 195, and 246,
same contributor), quantavane (204..206), A. Olivier (74, 134, 177, 186), L. Faafiti (Zenodo 10.5281/zenodo.25502317:
74, 97, 98, 99, 103, 134, 177, 188, 241).
Width-20 beams from posted neighbours 220..226 and Nguyen 222 reach -590.63936763 at best; beams from PRs #1524/#1525/#1530
reach -592.25098717 (`own231_to223`) and -592.06553232 (`own246_to223`). Subset edits + 180 s lattice search from PR #1524 (231)
and PR #1530 (246) reach -593.41294448 and -593.04483387 at best, 0.511200 and 0.879311 above this object (`how-we-built-it/edit_bars_223.txt`).

## Not claimed
- Not a proof of a global minimum: a lower certified local minimum, a putative global minimum at best.
- Not a new kind of order: A15 and Frank-Kasper phases are long known, and the CCD row is weak at this size (a fresh 120 s tiling-only
  search reaches -591.66390435, 1.146 below the CCD row, still 2.260 above this object).
- Only N = 223. The same contributor holds unsubmitted (not public) packages at N = 212, 223 (at -591.48039922, superseded by this
  object), 241, and 249, plus unpanelled states at 212 (-562.39995117), 241 (-643.84764089), and 249 (-666.59212115). This object
  descends from none of them; beams and subset edits from them reach -592.47316829 at best (1.450977 above this object).
- Nothing about real materials: the energy is computed under a model pair potential.

## Credits
- Mikhail Dzugutov (the potential, Phys. Rev. A 46, R2984, 1992); Jonathan Doye and David Wales (the modified form, the table and
  the point files, PRL 86, 5719, 2001), https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html
- Frank and Kasper, Acta Cryst. 11, 184 (1958); 12, 483 (1959).
- D. M. Deaven and K. M. Ho, Phys. Rev. Lett. 75, 288 (1995) (cut-and-splice). The relocation move follows dynamic lattice
  searching (X. Shao, L. Cheng, W. Cai).
- Public comparators: github.com/Thanh-Van-2001/cluster-minima-2026 (Zenodo 10.5281/zenodo.24760235),
  github.com/arhancanli/quantavane-cluster-records, A. Olivier (Zenodo 10.5281/zenodo.23775350),
  L. Faafiti (Zenodo 10.5281/zenodo.25502317), V3R1T4S PRs #375 and #1512.
- Tools: NumPy, SciPy, mpmath.
