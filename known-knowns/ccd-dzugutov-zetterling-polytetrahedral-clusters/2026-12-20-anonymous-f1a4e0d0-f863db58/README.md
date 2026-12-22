# Modified-Dzugutov cluster, N = 231: a square-triangle type Frank-Kasper packing 3.269 below the Cambridge Cluster Database row

## What
The 231-atom cluster in object/mdz_231.xyz has energy -616.771456023727 under the modified Dzugutov potential (A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4) and is a numerically certified local minimum (6 zero modes, no negative mode) lying 3.268722 below the N = 231 row (-613.502734) of the supplied copy of the Cambridge Cluster Database modified-Dzugutov table, which meets partial win p1 for that one size only, with a Frank-Kasper motif, without a Google Scholar search, and with no claim of global minimality or of any other size.

Status: CONFIRMED_PARTIAL (partial win p1). The full criterion is not claimed: its Google Scholar clause was not searched.

## Check it yourself
Run `sh verify-it-yourself/run_checks.sh` from this folder with Python 3 and NumPy. Set `V3R1T4S_PYTHON`
to the Python executable if needed. `PASS` requires the energy, gradient and margin checks and a
693 x 693 finite-difference Hessian with six zero modes and no negative modes.
Without NumPy the checker prints the scalar diagnostics and reports `INCOMPLETE`; the wrapper ends in `FAIL` (exit 2).

## Compared to
Cambridge Cluster Database, modified-Dzugutov table (Doye and Wales, Phys. Rev. Lett. 86, 5719, 2001), row N = 231,
-613.502734, https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html, fetched 2026-12-20T07:06:29Z and
2026-12-20T08:20:13Z (HTTP 200, page unchanged). No other public N = 231 object was found. Public mDz objects at other sizes:
V3R1T4S PR #375 (74, 134, 177, 241) and PR #1512 (138), T. V. Nguyen (42 sizes), quantavane (204..206), A. Olivier (74, 134, 177,
186). Beams of atom additions and deletions from the posted neighbours and from the public objects at 222, 223, 241 and 242 only
reach the row itself.

## Not claimed
- Not a proof of a global minimum: a lower certified local minimum, a putative global minimum at best.
- Not a new kind of order: square-triangle tilings, A15 and sigma phases are long known. The table is weak at this size once such
  packings are tried (panel/novelty.md: crystal cuts plus 8 s of surface search already beat the row; its best is 1.447 above this object).
- Only N = 231. The same search gave lower states at neighbouring sizes; 230 and 232 are this object minus or plus one atom. They
  are not claimed here.
- The same contributor holds unsubmitted objects at N = 195, 212, 223, 241 and 249. This object descends from none of them;
  growing or shrinking them reaches -614.229690 at best.
- Nothing about real materials: the energy is computed under a model pair potential.

## Corrections from the panel
- The claim text the panel judged gave "84 of 231" as the best A15 match. That is a true lower bound but far too low: the REPRODUCE
  skeptic found 155 of 231 with its own search (sigma: 202, the same as ours). It also raised the overlaps with our unsubmitted 241 and 249
  objects to at least 151 and 148 atoms.
- Of the 52 atoms with 12 neighbours, 42 have complete icosahedral shells (CRITERION skeptic).
None of this is in the confirmed sentence. The object was not changed.

## Credits
- Mikhail Dzugutov (the potential, Phys. Rev. A 46, R2984, 1992); Jonathan Doye and David Wales (the modified form, the table and
  the point files, PRL 86, 5719, 2001), https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html
- Frank and Kasper, Acta Cryst. 11, 184 (1958); 12, 483 (1959). The sigma phase of one-component Dzugutov systems:
  arXiv:cond-mat/0002243 and arXiv:cond-mat/0003159 (found by title in the arXiv search; not read in full).
- Sigma-like clusters for another potential: J. P. K. Doye, aluminium glue-potential clusters, arXiv:cond-mat/0301374.
- D. M. Deaven and K. M. Ho, Phys. Rev. Lett. 75, 288 (1995) (cut-and-splice). The relocation move follows the idea of dynamic
  lattice searching (X. Shao, L. Cheng, W. Cai).
- The other groups improving this table, all compared against: github.com/Thanh-Van-2001/cluster-minima-2026 (Zenodo
  10.5281/zenodo.24760234), github.com/arhancanli/quantavane-cluster-records, A. Olivier (Zenodo 10.5281/zenodo.23775350),
  V3R1T4S PRs #375 and #1512.
- Tools: NumPy, SciPy, mpmath.
