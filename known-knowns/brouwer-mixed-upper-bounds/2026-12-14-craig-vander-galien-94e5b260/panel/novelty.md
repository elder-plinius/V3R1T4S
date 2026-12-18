# Novelty of the bound N(1,8,3) ≤ 656

context: fresh Codex subagent (internal review)

I found one public announcement of 656, [draft #1462](https://github.com/elder-plinius/V3R1T4S/pull/1462) from the same contributor. This review treats the Lean proof and that draft as **one claim**. The best established upper endpoint I found was 666. A second claim for 656 would tie the first and fail.

## Record and scope

I made one direct GET of [Brouwer’s mixed table](https://aeb.win.tue.nl/codes/23codes.html) at 2026-12-14T19:02:26Z with curl’s default user agent. HTTP 200, Last-Modified 2026-12-08T13:14:42Z, SHA-256 `846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7`. In the second distance-three table, row 1 and column 8 read **“486-666”**. The row counts binary positions. No note supersedes this cell. Thus 486 ≤ 656 < 666, a reduction of ten in the upper endpoint. This says nothing about attainment.

The [maintainer’s rule](https://github.com/elder-plinius/V3R1T4S/pull/1462#issuecomment-7706660628), posted at 16:47:21Z and read at 19:02:31Z on December 14, requires an applicable published theorem with checked hypotheses, a proof assistant, or peer review of a new written argument. The existing construction target concerns lower bounds. Draft #1462, opened at 05:32:39Z, already gives the same shell weights and excludes 657 by certificate and a written argument. I found no qualifying prior proof there under that rule. The submitted Lean theorem covers unrestricted finite subsets. It supplies the formal proof for the same announced result. I assign no separate priority to the formalization. Kernel replay and acceptance of the proposed target are separate questions.

## Tests against existing bounds

I removed the target from the distance-three tables and repeatedly propagated upper bounds through total length 14 until stable. I used fixing each kind of symbol, embedding by constants, viewing a bit as a ternary letter, restricting a ternary alphabet to two symbols, and encoding one ternary letter by two bits. I included puncturing from the target to smaller distances, where deleting a largest alphabet gives the distance-two upper bound. The best implied value was still 666.

* [The general ternary table](https://aeb.win.tue.nl/codes/ternary-1.html), read at 19:03:27Z, gives 333 at length eight, distance three. Fixing the bit gives 2 × 333. Fixing a ternary coordinate gives 3 × 222 from N(1,7,3). Keeping the two most frequent symbols gives ⌊3 × 444 / 2⌋ from N(2,7,3).
* Two bits in place of one ternary letter give 888 from N(3,7,3). Enlarging the bit alphabet gives 937 from N(0,9,3). The November 2026 Chang result cited by Brouwer gives 1249 for **two** bits and eight ternary positions. Shortening gives N(2,8,3) ≤ 2N(1,8,3). Halving 1249 would use that inequality backwards. Appending a constant bit gives only 1249.
* [Van Wee, Table I, p. 115](https://pure.tue.nl/ws/files/1995874/353803.pdf) gives 690 for eight ternary positions and one bit at packing radius one. [Litjens, Table 1](https://arxiv.org/abs/1606.06930) lists no improvement here. Deleting words, permuting coordinates and relabelling symbols in a published construction cannot exclude a larger unrestricted code.

I checked that tighter rounding of the ordinary split Delsarte linear program cannot account for this improvement. Here is a feasible fractional distance distribution of mass 666. Divide both rows by 216. Rows index bit distance 0 and 1, columns ternary distance 0 through 8.

```
216  0     0  6772  13441  15604  22550  10544  2801
  0  0  1512  5908  10201  19060  23630   7952  3665
```

Each row sums to 333 after division. The forbidden distances vanish and the diagonal is one. For a direct check, take the sum and difference of the displayed rows. Multiply entry t by (1 + 2z)^(8−t)(1 − z)^t and sum over t. The respective nonzero coefficients by degree are (0,143856), (4,42282), (6,1229580), (8,1458) and (5,944784), (6,472392). I checked these signs with exact arithmetic. This is a relaxation witness only. The proof uses the additional inequality (L−1)(L−2) ≥ 0 for **integer** shell load L. Combined with the signed kernel it forces 20|C| ≤ 13122, which the fractional witness violates by 198.

## Search coverage

I searched December 14, 2024 through December 14, 2026, also checking earlier cited work. All access times below are UTC on December 14, 2026.

* **Public record.** At 19:03:02–19:03:39 I searched titles and bodies of [all pull requests](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr) returned by the public API, 559 open and 878 closed. I checked the [trophy list](https://github.com/elder-plinius/V3R1T4S/blob/80cd7939aef9d1c6dea8e2b8b13c0db9b485ee60/TROPHY_CASE.md), [full tree](https://github.com/elder-plinius/V3R1T4S/tree/80cd7939aef9d1c6dea8e2b8b13c0db9b485ee60/known-knowns), and the mixed and unrestricted q-ary result indexes through 19:03:53. Search terms included `brouwer-mixed`, `23codes`, mixed binary/ternary, mixed Hamming, N(1,8,3) and A3(7,3) or A3(8,3), allowing whitespace. The recorded mixed construction gives N(10,4,5) ≥ 244. The other mixed upper-bound drafts #1463–1493 concern different cells. I found no second result for this cell and no [repository releases](https://github.com/elder-plinius/V3R1T4S/releases).
* **Literature.** Web and arXiv searches included “mixed binary/ternary codes”, “mixed Hamming packings”, “N(1,8,3)” with “656”, “A3(8,3)” with “333” or “328”, and Chang’s full title from the table. I also searched OpenAlex titles and abstracts at 19:06:23–19:06:28 for the two mixed-code phrases, “two binary coordinates”, and ternary codes with upper bounds or one-error correction. The [2025 ILP article](https://doi.org/10.3390/math13162633), both published and current data files in its [repository](https://gitlab.wigner.hu/naszvadi.peter/codes), and the [2026 QUBO benchmarks](https://arxiv.org/abs/2611.27637) gave no matching bound. Neither data file had any distance-three instance beyond length eight. [Tseng and Yu](https://arxiv.org/abs/2612.18146) treat binary codes. The two relevant Zenodo records [24641243](https://zenodo.org/records/24641243) and [24636029](https://zenodo.org/records/24636029), checked at 19:07:25–19:07:26, point to explicit mixed-code constructions.
* **Code and releases.** I searched GitHub repository descriptions, READMEs and commit messages with mixed-code terms, exact cell notation, “Brouwer” with “ternary” and “upper bounds”, and the proposed target name. I examined trees, release notes and asset listings at 19:04:18–19:04:34 and 19:06:52–19:07:10. [Mixed code formalizations](https://github.com/tomato414941/truth-mines/tree/816027b69221370815dcc26fbce5711712a63e9a/TruthMines/MixedHammingCodes) address larger distances. [Q-ary certificates](https://github.com/ramuza0113-sketch/qary-codes-lean4) list other cells. [Code table improvements](https://github.com/owhs/code-table-improvements), [orbit searches](https://github.com/TheBenMeadows/code-table-search), [packing records](https://github.com/TheBenMeadows/packing-records) and [science](https://github.com/loopstudioapp/science) supply lower bounds. The [constant-weight release assets](https://github.com/wille614/cw-code-upper-bounds/releases) apply to a different problem. I found no released certificate for 656 or better.

**Limits.** I screened public metadata and relevant files, without inspecting every binary attachment or pull request comment. The Sloane PDF mirror and the ILP data repository’s releases API returned HTTP 403. I could read the latter’s tree and data files. Two GitHub commit searches flagged incomplete results, and a further search for “23codes.html” returned HTTP 403. I did not retry blocked requests. I located Chang’s two-bit result in the table notes only. An earlier qualifying proof of 656 or less for this cell, including a valid implication from another cell, would overturn this assessment.

pass: true
