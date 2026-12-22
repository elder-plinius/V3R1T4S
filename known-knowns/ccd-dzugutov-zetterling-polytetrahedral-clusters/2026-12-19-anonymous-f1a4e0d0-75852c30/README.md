# Modified-Dzugutov cluster, N = 195: a sigma-phase fragment 2.168 below the Cambridge Cluster Database row

## What
Partial win p1 only: the N = 195 modified-Dzugutov cluster in object/mdz_195.xyz is a numerically certified local minimum with E = -515.443740399, which is 2.167796 below the recorded Cambridge Cluster Database table row (-513.275944) and below the polished posted file, with a sigma Frank-Kasper fragment motif; global optimality, the Google Scholar clause and hence the full criterion are not confirmed.

Status: CONFIRMED_PARTIAL (partial win p1). The full criterion is not claimed: its Google Scholar clause was not searched.

## Check it yourself
Run `sh verify-it-yourself/run_checks.sh` from this folder with Python 3 and NumPy. Set `V3R1T4S_PYTHON`
to the Python executable if needed. `PASS` requires the energy, gradient and margin checks and a
585 x 585 finite-difference Hessian with six zero modes and no negative modes.
Without NumPy the checker prints the scalar diagnostics and reports `INCOMPLETE`; the wrapper ends in `FAIL` (exit 2).

## Compared to
Cambridge Cluster Database, modified-Dzugutov table (Doye and Wales, Phys. Rev. Lett. 86, 5719, 2001), row N = 195,
-513.275944, https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html, fetched 2026-12-19T07:07:04Z and
2026-12-19T07:56:08Z (HTTP 200, page unchanged). No other public N = 195 object was found. Public mDz objects at other sizes:
V3R1T4S PR #375 (74, 134, 177, 241) and PR #1512 (138), T. V. Nguyen (42 sizes), quantavane (204..206), A. Olivier (74, 134, 177,
186). Beams of atom additions and deletions from the posted neighbours and from the public objects at 186 and 204..206 only
reach the row itself.

## Not claimed
- Not a proof of a global minimum: a lower certified local minimum, a putative global minimum at best.
- The motif is a known crystal phase. Plain relaxed sigma cuts stay above the table row, but sigma cuts plus a short surface
  optimisation already beat it (best -514.952 in panel/novelty.md), so the table is weak here. The object is 0.492 lower.
- Only N = 195. States below the table at other sizes are not claimed here.
- The same contributor holds unsubmitted objects at N = 212, 223, 241 and 249. This object descends from none of them.
- Nothing about real materials: the energy is computed under a model pair potential.

## Correction history
The first panel failed this claim on REPRODUCE: the text said 160 atoms match a sigma crystal (it is all 195) and that at most
123 atoms align with our 241 object (124 was found). The text was corrected, the object was not changed, and three new
skeptics judged the corrected claim. The first round is in panel/round1/.

## Credits
- Mikhail Dzugutov (the potential, Phys. Rev. A 46, R2984, 1992); Jonathan Doye and David Wales (the modified form, the table and
  the point files, PRL 86, 5719, 2001), https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html
- The sigma phase of one-component Dzugutov systems: arXiv:cond-mat/0002243 and arXiv:cond-mat/0003159 (found by title in the
  arXiv search; not read in full). Frank and Kasper, Acta Cryst. 11, 184 (1958); 12, 483 (1959).
- Sigma-like clusters are known for another potential: J. P. K. Doye, aluminium glue-potential clusters,
  arXiv:cond-mat/0301374 (precedent pointed out by the NOVELTY skeptic).
- D. M. Deaven and K. M. Ho, Phys. Rev. Lett. 75, 288 (1995) (cut-and-splice). The relocation move follows the idea of dynamic
  lattice searching (X. Shao, L. Cheng, W. Cai).
- The other groups improving this table, all compared against: github.com/Thanh-Van-2001/cluster-minima-2026 (Zenodo
  10.5281/zenodo.24760234), github.com/arhancanli/quantavane-cluster-records, A. Olivier (Zenodo 10.5281/zenodo.23775350),
  V3R1T4S PRs #375 and #1512.
- Tools: NumPy, SciPy, mpmath.
