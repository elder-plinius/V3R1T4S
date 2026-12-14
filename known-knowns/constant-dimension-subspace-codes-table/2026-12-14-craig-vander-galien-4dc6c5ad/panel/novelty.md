context: fresh native Codex subagent, internal novelty review

# A₄(9,4;4) ≥ 1,080,048,961

**The GF(4) assignment improves the strongest lower bound I found by 1,491,356.** The counting formula and the construction method were already public. The new evidence is a compatible assignment over GF(4). Orthogonal complementation gives the same bound for A₄(9,4;5). The unrestricted maximum remains open.

## Record and neighboring cells

The [live Bayreuth cell](http://subspacecodes.uni-bayreuth.de/table/4/9/4/4/) failed to connect on 2026-12-14 at 06:25:48–06:25:59 UTC. The [Wayback index](https://web.archive.org/cdx/search/cdx?url=subspacecodes.uni-bayreuth.de%2Ftable%2F4%2F9%2F4%2F4%2F&output=json&filter=statuscode%3A200&limit=-1) returned the [2025-12-06 02:57:36 UTC capture](https://web.archive.org/web/20251206025736id_/http://subspacecodes.uni-bayreuth.de/table/4/9/4/4/) as the latest successful capture. Retrieved at 06:26:36 UTC, it gives **1,078,557,605** by pending dots and **1,164,549,201** by improved Johnson. The [dual index](https://web.archive.org/cdx/search/cdx?url=subspacecodes.uni-bayreuth.de%2Ftable%2F4%2F9%2F4%2F5%2F&output=json&filter=statuscode%3A200&limit=-1) returned no successful capture.

[Kurz, equations (7.7), (5.9) and (7.8)](https://arxiv.org/pdf/2112.11766) reproduces the lower endpoint at q = 4. The length-ten five-space formula gives 1,105,478,003,610, above [Bayreuth's 1,105,471,872,576](https://web.archive.org/web/20251006110856id_/http://subspacecodes.uni-bayreuth.de/table/4/10/4/5/). Averaging over points and taking the quotient gives ⌈1,105,478,003,610 / 1,025⌉ = 1,078,515,126. Reaching this claim by that rule would require at least 1,107,050,184,001.

The [length-ten four-space bound](https://web.archive.org/web/20250912221141id_/http://subspacecodes.uni-bayreuth.de/table/4/10/4/4/) of 69,040,760,145 gives only 269,624,885 by hyperplane averaging, using the factor (4⁶−1)/(4¹⁰−1) and rounding up. Ordinary linkage on the 4 + 5 split gives 4¹⁵ + 1 because only one four-space fits at distance four in dimension five. The [length-eight code](https://web.archive.org/web/20260311224734id_/https://subspacecodes.uni-bayreuth.de/table/4/8/4/4/) has 16,874,321 words. Two graph lifts of one word into a single extra coordinate differ by rank at most one, so they cannot both be used. The [distance-six neighbor](https://web.archive.org/web/20250811144742id_/http://subspacecodes.uni-bayreuth.de/table/4/9/6/4/) gives 1,048,641 by relaxing the distance.

## What the prior constructions supply

[Etzion and Silberstein, Theorem 11 and Section V](https://arxiv.org/pdf/1102.2593) give the ceiling for codes containing a full lifted MRD code and attain it in length eight. In length nine the ceiling specializes to 4¹⁵ + 5,797 × 17 × 64 + 1 = 1,080,048,961. The [two-parallelism construction of Heinlein and Kurz, Theorem 9](https://arxiv.org/pdf/1512.07634) cannot supply the right parallelism here. A line spread would partition 341 projective points into groups of five.

[Craig Vander Galien's December 13 release](https://zenodo.org/records/25178234/files/README_v1.md) gives length-nine examples at q = 2, 3, 5, 7, 8 and 9. It already describes the same cubic shift rule for the four largest fields. Its [certificate manifest and generator](https://zenodo.org/records/25178234/files/codes-and-proofs-v1.zip) supply those four covers. The generator reads the chart and shift of each line and excludes q = 4. Extending the binary matrices preserves their count. None of the larger fields listed contains GF(4) as a subfield.

The missing choices are substantive. At each of the 341 right points, 85 lines share 21 possible spread labels. The minimum occurs with 20 groups of four and one of five, giving 20 × 6 + 10 = 130 same-label pairs per point and at least 44,330 distinct constraints. The submitted assignment has 54,941. To measure the freedom in its shifts, group rows by label and compare each pair. If Δz and Δw span a line ⟨ℓ⟩, remove the 16 shifts in the neighbor's translate of ⟨ℓ,tℓ⟩. With every other choice fixed, **5,265 of 5,797 rows have only one shift left**. This rules out a common shift and illustrates what substituting q = 4 in the count leaves unresolved.

## Literature and public code

I searched the period 2024-12-14 through 2026-12-14 using Crossref, DataCite and web searches for “constant dimension codes”, “subspace codes”, “lifted MRD”, “subspace packings”, both cell notations and the exact cardinality. I checked the seven named papers on 2026-12-14 at 06:26:25–06:26:44 UTC. No reported lower bound for the cell or its dual exceeded Kurz (7.7).

| Source | Relevant scope of the reported improvements |
|---|---|
| [Li and Fu, Tables I–II](https://arxiv.org/pdf/2502.12518) and [bilateral multilevel construction, Tables 1–2](https://arxiv.org/pdf/2507.07842) | Four-space improvements start at lengths 12 and 13, respectively. |
| [Wang, Yao and Fu, Table 11](https://arxiv.org/pdf/2508.01258) and [Wang et al., Table 1](https://arxiv.org/pdf/2508.03196) | Lengths at least 15 and 17, respectively, at distances 6 or 8. |
| [Xu and Li, Section 3](https://arxiv.org/pdf/2510.27071) and [Fu et al., Table 1](https://arxiv.org/pdf/2609.24239) | The first uses even t ≥ 2 and distance 4t. The second reports lengths 17–19. Its Theorem 7 requires n ≥ 2k + ⌈δ/2⌉ + 1 = 10 here. |
| [Kumar and Singh, Table 1](https://gja.intrasci.net/article_25158_856821bd2b5bc9082efb1f81f17ea132.pdf) and [Alfarano, Neri and Toesca, Proposition 2.5](https://arxiv.org/pdf/2607.07479) | The first improves bounds for three-spaces. The second requires intersection dimension t below the prescribed minimum ℓ, excluding t = ℓ = 2 here. |

The public abstracts of [Zhang et al.](https://doi.org/10.1587/transfun.2025EAL2015) and [Singh and Singh](https://doi.org/10.1007/s00200-026-00729-6) give examples at lengths 13 and above. [Singh and Singh](https://doi.org/10.1007/s12095-025-00795-6), [Xu and Song](https://doi.org/10.1109/TIT.2025.3596103), [Niu et al.](https://doi.org/10.1007/s12095-026-00897-9), [He et al.](https://doi.org/10.1007/s10623-026-01972-1) and [Singh and Kumar](https://doi.org/10.1016/j.disc.2026.115236) were screened through public abstracts or previews. I found no matching value or general attainment result there. I could not rule out other entries in the full journal tables.

At 06:26:27–06:27:24 UTC on December 14, the [V3R1T4S trophy case](https://github.com/elder-plinius/V3R1T4S/blob/e9776400e4a170d5b4f4770c29825860525dff38/TROPHY_CASE.md), [known-knowns](https://github.com/elder-plinius/V3R1T4S/tree/e9776400e4a170d5b4f4770c29825860525dff38/known-knowns) and [open and closed pull requests](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+%22subspace%22) showed no match. The nine task-specific requests concerned length-seven planes or longer binary codes. GitHub searches for “constant dimension codes” and “subspace codes” in projects updated since 2024-12-14, followed by release checks at 06:27:56–06:28:02 UTC, covered [Boisclair](https://github.com/jboisclair1/constant-dimension-codes), [VerifyHash](https://github.com/verifyhash/coding-theory-records/releases), its [binary length-eight code](https://github.com/verifyhash/record-subspace-code-a2-8-4-4-5005), [owhs](https://github.com/owhs/code-table-improvements) and [TheBenMeadows](https://github.com/TheBenMeadows/code-table-search). None supplied this cell or its dual. Rate limits stopped OpenAlex and a further GitHub search for LMRD repositories.

pass: true
