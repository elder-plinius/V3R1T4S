context: fresh native Codex subagent

# Novelty of A₂(12,4;4)

The 21,261,465 words exceed the published same-cell witness by 1,025,052 and clear the direct-lift comparison below. No tie or stronger bound was found for dimension four or its dual dimension 8.

### Status and prior values

The [shared status source](https://arxiv.org/abs/2112.11766) and [survey](https://arxiv.org/pdf/2112.11766) returned HTTP 200 at 2026-12-14T01:57:25Z. The [live Bayreuth cell](https://subspacecodes.uni-bayreuth.de/table/2/12/4/4/) timed out on the single request at 2026-12-14T01:57:26Z. The Wayback availability query for this cell with timestamp 20261214020000 identified the [capture of 2026-03-15T05:31:56Z](https://web.archive.org/web/20260315053156id_/https://subspacecodes.uni-bayreuth.de/table/2/12/4/4/). Retrieved at 2026-12-14T01:58:22Z, it matched `table.html` byte for byte and gave **19,676,797–27,222,741**. This is the criterion's archive fallback.

[Li and Fu, Table II](https://arxiv.org/pdf/2502.12518) gives 19,748,694. [Vander Galien](https://doi.org/10.5281/zenodo.25167942) gives 20,236,413. Simple linkage from the same seed with a size-21 inside code already gives 20,500,501. I read the survey and the tables of [2502.12518](https://arxiv.org/pdf/2502.12518), [2507.07842](https://arxiv.org/pdf/2507.07842), [2508.01258](https://arxiv.org/pdf/2508.01258), [2508.03196](https://arxiv.org/pdf/2508.03196), [2510.27071](https://arxiv.org/pdf/2510.27071) and [2609.24239](https://arxiv.org/pdf/2609.24239). The latter four improve other parameter sets.

### What the seed supplies

All 5,005 seed matrices in `code.json` match [VerifyHash v1.0.0](https://doi.org/10.5281/zenodo.25150216) after reversing the bit convention. The one word in the tail is the whole four-dimensional tail space. Counting free bits independently gives 20,500,480 graph words, 749,248 words projecting to planes, 11,736 projecting to lines and 1 in the tail. I counted **11,707 distinct projected planes** by sorting the eight vectors of each span across all 15 groups.

### Can a published lift give this size?

Consider any split into a b-dimensional front and a t-dimensional tail. Allow s projected four-spaces, one arbitrary distance-four code of projected planes, and unrestricted additions of projection rank at most two. This includes the direct use of one auxiliary plane code in [Lao, Chen, Li and Lyu](https://doi.org/10.1109/TIT.2023.3255929) as presented in Li and Fu, Theorem 2. Write G(u,v) for the number of v-spaces in binary dimension u.

* Each four-space projection supports at most 2^min(3t,4(t−1)) graphs. Deleting a row or column must preserve distinct maps because differences have rank at least two.
* The projected plane code contains at most floor(G(b,2)/7) planes by line counting. Each projection supports at most 8^(t−1) words. Each such word contains eight graph complements to its tail point, and none of the 8^t possible graphs can repeat.
* There are (2^b−1)G(t,2)2^(t−2) planes of projection rank one for t ≥ 2. Each rank-two word contains three of them and each rank-one word contains fourteen. Divide by three and round down. Add floor(G(t,3)/15) for words entirely in the tail. Distance four forbids repeating any plane.

For the split b = 8, t = 4 the term for projection rank three can be tightened. All words with a fixed plane projection lie in a seven-space. Dualizing there gives planes with seven lines each and no line repeated. Thus each projection contributes at most G(7,2)/7 = 381 words in place of 512.

At b = 8, t = 4, s = 5,005 the resulting ceiling is **21,099,883**, below the claim by 161,582. One projected plane code could supply at most 1,542 distinct planes. The claim instead uses compatible groups that collectively exceed that limit. Deletion, restriction of this lift, a change of basis or duality cannot close the counting gap. This argument bounds that class of lifts only.

### Neighboring dimensions

The dimension-11 code of size 2,524,205 in [Vander Galien](https://doi.org/10.5281/zenodo.25167942) gives at most **2,623,923** in this lift with t = 1. Each four-space or plane projection then contributes at most one word, and no smaller projection is possible.

For the dimension-13 construction of size 158,679,134 in [Li and Fu, Example 5 and Table 2](https://arxiv.org/pdf/2507.07842), keep only words lying in a hyperplane. Its leading block consists of 4,801 front four-spaces with 8^5 graphs each. A nonzero hyperplane equation on the tail leaves at most 8^4 graphs per front by deleting a row after imposing the equation. An equation on the front alone retains at most 381 fronts by duality and line counting in dimension seven. Since 381 × 8 < 4,801, even retaining every word outside the leading block gives at most **21,024,862**.

### Further literature

The 2026 [Singh and Singh tables](https://doi.org/10.3934/amc.2026054) concern k ≥ 5. [Kumar and Singh](https://doi.org/10.65908/gja.2026.8503.1041) give plane bounds. For [Niu et al.](https://doi.org/10.1007/s12095-026-00897-9) and [Singh and Kumar](https://doi.org/10.1016/j.disc.2026.115236), only public summaries were available. They disclosed no competing value in the material found. Their full tables remain a limit on the priority search.

### Search coverage

The search covered 2024-12-13 through 2026-12-14 UTC. Crossref title queries were “mixed dimension subspace codes” and “constant dimension subspace codes”. DataCite titles included “subspace code”, “subspace codes” and “constant-dimension codes”. Web searches included the claimed size, “mixed-dimension subspace codes” and “constant dimension codes lower bounds”. GitHub repository queries included “constant-dimension” with “code”, “subspace-code”, “mixed dimension” with “codes”, and “subspace codes”. The trees, releases and asset names for `constant-dimension-codes`, `record-subspace-code-a2-8-4-4-5005`, `coding-theory-records` and `propelinear-subgroup-codes` had no equal or larger result for this cell. The first lists a ternary code, the last concerns subgroups, and the VerifyHash release attachments were timestamp proofs.

In V3R1T4S, `TROPHY_CASE.md`, the complete `known-knowns/` path list, releases and the titles and bodies of 524 open and 870 closed pull requests gave no competing value. Pull requests #1450 through #1454 concern nonbinary fields. The binary q-Fano result in #1128 concerns planes in seven dimensions.

pass: true
