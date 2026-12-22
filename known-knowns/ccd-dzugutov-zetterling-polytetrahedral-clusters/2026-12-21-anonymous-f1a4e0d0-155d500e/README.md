# Modified-Dzugutov cluster, N = 246: an A15-like Frank-Kasper packing 3.952 below the Cambridge Cluster Database row

## What
The 246-particle configuration in claim/object/mdz_246.xyz is a certified local minimum of the CCD modified Dzugutov potential (30-digit polish to |g| 1.4e-27, 6 zero modes, no negative mode) with an A15-like Frank–Kasper motif and energy -658.3523668105, which is 3.951626 below the N = 246 row of the archived table copies (-654.400741) and below every N = 246 value in the arXiv search and the listed public objects, so it meets partial win p1 but not the full criterion, because Google Scholar was not searched.

Status: CONFIRMED_PARTIAL (partial win p1). The full criterion is not claimed: its Google Scholar clause was not searched.

The panel used `claim/object/mdz_246.xyz` in the run folder. The same coordinates are in `object/mdz_246.xyz` here.

## Check it yourself
Run `sh verify-it-yourself/run_checks.sh` from this folder with Python 3 and NumPy. Set `V3R1T4S_PYTHON`
to the Python executable if needed. `PASS` requires the energy, gradient and margin checks and a
738 x 738 finite-difference Hessian with six zero modes and no negative modes.
Without NumPy the checker prints the scalar diagnostics and reports `INCOMPLETE`; the wrapper ends in `FAIL` (exit 2).

## Compared to
Cambridge Cluster Database, modified-Dzugutov table (Doye and Wales, Phys. Rev. Lett. 86, 5719, 2001), row N = 246,
-654.400741, https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html, fetched 2026-12-21T07:07:09Z and
2026-12-21T08:25:04Z (HTTP 200, page unchanged). No other public N = 246 object was found. Public mDz objects at other sizes:
V3R1T4S PR #375 (74, 134, 177, 241), PR #1512 (138), PRs #1524 and #1525 (231 and 195, same contributor), T. V. Nguyen (42 sizes),
quantavane (204..206), A. Olivier (74, 134, 177, 186). Beams of atom additions and deletions from the posted neighbours 243..249 and
from the public objects at 241, 242 and 244 only reach the row itself; growth from the public 231 object reaches -656.977.

## Not claimed
- Not a proof of a global minimum: a lower certified local minimum, a putative global minimum at best.
- Not a new kind of order: A15 and Frank-Kasper phases are long known, and the row is weak at this size (a fresh tiling-only search
  reaches 2.78 below it; panel/novelty.md).
- Only N = 246. The same search gave lower states at 243, 244, 245 and 247, the same family give or take atoms. They are not claimed.
- The same contributor holds unsubmitted objects at N 212, 223, 241 and 249, and lower unpanelled states at 241 and 249. This object
  descends from none of them. Edits of them reach -658.027098 at best, 0.325269 above this object (how-we-built-it/edit_bars_246.txt).
- Nothing about real materials: the energy is computed under a model pair potential.

## Corrections from the panel
- CLAIM.md listed overlaps with our unsubmitted objects but left out the 223 object: at least 205 of its 223 atoms lie within 0.30 of this
  object (NOVELTY skeptic). Growth from it reaches -656.021 at N = 246 (how-we-built-it/edit_bars_246.txt).
- "A15 type" is better read as "A15-like": the object has 44 contacts between 12-coordinated atoms, which perfect A15 lacks (CRITERION
  skeptic). The REPRODUCE skeptic's own A15 search finds 226 of 246 atoms (claim: 225, a lower bound).
The confirmed sentence uses the corrected description, A15-like. The object was not changed.

## Credits
- Mikhail Dzugutov (the potential, Phys. Rev. A 46, R2984, 1992); Jonathan Doye and David Wales (the modified form, the table and
  the point files, PRL 86, 5719, 2001), https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html
- Frank and Kasper, Acta Cryst. 11, 184 (1958); 12, 483 (1959).
- D. M. Deaven and K. M. Ho, Phys. Rev. Lett. 75, 288 (1995) (cut-and-splice). The relocation move follows the idea of dynamic
  lattice searching (X. Shao, L. Cheng, W. Cai).
- The other groups improving this table, all compared against: github.com/Thanh-Van-2001/cluster-minima-2026 (Zenodo
  10.5281/zenodo.24760235), github.com/arhancanli/quantavane-cluster-records, A. Olivier (Zenodo 10.5281/zenodo.23775350),
  V3R1T4S PRs #375 and #1512.
- Tools: NumPy, SciPy, mpmath.
