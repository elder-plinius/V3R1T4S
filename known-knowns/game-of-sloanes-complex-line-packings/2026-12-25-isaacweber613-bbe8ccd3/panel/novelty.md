# Novelty report: 80 lines in C^16, coherence 0.2342346774

context: claude-code Agent subagent

Verdict: new. I found nothing public, and no trivial edit of anything public, at or below the claimed coherence.

## 1. Primary table (one plain curl, no retry, User-Agent `V3R1T4S-novelty-check`)

- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md
- HTTP 200, 2026-12-23T15:46:22Z, sha256 `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (same as `live_table_README.md`)
- Line 389, verbatim:

```
<tr><td>16</td><td>80</td><td>0.23462896</td><td>0.22501758</td><td>jrr</td><td><a href="CurrentBestPackings/16x80_jrr.txt">File</a></td><td></td></tr>
```

No "provably optimal" mark. The other d=16 rows are (16,21) 0.125 and (16,256) 0.24253563, both ETFs.

## 2. Coherence of every public file found for the cell (recomputed by me)

Bare clone of gnikylime/GameofSloanes, all `refs/pull/*/head`, plus all branches of the 19 listed forks. PRs 1 to 33 exist (last listed 2026-12-23T15:52Z; newest #33 is a 7x29 file). Every path containing `16x80` in the history of all these refs:

```
16x80_zsix.txt (claim)     mu=0.2342346774334 within1e-9:2132 min=0.098046 mean=0.224235 frame eig [4.49483,5.50843] FP=401.318063
16x80_kfkr_f5bb946b.txt    mu=0.2346256774859 within1e-9:3    min=0.023916 mean=0.224154 frame eig [4.37709,5.53616] FP=401.732756   (PR 21, open)
16x80_bmea_36a7bb88.txt    mu=0.2346257540668 within1e-9:1    min=0.023916 mean=0.224154 frame eig [4.37709,5.53616] FP=401.732756   (PR 20, open)
16x80_jrr_8a099769.txt     mu=0.2346289550687 within1e-9:2146 min=0.033573 mean=0.224213 frame eig [4.43719,5.64454] FP=401.978316   (table)
16x80_jrr_f7042e4d.txt     mu=0.2346289550687 (submitted copy of the table file)
16x80_AUTO_00e8c9b8.txt    mu=0.2425356250363 (all 3160 overlaps equal: 80 vectors of a SIC)
16x80_JJ_17bfe926.txt      mu=0.2500000000000 (overlaps 0 or 1/4: five mutually unbiased bases)
```

Claimed object in exact integer arithmetic (coordinates rounded to 20 decimals, 45-digit root): `0.234234677433366967737565968589...`, sha256 `bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf` as stated.
Margins: 0.000394 below the table, 0.000391 below the best public file.

Third-party collections:
- https://github.com/TheBenMeadows/packing-records , `game-of-sloanes/16x80.txt`: byte-identical to the bmea file, 0.2346257540668. CLAIM.md does not list this copy (harmless).
- https://github.com/RyanFDing/math-bounds-2026 , `sloanes/gos/sota2/sota_all.tsv` line 374: best known for 16x80 is 0.23462567748585428 (the PR 21 file).
- https://github.com/diegocuevasfdez/grassbox , T=16, M=1 constellations: 64 words 0.24742665; 128 words 0.29418226, greedy deletion to 80 words gives 0.29418225.
- Repositories inSeas0n/complex-projective-frontier, inSeas0n/grassmannian-records, inSeas0n/erasure-frames-frontier, inSeas0n/probe-codebook-frontier, tretoef-estrella/sloane-coherence-records, tretoef-estrella/KADE, BeaconLight-Research/real-etf-repository: no file named for this cell in the file trees.
- gnikylime/GameofSloanes has no releases or issues.

## 3. Is it a trivial edit of a published object?

My own polish: smoothed maximum over all 80 free vectors, L-BFGS, sharpness raised to 1e9.

```
kfkr, ladder from 1e4:  0.234625677486 -> 0.2346000673302  (min 0.025338, frame eig 4.37978 .. 5.52170)
kfkr, ladder from 1e3:  0.234625677486 -> 0.2346005317965
kfkr, 14 perturbed or 1/4-vector replacement restarts: best 0.234600740866 (plain polish); perturbed runs 0.23462468 and up
polished kfkr, 23 more perturbations/replacements of 1-3 vectors: best stays 0.234600067330
jrr, ladder from 1e4:   0.234628955069 -> 0.234627294505  (stopped by me at sharpness 1e7, not converged)
jrr, 14 or more perturbed or 1/4-vector replacement restarts: none below 0.234628955069
```

The two pull request files were not fully converged: polishing gains 2.6e-5. The fair bar for a trivial edit is therefore 0.2346000673, and the claim beats it by 3.65e-4, about 14 times that gain.

Invariants:

```
claim vs kfkr  max diff sorted overlaps 0.07413, frame spectrum 0.11774
claim vs bmea  max diff sorted overlaps 0.07413, frame spectrum 0.11774
claim vs jrr   max diff sorted overlaps 0.06447, frame spectrum 0.13610
kfkr vs bmea   max diff sorted overlaps 7.66e-08   (these two are the same packing)
```

So the object is not a relabelling, symmetry image or local polish of any of them. The table's neighbours (16,21), (16,256), (15,225) and (15,18) give nothing by deletion or restriction: deletion from (16,256) gives 0.2425.

Origin: I reran `find/abel.py` with the command in `REPRODUCE.md`. It starts from random numbers, reads no packing, and printed

```
37s 16x80 A=16 k=5 seed=26100821 restart 0.23492989 hop(345) 0.2342348771 diff=-3.91e-04
```

That already beats every public file. No undisclosed seed is visible.

## 4. Algebraic constructions

- The Welch bound in C^16 is at most the claimed value only for N <= 123 (computed), so only objects with 81 to 123 vectors could give it by deletion as a whole. Subsets of larger objects are covered only for the cases below.
- SIC (256 vectors): 1/sqrt(17) = 0.2425356250. Mutually unbiased bases (up to 17 bases): 0.25. Both are worse for every subset of 80 that contains a non-orthogonal pair.
- ETFs: the tables of Fickus and Mixon, https://arxiv.org/abs/1504.00253 (PDF opened), list only 256 vectors for d=16 in the complex table and 32 in another; no 81 or 121. A harmonic ETF needs (N-1) dividing 240, so N = 81 or 121 in this range; my search found none.
- Harmonic frames (16 characters of an abelian group), 4 seconds of swap descent for each of 22 groups with 80 <= N <= 121. Best values: Z3^4 0.27243118, Z3xZ3xZ9 0.27866440, Z4xZ20 0.27950850, Z80 0.28520242, Z121 0.31119398. This is a heuristic search, not a proof.

## 5. Literature (last 24 months)

- arXiv API query (HTTP 200, 120 newest results, back to 2024-08) for packings, frames and codebooks with "Grassmannian", "complex projective", "equiangular", "low coherence" or "mutual coherence" in the abstract: read by title; no title points to this cell.
- Opened abstracts: https://arxiv.org/abs/2610.05302 , https://arxiv.org/abs/2604.19904 , https://arxiv.org/abs/2606.11484 : none states a 16 x 80 result.
- https://arxiv.org/abs/2504.21084 (abstract and PDF text): covers up to d=6, n=36.
- Six web searches on 16 x 80 packings, constellations with T=16, and (80,16) codebooks gave no value for this cell.

## 6. V3R1T4S project

- `TROPHY_CASE.md`: 0 lines mention "sloanes". `known-knowns/game-of-sloanes-complex-line-packings/`: no 16x80 object.
- elder-plinius/V3R1T4S pull requests (`gh`, read-only): 1486 titles, 41 on this target, none for (16,80). The newest 1000 bodies and GitHub's search for `16x80` give one hit, #1140, a (7,25) claim that only mentions PR 21.

## 7. Coverage gaps

- No Google Scholar, IEEE Xplore or paywalled codebook tables. arXiv results were judged mostly by title.
- Third-party collections were checked by file names, not by opening every data file; private or unindexed work cannot be seen.
- Codebook papers based on character sums were found by search but their parameter tables were not opened.
- The last polish of the jrr file was stopped before convergence. The last step gained 5.7e-7 and the gains were shrinking; the claim is 3.9e-4 lower.
- No claim is made that the packing is optimal; the lower bound is 0.22501758.

pass: true
