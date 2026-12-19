# Novelty review of A389690(26)

context: fresh subagent

**Finding.** The exact maximum 10,400 and the full histogram in `object/A389690_26.txt` would fill a previously absent cell. I found no public value or witness tying or exceeding that period at maximum move 26, and no propagation from the known rows. This finding concerns novelty of the exact term. The upper bound and full enumeration require the separate computational checks.

## Current table and history

I made one default-identity curl request per linked OEIS URL on 2026-12-19 UTC. All seven returned the actual content on the first request. I retained bytes, headers, start and end times, return codes and digests locally.

| Source and observation | Start UTC | HTTP | SHA-256 |
|---|---|---|---|
| [Entry ends at a(22) = 4464](https://oeis.org/A389690) | 00:55:40Z | 200 | 9952bd28a91c447579b11e80b43a88ce152d89c5368a092fe4920ff55f110eda |
| [b-file, last row **22 4464**](https://oeis.org/A389690/b389690.txt) | 00:55:57Z | 200 | a0fc3d77b3ef73421b37232cc8d9071031a7eddaf9f5d6f3ce5b0c6fa418a2b8 |
| [Revisions 36–27](https://oeis.org/history?seq=A389690) | 00:56:03Z | 200 | f427da6df01fe8413eeb87d0610ca6e3c5d0ee49f13b229c7c4306c034da6091 |
| [Revisions 26–17](https://oeis.org/history?seq=A389690&start=10) | 00:56:11Z | 200 | 27dcc8f6e1d1ff020aef80300b43254915c24ec8b9e6df4961b5c268caaa47f7 |
| [Revisions 16–7](https://oeis.org/history?seq=A389690&start=20) | 00:56:17Z | 200 | 5e1b2588831f258bf21feeabac623a7fc08e082f6b2e77c465151c2f03714621 |
| [Revisions 6–1](https://oeis.org/history?seq=A389690&start=30) | 00:56:22Z | 200 | 372c3ed477e8a2ffba32509b05cebf0aa4e9ffc34d60f02db0b8a1eb8bd8e9fe |
| [Linked Python, example through 10](https://oeis.org/A389690/a389690_2.txt) | 01:00:59Z | 200 | 9fe51a4caa7f2d3f381c44fcb39b43c270c7bab12204e9cbf7e6e2c59999b61f |

My HTML parser found all 36 revision numbers once each in descending order. The sole DATA change, in revision 2, gives the same 22 values as the entry and b-file. I checked the other fields and page text for a later term, including comments and deleted material visible in the diffs. I found no a(26). The [data mirror](https://github.com/oeis/oeisdata/blob/main/seq/A389/A389690.seq) also shows revision 36 dated 26 October 2025. The packet's b-file and Python match byte for byte. The HTML differs in generated page metadata and passive CDN markup. The extracted data and edit histories agree. No challenge page appeared. I did not execute any fetched script or retry a request. I saw no apparent prompt injection.

## Prior work in the project

I searched the [trophy list](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/TROPHY_CASE.md), [complete public tree](https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/main?recursive=1) at `f74d96a764569e8c1b6c59984784c593bca07cc4`, [corrections](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/READ_BEFORE_CITING.md) and [target](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/known-unknowns/graphs-games-automata/subtraction-game-max-period-terms.md). The tree was untruncated, with 14,212 paths under known-knowns. Only one package was in the target directory. Its [object](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/known-knowns/subtraction-game-max-period-terms/2026-10-26-dmitrl-dev-3ed08eea/object/A389690_23.txt) matches `inputs/A389690_23.txt` byte for byte.

I searched open and closed PRs for both sequence IDs, the target slug, “subtraction game”, “subtraction”, “Sprague-Grundy” and “Flammenkamp” and checked the relevant discussions. [#699](https://github.com/elder-plinius/V3R1T4S/pull/699) proposes the target. [#781](https://github.com/elder-plinius/V3R1T4S/pull/781) merged on 17 November 2026 for a(23) = 3,570. Its [README](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/known-knowns/subtraction-game-max-period-terms/2026-10-26-dmitrl-dev-3ed08eea/README.md) publicly discloses a(24) = 3,680 and a(25) = 4,104 outside the reviewed claim. [#859](https://github.com/elder-plinius/V3R1T4S/pull/859) reports matching values. I count these disclosures as prior information. The stated starting row 23 is filled. No relevant open PR surfaced through 01:07:34 UTC. The project has [no releases](https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100).

## Other records, literature and code

I searched 19 December 2024 through 19 December 2026, with older sources checked where relevant. Web and paper searches used the sequence IDs, title variants, longest or maximal eventual period, subtraction sets, nim-sequence and largest move. I also checked German, Chinese and Japanese variants. I kept the proposed answer and move set out of queries.

* In the [1997 dissertation](https://wwwhomes.uni-bielefeld.de/~achim/diss.ps.gz) I decoded the table on printed pp. 40–41 without executing PostScript. My separate win/loss recurrence matched all 44 rows, including preperiods. At maximum 26 its two records are 1,215 and 1,256. Those sets have the same numerical SG periods, but their SG preperiods are 173 and 50 against zero in the table. The text distinguishes the two sequences on p. 61. I found no all-set SG maximum there. The [1995 abstract](https://www.sciencedirect.com/science/article/pii/030439759500019S) concerns win/loss states.
* The [January 2025 report](https://github.com/hubsonsss/periodicity-of-the-Sprague-Grundy-function/blob/main/Sprawozdanie.pdf) plots three- and five-element sets. Recent papers cover [sink play](https://arxiv.org/abs/2601.18715), [additive families](https://arxiv.org/abs/2603.10414), [three moves](https://arxiv.org/abs/2609.05358), [infinite sets](https://arxiv.org/abs/2608.17654) or [one varying move](https://arxiv.org/abs/2611.28065). None of the material examined reports this cell.
* I searched public GitHub repositories, commits, PRs and issues and ran targeted code searches across 29 named repositories. I checked 20 release lists, including all 32 asset names on seven releases. I verified the published SHA-256 digests of all eight ZIPs and four standalone TeX sources, then scanned 337 non-PDF archive members and those four sources for sequence IDs and the proposed number locally. The [cubic and quintic](https://github.com/anon1919810/subtraction-game-periods/releases/tag/v1.0.0), [a,4a,c](https://github.com/TommyMaHaoKun/subtraction-games-a4ac/releases/tag/v1.1.1), [pair-sum](https://github.com/Z-bitlance/three-move-subtraction-periods/releases/tag/v0.1.0) and four-move releases [63](https://github.com/yonezaemon1-hub/no63-four-move-subtraction-sharp-preperiod/releases/tag/v1.0), [64](https://github.com/yonezaemon1-hub/no64-four-move-subtraction-nimwords/releases/tag/v1.0), [65](https://github.com/yonezaemon1-hub/no65-four-move-subtraction-nimwords/releases/tag/v1.0) and [67](https://github.com/yonezaemon1-hub/no67-fibonacci-fourmove-nimwords/releases/tag/v1.0) concern specific families. No matching record surfaced.

## Can earlier results generate this one?

My independent Python recurrence starts at heap zero and stores each complete window of length max S as bytes. The witness gives SG onset 79 and period 10,400, versus binary onset 18 and period 50. The prior witness gives SG onset 1,012 and period 3,570. The packet's 1,316 histogram counts sum to 33,554,432 and two sets fall in its maximum-period bin. I did not recompute that entire row.

* The two witnesses share seven moves and differ on 13. Adding 26 to the earlier witness, replacing 23 by 26, or shifting all moves up three gives periods 36, 35 and 31. I kept the lower moves or mapped them by x ↦ 23−x, allowed any subset of 23–25, required 26, and toggled up to two lower moves. The best of 3,712 distinct sets was 2,112.
* I reversed shifts of zero through 26−n on the proposed witness, restricted to positive moves below n, restored n, optionally reflected lower moves by x ↦ n−x and toggled up to two. For n = 22, 23, 24, 25 the best periods were 480, 424, 1,020, 1,800. I also tested every subset and superset of each unshifted restriction for 24 and 25, keeping the endpoint. At 24 the best of 6,143 was 940. At 25 the best of 8,191 was 1,800. Neither reaches its disclosed maximum.
* Among all 15,276 sets with largest move 26 and at most five moves, the longest period was 1,256. Among all 8,192 sets closed under x ↦ 26−x for x < 26, it was 2,052. The proposed set has gcd one. Dilation by k repeats each old SG value k times, so the only possible integer scale factors above one, 2, 13 and 26, give upper bounds 228, 52 and 52 from rows 13, 2 and 1. Arbitrary relabelling does not preserve subtraction and heap order.
* Even the period histogram cannot simply be carried forward. Both {1,4,25} and {1,6,25} have period 26. Adjoining 26 changes them to 51 and 131 respectively. The previous object serves as a calibration in `how-we-built-it/PREREG.md`. I found no published seed or valid shortcut furnishing this result.

## Limits

Priority is bounded by accessible sources and indexing. I could not inspect the [enlarged 1997 book](https://wwwhomes.uni-bielefeld.de/achim/publications.html) or the 1993 diploma thesis. The web tool could only supply indexed abstracts or excerpts for 2609.05358, 2608.17654 and 2611.28065. I checked the 1995 article by abstract. The web tool could not open the book summary in DVI format, an AI Proof Watch page or the publisher page for the 2024 linearity paper. The unscoped public code query missed the known project, so I used explicit repository scopes and direct reads. Even the scoped index missed the mirror file, which I read directly. I did not assume complete code coverage, inspect every fork, or read each PDF rendition and ancillary metadata asset. The edit tests cover the described transformations. They cannot rule out every imaginable derivation.

pass: true
