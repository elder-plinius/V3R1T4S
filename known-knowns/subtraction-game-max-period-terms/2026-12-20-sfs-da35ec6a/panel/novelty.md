# NOVELTY review — A389690(29)

context: fresh ephemeral Codex CLI, isolated claim copy

**KNOWN.** My starting context contained the independent assignment, generic operating instructions, browser restrictions, workspace metadata and clock information. I saw no prior guidance about this result. I began with `CLAIM.md` at 2026-12-20 14:21:36 UTC. I used the frozen claim files and authorized public sources, without consulting other reviews or running supplied programs.

## Primary status

**KNOWN.** The following observations were made on 2026-12-20 UTC using direct `curl -q` GETs, once per URL, without retries, cookies, impersonation or proxies.

| Source | UTC | HTTP | Observed result |
|---|---|---:|---|
| [https://oeis.org/A389690](https://oeis.org/A389690) | 14:22:00–14:22:01 | 200 | 18,119 bytes, offset 1, last term **a(22) = 4464** |
| [b-file](https://oeis.org/A389690/b389690.txt) | 14:22:22–14:22:23 | 200 | 183 bytes, final line `22 4464` |
| [History](https://oeis.org/history?seq=A389690) | 14:22:23–14:22:24 | 200 | Revisions 36–27 |
| [History 10](https://oeis.org/history?seq=A389690&start=10) | 14:22:34–14:22:36 | 200 | Revisions 26–17 |
| [History 20](https://oeis.org/history?seq=A389690&start=20) | 14:22:36 | 200 | Revisions 16–7 |
| [History 30](https://oeis.org/history?seq=A389690&start=30) | 14:22:36–14:22:37 | 200 | Revisions 6–1, terminal page |

**NUMERICAL.** The entry and b-file agree on all 22 terms. The history contains exactly one DATA edit, at revision 2, with the same terms. Neither the proposed index nor its value appeared in these records. The live entry SHA-256 was `1934c7b3b455e1216c69c8f44c99fbeabb92778e38f65872635ac4a7c140dadd`. The [linked Python program](https://oeis.org/A389690/a389690_2.txt) returned HTTP 200 at 14:22:37 and uses complete nimber windows and mandatory largest move.

## Published comparisons

**KNOWN.** I checked the [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known-knowns](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/subtraction-game-max-period-terms), [releases](https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100) and [all-state pull-request listings](https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=all&per_page=100&page=1) at 14:23:05–14:23:51. The recursive tree was untruncated, with 15,527 entries. Fifteen listing pages yielded 1,463 distinct filings, 577 open and 886 closed. The release list was empty. The trophy file contained no matching result.

| Largest move | Published SG maximum | Evidence |
|---:|---:|---|
| 22 | 4464 | OEIS |
| 23 | 3570 | [Closed filing 781](https://github.com/elder-plinius/V3R1T4S/pull/781), stored object |
| 24 | 3680 | Disclosure in filing 781 |
| 25 | 4104 | Disclosure in filing 781 |
| 26 | 10400 | [Open filing 1515](https://github.com/elder-plinius/V3R1T4S/pull/1515), two maximisers |
| 27 | 10400 | [Open filing 1521](https://github.com/elder-plinius/V3R1T4S/pull/1521), one maximiser |
| 28–30 | No exact SG maxima located | Public survey |

**KNOWN.** The other initial gap, A389689(25) = 1036, was publicly disclosed in [issue 780](https://github.com/elder-plinius/V3R1T4S/issues/780) and [filing 859](https://github.com/elder-plinius/V3R1T4S/pull/859). The [outcome entry](https://oeis.org/A389689), its [b-file](https://oeis.org/A389689/b389689.txt) and all 35 [history revisions](https://oeis.org/history?seq=A389689) checked at 14:24:53–14:25:08 end at a(23) = 446. Both original gaps therefore have public numerical disclosures. I interpret the stated eligibility of later unpublished terms accordingly.

**KNOWN.** I obtained [Flammenkamp’s 1997 dissertation](https://wwwhomes.uni-bielefeld.de/~achim/diss.ps.gz) at 14:24:23–14:24:30, HTTP 200, SHA-256 `68b513ae3bdb9ba1ddee941d7a8b97a04663a2950865bb7d721f8ccb946f2c86`. Pages 40–41 list the 44 outcome records. Page 55 embeds 1036 at 25 and 4896 at 29. Pages 61–64 explicitly distinguish Grundy periods from outcome periods.

**NUMERICAL.** My direct recurrence reproduced all 44 printed outcome periods and onsets. The printed set {1,12,17,28,29} has SG onset 64 and period 4896. It supplies a lower bound for the present cell.

## Literature and code

**KNOWN.** I searched the 24-month interval beginning 2024-12-20 using live web and literature search, [Crossref](https://api.crossref.org/works?query.title=subtraction%20games&filter=from-pub-date:2024-12-20,until-pub-date:2026-12-20&rows=100), [arXiv indexing](https://arxiv.symmetricfunctions.com/keyword/subtraction%20game), and GitHub repository, issue and commit searches. Relevant results included the [2025 survey](https://library.slmath.org/books/Book71/files/GONC6-02.pdf), [additive games](https://arxiv.org/abs/2603.10414), [three-move classifications](https://arxiv.org/abs/2609.05358), and two [one-varying-move](https://arxiv.org/abs/2611.28065) [studies](https://arxiv.org/abs/2611.31336). These address restricted families or structural results.

**KNOWN.** I checked release listings for 20 additional research and game-software repositories and the three relevant upstream filing forks. I downloaded and verified the published digests of six relevant ZIP assets, including [cubic and quintic constructions](https://github.com/anon1919810/subtraction-game-periods/releases/tag/v1.0.0), [pair-sum periods](https://github.com/Z-bitlance/three-move-subtraction-periods/releases/tag/v0.1.0), [three-move word tables](https://github.com/TommyMaHaoKun/subtraction-games-a4ac/releases/tag/v1.1.1), and the [Overthink dataset and registry](https://github.com/gargarnav/overthink-conjecture-engine/releases/tag/v0.1.0). The latter covers 511 nonempty subsets through move 9. An [external filing](https://github.com/lefttosolve2/open-math-agents/pull/150412) concerns binary outcomes. I found no matching unrestricted SG result.

## Trivial-edit challenge and controls

**NUMERICAL.** My independently written literal mex recurrence, retaining complete windows from heap zero, produced the following results in the order of `object/A389690_29.txt`.

| Witness | First matching window starts | SG period | Outcome period |
|---|---|---:|---:|
| First | 252, 18342 | 18090 | 134 |
| Second | 230, 18320 | 18090 | 134 |

**NUMERICAL.** Adding 29 to the published maximisers at 23, 26 and 27 gives periods 31, 50, 228 and 50 respectively. As a positive control, adding 27 to the two published 26 maximisers gives 10400 and 40, recovering the known easy extension.

I normalized 51 distinct published examples by retaining moves below 29 and adjoining 29. I tested these and their reflections with zero or one lower-move toggle, plus two-toggle variants of the four published SG examples and nine selected outcome examples. Across **7,608 distinct games**, the largest period was **10400**. Neither submitted witness occurred. Both witnesses are at least eight lower-move toggles from the normalized examples. Every single lower-move toggle of either submitted witness reduced its period, with maximum 6030.

**PROVED-HERE.** Neither witness can arise by simply appending 29 to a maximiser at 28, since neither contains 28. Replacing 29 by 28 gives periods 32 and 64, whereas adjoining 28 to the published 23 witness gives 714. Appending 30 to either submitted witness gives 52, whereas the published 30 example has SG period 5296. These numerical inequalities exclude the corresponding replacement and restriction of neighbouring maximisers. Both witnesses have gcd 1, excluding nontrivial integer dilation. Period-preserving expansions of the identified earlier SG records cannot yield 18090.

**NUMERICAL.** Independent aggregation of the saved interval records gave identical results for `window` and `replay`.

```text
intervals 512
population 268435456
positive bins 2388
maximum 18090
multiplicity 2
attaining masks 98649426 99681618
periods strictly above 10400: 10 games
```

All 400 frozen controls matched my recurrence, with peak 468. Fresh exhaustive checks through width 10 reproduced both OEIS prefixes. The stored 23 histogram matched all 673 public bins.

**KNOWN.** `REPRODUCE.md` correctly credits the programs in filings 1515 and 1521. The public sources already implement the principal search methods. The contribution assessed here is the newly computed exact term and distribution. Increasing a program’s supported width still requires evaluating the new population. The published distributions supply neither its upper bound nor its frequencies.

## Assessment

**NUMERICAL.** The candidate strictly exceeds the identified same-cell examples and all tested straightforward propagations. I found no prior disclosure of the claimed term, no tie, and no applicable published rule supplying the distribution.

**KNOWN.** This conclusion is bounded by public indexing and accessible literature. I did not inspect the enlarged 1997 book or Bültermann’s 1993 thesis, and I did not independently rerun the resource-intensive full enumeration. The interval checks establish consistency of the supplied records. They cannot independently establish the entire exhaustive upper bound. I make no claim of algorithmic originality or monotonic growth across widths.

pass: true