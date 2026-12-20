# REPRODUCE skeptic

context: subagent (Claude Code Agent tool, fresh context)

Method: CLAIM.md was read first. The main checker was then written from the definition and run before I opened the author's code (code/*.py was displayed in the same step as its first full output). The aligner, tile and neighbour-size scripts were written after that, with their own code. The author's scripts were run last as a cross-check.

Definition (data/Dzugutov_potential.html): `V(r)=A(r^{-m}-B) exp(c/(r-a)) Theta(a-r) + B exp(d/(r-b)) Theta(b-r)`, modified row A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4.

## Core claim: confirmed

| check | my result |
|---|---|
| calibration, all 248 posted files against data/mDzugutov_table.html | no file differs by more than 1e-6; largest 9.952861574902272e-07 |
| object energy, double | -616.7714560237268 |
| object energy, 34-digit mpmath Newton polish | -616.771456023727171507054643274, gradient norm 1.1578e-27 |
| largest coordinate change in the polish | 4.440892098500626e-16 |
| analytic 693 x 693 Hessian of object | 6 modes below 1e-6 in size, 0 negative, 7th eigenvalue 5.42550156 |
| smallest pair distance in object | 1.0002289008645577 |
| table row N = 231 | -613.502734 (both saved tables, byte-identical) |
| object below table row | 3.26872202372717 |
| posted N = 231 file, as given | -613.502733557010854579806140599, gradient norm 0.0015972 |
| posted N = 231 file, polished | -613.502733603531642050951534381, gradient norm 4.1536e-32, 6 zero, 0 negative |
| margin, polished posted minus polished object | 3.26872242019553 (needed: 1e-4) |

Gradient and Hessian were checked by finite differences. Two further runs of my checker gave identical output.

## Descriptive statements

- SHA256SUMS: all 19 entries OK, no unlisted file except SHA256SUMS itself. Object sha256 and both scout html sha256 values match.
- Coordination (cutoff 1.45): 52 Z12, 42 Z14, 12 Z15, no Z13 or Z16; the other 125 atoms have 6 to 11 neighbours. Same at cutoffs 1.40 and 1.50. My surface test puts all 125 at the surface. Posted file: 79 Z12, 21 Z13, 1 Z15, 17 Z16. Confirmed.
- Frank-Kasper shells: all 42 Z14 (12 five-rings, 2 six-rings), all 12 Z15 (12 and 3), and 42 of the 52 Z12 (12 five-rings) have the ideal shell. The other 10 Z12 have incomplete shells; CLAIM.md gives the 52 as a neighbour count, which is right.
- Radius of gyration: 3.048363595700878 and 3.1061260123168037. Confirmed.
- Tile pattern: my code finds five columns (length 6 each at cutoff 1.08), edges 2.017 to 2.035, one square and one triangle sharing an edge. Confirmed.
- Alignment within 0.30, all stated as lower bounds. My own aligner against the stated values:

| partner | stated | mine | author's script |
|---|---|---|---|
| sigma | 202 | 202 | 202 |
| A15 | 84 | **155** | 84 |
| own 195 | 161 | 161 | 161 |
| own 212 | 153 | 153 | 153 |
| own 223 | 147 | 147 | 147 |
| own 241 | 148 | 151 | 148 |
| own 249 | 141 | 148 | 141 |

- No stated value exceeds mine, so every lower bound holds. "Not simply a cut of one bulk phase we tested" also survives: an affine-refined fit still gives 202 for sigma and 155 for A15.
- Own objects at 195, 212, 223, 241, 249: each is below its table row (by 2.1677963989934597, 0.9825985700025512, 0.9621512171632958, 1.12469395955452, 3.3978269453515395).
- N 230 and 232: removing one atom from the object gives -613.7213222911097 (table -610.736427); adding one gives -619.3329058115065 (table -616.296965). Consistent with the statement.
- Edit beams: the quoted numbers agree with data/edit_beams_231.txt, and -614.229690 is 2.541766 above the object. Spot check only: the best of 30 one-atom deletions from posted 232 gives -613.5027336035243, the row itself. I did not rerun the beams.
- data/arxiv_search_dzugutov.xml has 36 entries. By title, none reports new modified-Dzugutov minima.

## Problems found (not fatal)

1. **The A15 number is weak.** CLAIM.md gives 84 of 231; a better search finds 155, with two random seeds, one-to-one, rigid, recounted by brute force (largest deviation 0.28376036396632265). 84 is true as a labelled lower bound, but it makes the object look much farther from A15 than it is. It should be replaced by "at least 155". The 241 and 249 values could likewise be raised to at least 151 and 148.
2. The comment in code/align_crystal.py says sigma a = 3.93454, but the code computes 3.9464368307706787. The count is 202 with either value.

## Not checkable from this folder

- How the object was made, its parents and ancestry, and the 18,500 plain cuts with best -612.854.
- Full beam results (only the summary file is present).
- The other public objects (PRs, GitHub, Zenodo) and the GitHub and Zenodo searches.
- Fetch times, HTTP status, and whether the saved table is still the live one.
- Google Scholar was not searched; CLAIM.md says so and does not claim the full criterion.

These are labelled as the author's account or are provenance records. No exhaustive search or proof is claimed. The object is shown to be a local minimum, not a global one.

pass: true
