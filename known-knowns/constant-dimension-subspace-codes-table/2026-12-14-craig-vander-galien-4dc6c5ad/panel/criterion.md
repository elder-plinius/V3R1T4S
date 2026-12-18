context: fresh native Codex subagent, internal criterion review

confirmed_scope: A_4(9,4;4) >= 1080048961 via the generators encoded by cover4.xz, giving 1080048961 distinct four-spaces of minimum subspace distance 4, above the archived 1078557605 and below the upper bound 1164549201.

# Criterion review for A_4(9,4;4)

**Full success for this cell.** The field order 4 is a prime power, the ambient dimension is 9, and 4 < 2 × 4. Neither binary exclusion applies. The dual has dimension 5. This is outside the four p1 cells and supplies no p2 upper-bound certificate. No statistical null test applies to an explicit packing.

## Witness and coverage

I ran the supplied check and wrote a separate calculation over the field defined by z² + z + 1 in characteristic two. I verified the two extension fields and the 15 graph matrices by evaluating the monomials on the stated basis. The 21 left spreads have 17 lines each and cover all 357 left lines once. Each spread partitions the 85 left points. The 21 right bases have full rank. The assignment contains all 5,797 distinct right lines.

Each index gives a 4 × 9 matrix. Graphs have identity left block. For a mixed word, reduce its two left rows while carrying their right entries, reduce the right line, then clear its two pivots in the first rows. The final right four-space uses four coordinate rows. These forms have rank four and left projection ranks 4, 2 and 0. The total is 1,073,741,824 graphs, 6,307,136 mixed words (5,797 × 17 × 64), and one right four-space.

For a mixed word let A be its left projection and B its purely right part. A common vector projects into the intersection of the two projections, with kernel the intersection of the two purely right parts. The sum of these two dimensions bounds the intersection.

* Two distinct graph maps differ by a nonzero polynomial of degree at most 16. At most 16 roots give kernel dimension at most two. A graph meets a mixed word in dimension at most two by left projection and meets the final word trivially. A mixed word meets the final word inside B.
* For mixed words with distinct A and distinct B, each intersection contributes at most one dimension. If only B agrees, the common assignment puts the two left lines in one spread and they are disjoint.
* With A and B both equal, different cubic parameters give differences y and ty for nonzero y. They span a two-space in the complement to B since t is outside the base field. The intersection is exactly B.
* With equal A and distinct B, disjoint right lines already suffice. For meeting lines the same spread fixes the chart. Write D for the span of the two coordinate differences Δz and Δw. In that chart D is the intersection of B + B′ with the cubic complement. A common lift of the entire left line would require both y and ty + Δs in D. I indexed right lines by their points and tested all four elements y of D for each of the 54,941 meeting pairs in a common chart. None worked. Thus the common projection has dimension at most one, in addition to the shared right point.

This proves stacked rank at least 6 for every distinct pair of indices, which also excludes duplicate words. The equal-A, equal-B case realizes distance 4. The argument covers all 583,252,878,538,565,280 pairs by rank cases, without sampling or running a separate elimination on each expanded pair.

## Comparison on 2026-12-14

After the reported live timeout I checked the hash and bounds in the [Bayreuth capture of 2025-12-06](https://web.archive.org/web/20251206025736id_/http://subspacecodes.uni-bayreuth.de/table/4/9/4/4/). [Kurz, equation (7.7)](https://arxiv.org/pdf/2112.11766#page=83) at q = 4 also gives 1,078,557,605. The gain is 1,491,356. [Etzion and Silberstein, Theorem 11](https://etzion.net.technion.ac.il/files/2016/02/P90.pdf#page=6) supplies a conditional upper bound for codes containing a full lifted MRD block. This witness reaches it. The upper bound alone supplies no construction, and equality leaves unrestricted optimality open. [Vander Galien’s earlier ternary construction](https://doi.org/10.5281/zenodo.25161089) uses a different field.

I checked the lower-bound summaries in [Li and Fu, Table I](https://arxiv.org/pdf/2502.12518#page=35) and [Table 1](https://arxiv.org/pdf/2507.07842#page=21), [Wang et al., Table 11](https://arxiv.org/pdf/2508.01258#page=22) and [Table 1](https://arxiv.org/pdf/2508.03196#page=19), [Xu and Li](https://arxiv.org/pdf/2510.27071#page=1), and [Fu et al., Table 1](https://arxiv.org/pdf/2609.24239#page=46). Their improvements concern larger ambient dimensions. I found no matching or stronger lower bound for this cell or its dual in the papers checked. An earlier construction attaining the same size would defeat strict improvement. This review makes no priority claim beyond those comparisons.

pass: true
