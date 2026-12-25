# Novelty review: 64 lines in C^4 (Game of Sloanes cell (4,64))

context: claude-code Agent subagent
date: 2026-12-23, checks run about 15:14Z to 15:24Z
object: `object/4x64_v3z4.txt`, sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9 (recomputed, matches CLAIM.md)

## 1. Primary table, one plain fetch
```
2026-12-23T15:14:14Z
200 https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md
Date: Wed, 23 Dec 2026 15:14:15 GMT
sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d   (same as claim/live_table_README.md)
233:<tr><td>4</td><td>64</td><td>0.68716020</td><td>0.60000000</td><td>hlc</td><td>...4x64_hlc.txt...</td><td></td></tr>
```
The row is not marked optimal. (4,64) is the largest d=4 row; the next one down is (4,49).

## 2. The object
`check_submission.py` (exact rationals):
```
coherence 0.6847324523474146757233341097958826782122 at vectors 26 35 ; pairs within 1e-8: 372
below the table value 0.68716020 by 0.0024277477
below the best other public file 0.6858451926652547 by 0.0011127403
PASS
```
My own numpy code gives 0.6847324523474. In wireless terms this is minimum chordal distance sqrt(1-mu^2) = 0.7287945312.

## 3. Every public file found for the cell, recomputed by me
Lower coherence / higher chordal distance is better. "contacts" = pairs within 1e-8 of the maximum.

| file | source | coherence | chordal | contacts |
|---|---|---|---|---|
| **claimed object** | claim | **0.6847324523474** | **0.7287945312** | 372 |
| 4x64_ARC | GameofSloanes PR 19 (open) | 0.6858451926653 | 0.7277474642 | 370 |
| 4x64_bmea | PR 20 (open); same git blob in TheBenMeadows/packing-records | 0.6862170850747 | 0.7273968052 | 370 |
| 4x64_ral (final) | PR 11 (open); also tretoef-estrella/sloane-coherence-records | 0.6870339312141 | 0.7266253349 | 346 |
| ral record 3 | tretoef-estrella/sloane-coherence-records | 0.6870339372626 | 0.7266253292 | 363 |
| ral record 2 | same, and PR 11 history | 0.6870351702236 | 0.7266241634 | 158 |
| ral record 1 | same | 0.6870404944714 | 0.7266191292 | 155 |
| 4x64_hlc | table file (two blobs, same value) | 0.6871602015093 | 0.7265059239 | 370 |
| 4x64_ejk | old table file, in history | 0.6974922937422 | 0.7165922831 | 1 |
| codebook_4_64vec.mat | D. Love's packing page | 0.7973120323599 | 0.6035673310 | - |

The object beats the best of these (PR 19) by 0.0011127, far above the 1e-8 resolution.

How the GameofSloanes files were collected: bare clone plus `refs/pull/*/head` (all 33 pull requests: 23 open, 1 closed, 9 merged), and
`git log --all --raw -m` over full history for any path containing 4x64. That gave only the blobs listed above. PR 20's head was
updated on 2026-12-23T14:14:53Z; that commit touches 7x24 and 7x31, and its 4x64 file dates from 2026-11-02 and is unchanged.
The newest pull request (33, 7x29) does not touch this cell. All branches of all 19 listed forks were fetched;
their 4x64 blobs are only hlc, ejk, ARC, ral and bmea. The repository has no releases.

## 4. This project
- `TROPHY_CASE.md`: no entry for this cell. `known-knowns/game-of-sloanes-complex-line-packings/`: 26 entries; the d=4 objects are 4x28, 4x29 and 4x45 only.
  The bmea entries mention that a search run also took 4x64; that file is the bmea file above.
- Pull requests of elder-plinius/V3R1T4S, all states, searched for sloane/packing/coherence/grassmannian and separately for `4x64` and `(4,64)`:
  about 40 Sloanes claims, none for (4,64); the two cell searches returned nothing. The 12 newest pull requests (up to 1546) are other targets.

## 5. Is it a trivial edit of a published object? No.
Published files are already strict local optima to first order. LP test for a direction that lowers all contacts at once:
```
4x64_ARC   contacts(1e-7) 370 rank 369 (max 64*6-15=369) best first-order decrease -3.7e-16
4x64_bmea  contacts(1e-7) 370 rank 369 best first-order decrease -2.1e-16
4x64_hlc   contacts(1e-7) 370 rank 369 best first-order decrease -4.9e-16
```
So a local polish cannot improve them. My own polish (L-BFGS on a smoothed maximum, gradient checked) agrees:
```
ARC   start 0.6858451927  polish 0.6858454909  best of 228 kicks of size 1e-3..1e-1: 0.6858565718
bmea  start 0.6862170851  polish 0.6862174604  best of 246 kicks: 0.6862407435
ral   start 0.6870339312  polish 0.6870341567  best of 225 kicks: 0.6870351850
hlc   start 0.6871602015  polish 0.6871604381  best of 211 kicks: 0.6871636577
```
(The smoothing leaves the polish a few 1e-7 to 1e-5 above the exact optimum.) Stronger than a trivial edit, deleting k vectors,
re-adding k random ones and polishing, 100 s per file:
```
ARC   {1: (91 tries, 0.6858222), 2: (88, 0.68582634), 3: (82, 0.68584752)}
bmea  {1: (87 tries, 0.68615871), 2: (86, 0.68615869), 3: (78, 0.68615866)}
```
Best 0.6858222, still 0.00109 worse than the object. Deletion from a larger d=4 packing is not available: no public d=4 file has n > 64,
and the (4,49) row is smaller.

Invariants also differ:
```
file     frame spectrum                              sum|.|^4   Z4 residual (diag(1,i,-1,-i), all weight orders)
object   15.102998 16.120096 16.342551 16.434355     173.3556   0.0
ARC      15.568393 15.893140 16.083877 16.454590     173.2511   0.1601
bmea     15.657967 15.838453 16.118559 16.385020     173.2765   0.1543
hlc      15.608420 15.817607 16.146367 16.427607     173.2202   0.1596
```
Sorted overlap lists differ from the object's by up to 0.0205 to 0.0293 in one entry (0.24 to 0.31 in norm). The object is exactly invariant
under the order 4 diagonal group; none of the public files is invariant under it in their given basis.

The stated origin (random start, 16 free orbits) is plausible: the supplied search script loads no file, and my run of a copy
with a new seed (`find_packing.py out.txt 90 4242 2`) reached 0.6851360028 after 15 s and 0.684888124524 at the end, also below every public file.
This shows that packings this good are easy to find with this symmetry, so someone else could soon match or beat it. It does not make it known already.

## 6. Literature and code search
Opened, nothing for 64 lines in C^4 better than section 3:
- https://arxiv.org/html/2601.21009, 2510.15070, 2603.02515, 2604.19273, 2612.22053, 2611.22763 (same URL pattern; Grassmannian constellations and codebooks, last 24 months):
  text searched for 64-codeword cases and for values 0.68 to 0.74. No such values; their 64-codeword cases are (T,M) = (6,2), (6,3), (8,4).
- https://arxiv.org/html/2504.21084 (genetic algorithm for orthogonal frames): no 64-vector case in the text.
- https://ar5iv.labs.arxiv.org/html/1905.08745 (Cube-Split), https://ar5iv.labs.arxiv.org/html/2209.04172 (Grass-Lattice), https://ar5iv.labs.arxiv.org/html/2207.06374 (trust-region packings): no tabulated value for this cell.
- https://engineering.purdue.edu/~djlove/grass.html and its one_d folder: codebook_4_64vec.mat, in the table above.
- https://github.com/inSeas0n/complex-projective-frontier: its d=4 cells stop at 4x49; for 4x64 it only copies the table row.
- https://github.com/TheBenMeadows/packing-records: 4x64 blob identical to bmea on main and the five other branches or tags I checked.
- https://github.com/tretoef-estrella/sloane-coherence-records: four ral files, recomputed above.
- arXiv API listings for Grassmannian constellation/codebook, projective packing, "Game of Sloanes", line packings, Grassmannian frames; GitHub code and repository search; six web searches.

## 7. Coverage gaps
- Pull request discussions were searched for this cell only on PRs 11, 14, 18, 19, 20, 24, 32 and 33.
- Two University of Cantabria preprints on noncoherent constellations timed out and were not read. Paywalled papers were not read.
- Papers were searched as text; values shown only in figures or images would be missed. Many papers with M=1, T=4 only plot error rates.
- GitHub code search is incomplete, and private or unpublished results cannot be excluded. The KADE repository was only listed, not read.
- Whether the object was really found from random starts cannot be proven; the tests in section 5 make a published seed irrelevant at trivial-edit level.

## Defects
None that affect the claim. Minor: CLAIM.md does not list the older ral records 1 to 3, the old ejk file or Love's codebook; all are worse.

## Verdict
The object is strictly better than every public packing I could find for this cell, by 0.0011127 over the best open submission and 0.0024277 over the table,
and is not a trivial edit of any of them.

pass: true
