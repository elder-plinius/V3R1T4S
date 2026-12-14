# Criterion review for A_2(17,4;4)

context: fresh native Codex subagent

This is a full lower-bound result. The binary cell has n = 17, d = 4 < 2k = 8 and lies outside both exclusions. Neither partial criterion applies.

The live site timeout recorded in `RECORD.md` permits the archive fallback. On 2026-12-14 UTC the undated [Wayback availability](https://archive.org/wayback/available?url=https%3A%2F%2Fsubspacecodes.uni-bayreuth.de%2Ftable%2F2%2F17%2F4%2F4%2F) query returned capture 20251007002503, matching the recorded date. The digest and heading of `table.html` agree with this cell. The saved bounds give 644,770,526,929 < 701,770,683,705 < 893,414,547,481. The witness exceeds 649,866,384,350 in [Table 2](https://arxiv.org/pdf/2507.07842#page=22) and the 672,232,340,409 comparison in `RECORD.md`. I found no equal or higher lower bound for this cell or its dual in the seven listed arXiv works or subsequent searches for constant dimension codes, lower bounds and multilevel constructions.

## All pairs

The free bits in `REPRODUCE.md` specify each generator matrix uniquely. I checked every front and tail template in `code.json` for reduced pivot columns. The permitted changes preserve all four leading ones and their columns. Summing two to the power of the free bit count over 15,564 blocks and adding 38,969 inner matrices gives 701,770,683,705.

* Within each block the stacked rank is four plus the rank of the difference on the nonpivot tail columns. A rank-one difference would have all nonzero rows equal to some z. The first-row equation would then require f(t)z = 0 modulo the specified polynomial for a nonzero binary row mask f. For widths 7, 8 and 9, all four rows are active. I checked by polynomial division that every nonzero mask of degree less than the active row count is coprime to the corresponding modulus. This excludes rank one. A changed free bit excludes rank zero.
* For each of the 121,111,266 pairs of different blocks I intersected bitsets of the front spans. Projection bounds the common dimension by the dimension of that front intersection plus the number of shared tail pivots, since a nonzero common tail vector must lead at a pivot of both tails. The largest sum was 2.
* All 584,535 canonical three-spaces obtained as kernels of nonzero binary forms on the decoded inner bases were distinct. Each inner basis was reduced and full rank. The intersection of an inner word with any other block lies in the latter’s tail kernel of dimension at most 2.

These checks prove the stacked rank inequality for every pair, with no sampling. They establish rank at least 6 without tabulating each exact rank separately.

## Direct construction check

With the supplied four-space counts 5,005 and 38,969, a single application of [Theorem 2](https://arxiv.org/pdf/2507.07842#page=13) gives at most 697,808,492,601 in order (8,9) or 666,848,727,949 in order (9,8). These are upper estimates on that operation only.

For split (a,b), take the largest estimate over t = 2, 3, 4 for the minimum first dimension. For r from t to 4 multiply the first side's r-space count by 2^(max(4,w)(min(4,w)−1)), w = b+r−4. Add the second side's counts for dimensions s from 6−t to 4 multiplied by 1, 15 or 35·2^a for t+s−6 equal to 0, 1 or 2. Rank-one words require distinct nonzero column directions. Rank at most two allows 35 two-dimensional column supports with at most 2^a words each by deleting one coordinate in that support. In dimension v I bounded the counts of two- and three-spaces by floor((2^v−1)/3) and floor((2^v−1)(2^(v−1)−1)/21) by packing points and lines. At v = 4 two three-spaces always share a line, so the latter cap is 1.

confirmed_scope: The matrices specified by `code.json` give 701,770,683,705 distinct four-dimensional subspaces of GF(2)^17 with all pairwise intersection dimensions at most 2, proving A_2(17,4;4) >= 701770683705.
pass: true
