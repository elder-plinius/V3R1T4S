# REPRODUCE skeptic verdict: modified-Dzugutov N = 246 claim (object/mdz_246.xyz)
context: subagent (Claude Code Agent tool, fresh context)

## Scope and method
I read only the claim package. I wrote my own checker before opening anything in claim/code. It covers energy, analytic gradient, an analytic 3N x 3N Hessian, a 40-digit mpmath polish, coordination, column/tile finding, A15 and sigma alignment, and cluster overlap.

The definition I used is quoted from the ALT text of the equation image in data/Dzugutov_potential.html:
"V(r)=A(r^{-m}-B) \exp\left( {c\over r-a}\right) \Theta(a-r) + B \exp\left({d\over r-b}\right) \Theta(b-r)"
The constants come from the "modified" row of the same page: A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4. The energy is the sum over all pairs.

All 25 files in claim/SHA256SUMS verify OK. The object's sha256 equals the value in CLAIM.md (155d500e...c556). data/mDzugutov_table.html and data/mDzugutov_table_refetch.html are byte-identical (sha256 68d9e0fa...2c2f).

## (1) Calibration: PASS
I extracted data/mDzugutov_all.tar and computed all 248 posted point files (N = 3..250). This is every file, not a sample. I compared each against the 248 rows parsed from data/mDzugutov_table.html.
- max |E_mine - E_table| = 9.95e-07. Number of files outside 1e-6: 0.
- Examples: N 13 -24.05180120 vs -24.051801; N 200 -527.93881350 vs -527.938814; N 246 -654.40074053 vs -654.400741 (dev 4.69e-07); N 250 -665.55478125 vs -665.554781.
- The table row for N = 246 is -654.400741 (re-fetch copy identical).
- Extra: my energies for the other data files match the values in their headers, e.g. unpanelled 249 -666.59212115, packaged 241 -642.91777796, Nguyen 244 -648.93571320.

## (2) Object energy and 30+ digit polish: PASS
- As read, in double precision: E = -658.352366810474, |g| = 3.065e-13.
- mpmath polish (dps 40): Newton steps where the gradient is evaluated in mpmath and solved with the double-precision Hessian pseudo-inverse (6 zero modes projected out). Iterates:
  - iter 0: |g| 3.17e-13
  - iter 1: |g| 1.29e-27
  - iter 2: |g| 3.37e-38
- Final E = -658.3523668104738202894267, which agrees with the file header (-658.35236681047382029) and the claim (-658.352366810474).
- Gradient 2-norm 3.4e-38, far below 1e-10.
- My analytic gradient and Hessian agree with central finite differences (Hessian columns to about 1e-8).

## (3) Hessian in double precision: PASS
At the polished coordinates, my analytic Hessian has exactly 6 eigenvalues with |lambda| < 1e-6. Their values are 1.17e-13, -1.19e-13, -1.66e-13, 2.07e-13, -2.96e-13 and -4.35e-13.
- Number of eigenvalues below -1e-6: 0.
- The lowest non-zero eigenvalue (the 7th) is +5.1626. The largest is 312.79.
- Note: four of the six zero-mode values carry a negative sign at the 1e-13 noise level. These are the rigid-body modes, not negative curvature. Every eigenvalue outside the 6 near-zero modes is positive.

## (4) Margin to the table row: PASS
-654.400741 - (-658.35236681047382) = 3.95162581047. This is well above the required 1e-4, and E_obj is strictly lower.

## (5) Polishing the posted N = 246 file: PASS
- As read: pts/246 (from the tar) gives E = -654.400740530995, |g| 2.39e-03.
- After double L-BFGS (E -654.400740644536, |g| 1.68e-06), the mpmath Newton polish reaches E = -654.4007406445363184187886 with |g| 3.6e-38.
- The Hessian there has 6 zero modes, none below -1e-6, and lambda7 = 3.7438.
- E_post - E_obj = 3.95162616594, which is at least 1e-4 higher than the object.

## (6) Motif and overlap statements
Coordination census, cutoff 1.45, own code: MATCHES. Object: Z12 50, Z13 3, Z14 59, Z15 5, Z16 0, Z<12 129. The posted 246 file: Z12 84, Z13 24, Z14 0, Z15 1, Z16 18. Neither structure has a pair distance in [1.40, 1.50], so the census is the same at cutoffs 1.40 and 1.50.

Radius of gyration: MATCHES. 3.0961 for the object vs 3.2033 for the posted file.

Columns and squares: MATCHES. My own finder chains near-collinear bonds (<1.45, angle within 5 or 10 degrees). The dominant direction family is exactly 9 parallel columns of 5 to 7 atoms. Seen along them:
- they form a 3 x 3 grid of axes, i.e. 12 edges of length 1.956 to 2.060 (mean about 2.0);
- the edges close into 4 squares with 0 triangles, i.e. a 2 x 2 array of squares.

The object also has other, perpendicular column families, which is consistent with A15's three orthogonal chain families. The author's code/tile_id.py prints the same: 9 columns, 12 edges, mean length 1.999, 0 triangles, 4 squares. By contrast, the posted 246 file shows square-plus-triangle column patterns (e.g. 7 squares and 7 triangles), so it is a different packing.

A15 match: CONSISTENT with "225, a lower bound". My own random-start ICP search, independent of the author's code, found 226 of 246 atoms matched one-to-one within 0.30 to bulk A15 (at my fitted a = 1.98). The author's code/align_crystal.py gives 225 of 246 (largest deviation 0.241).

Sigma match: CONSISTENT. My own sigma search reached 175. The author's code reports 178 of 246 (largest deviation 0.295). Both searches put A15 clearly above sigma.

Overlaps: CONSISTENT. Each overlap is a "best found" lower bound; my own ICP search, at tolerance 0.30, either equals or stays below the claimed number:

| Comparison object | Mine | Claimed |
|---|---|---|
| packaged 241 | 214 | 214 |
| packaged 249 | 187 | 189 |
| unpanelled 249 | 199 | 200 |
| Nguyen 244 | 88 | 102 (author's script reproduces 102, max deviation 0.292) |
| posted 246 | 92 | — |

No overlap comes near identity, so the object is not a copy of any packaged object. I could not check from this folder the statements about how the object was made or its ancestry, nor the edit-bar energies (author-supplied record). That leaves the "closest edit" figures unverified; they are not part of the success criterion.

## Determinism
I ran the full polish twice and got identical digits (E_obj, E_post, eigenvalues). Random searches use fixed seeds.

## Author's code (run only after my own checks)
- code/check_independent.py on the object: E -658.3523668105, 6 zero, 0 negative, lambda7 5.1626.
- code/check_independent.py on the posted 246: E_relaxed -654.4007406445, 6 zero, 0 negative, lambda7 3.7438.
- These agree with my results.

## Caveats (not counted against the verdict)
- The claim is partial (p1) only. The Google Scholar clause of the full criterion was not searched, as CLAIM.md states.
- I did not check the arXiv XML contents for lower literature values.

Every property I was asked to check is confirmed with my own code from the quoted definition, with no mismatch, no missing object and no non-determinism.

pass: true
