# Novelty review of ordinary dom(Q₁₃) = 22, joint p3 only

context: fresh subagent

The strongest prior ordinary lower bound I found is **21**, inherited from the public [independent partition in PR 1618](https://github.com/elder-plinius/V3R1T4S/pull/1618). The proposed 22-way partition improves it strictly and attains a readily derived upper bound. I found no earlier attainment, exact result or propagation rule giving 22. I credit only the joint result. I would give no separate priority credit for the counting method, the catalogue or the upper bound.

## Live status

Each direct read used one GET with client V3R1T4S and no redirects or retries. All four returned HTTP 200 and readable content. Completion times on 2026-12-28 are UTC.

| Source | Time | Value read |
|---|---|---|
| [Lauri, corrigendum, Table 1](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) | 14:31:36 | Ordinary 18–20 at 11, 20–21 at 12. Table ends at 12. |
| [OEIS A292192](https://oeis.org/A292192) | 14:31:37 | Ordinary values end at 10, with 13 and 16 at 9 and 10, superseded by Lauri's 15 and 17. No term 13. |
| [OEIS A075458](https://oeis.org/A075458) | 14:31:38 | Minimum dominating set sizes 6, 7, 8 at orders 12, 13, 14. |
| [OEIS A075324](https://oeis.org/A075324) | 14:31:39 | Minimum independent dominating set sizes 7, 7, 8 at the same orders. |

The last two sequences concern a single class. The ordinary minimum alone yields only ⌊169/7⌋ = 24 as an upper bound.

## Search from 2024-12-28 through 2026-12-28

[Search terms and indexed results](novelty-files/search.json) include web, arXiv, later corrections, code and data hosts. [Hedetniemi et al.](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/) and [Lauri's original](https://doi.org/10.47443/dml.2025.112) give no order-13 result. I found no subsequent erratum or paper giving one. [Stackruns, 12 October 2026](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/) reports 19 and 21 at orders 11 and 12 and explicitly excludes orders 13 upwards. No order-14 or larger partition yielding 22 by restriction surfaced. Simple cropping can remove the only attacking queen of a retained square.

The public [TROPHY_CASE.md](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md) had no relevant entry. The untruncated tree at f74d96a764569e8c1b6c59984784c593bca07cc4 had one [known-knowns result for this problem](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/queens-graph-domatic-numbers), total 16 at 10. [Both PR states](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+domatic) yielded nine open claims and closed #1063. Ordinary #954 and #1069 address 19 at 11, #1062 gives 21 at 12. Total #1358 concerns 11. Total #1609/#1610 and independent #1615/#1616 concern 19 at 12. Only #1618 concerns 13. Its independent upper bound cannot constrain all ordinary partitions.

Global GitHub issue, commit and repository searches included queen/queens, domatic, A292192 and both pages of the broader recent queens graph search. The matched [12fn index](https://github.com/12fn/open-math-progress) references a different edge-domatic problem. [queensdom-lab](https://github.com/LyLyTM/queensdom-lab) studies a single dominating set. I checked releases separately for the project, the submitting fork and related repositories. Eleven lists were empty. [Coldcore](https://github.com/Mapika/coldcore/releases) had six releases with five attached files in total, for covering codes, checksums and verification. No relevant asset surfaced. Public searches cannot exclude private or unindexed work.

## Object comparison

[Independent comparison](novelty-files/compare.py) checks domination and bounds the most cells retainable by any label map, even allowing several old labels to merge. For each of the eight board symmetries and each order-preserving choice of retained rows and columns, it sums each old class's largest overlap with any new class. [Results](novelty-files/compare.txt) force at least 127 of 169 cells to change from #1618, 90 of 144 from either #1062 or Stackruns at 12, 100 and 101 from #1615 and #1609 respectively, and 68 of 121 from Stackruns at 11. The downloaded #1618 board matches the supplied baseline byte for byte. No class there is large enough to split into two dominating sets. These comparisons exclude a simple relabelling, boundary addition or small repair of those grids.

The [Bozóki–Gál–Marosi–Weakley appendix](https://www.combinatorics.org/files/v26i4p45/13x13_7Q.html) is important prior art. Its 41 representatives give 288 oriented seven-sets. The first eight classes are images of solutions 14 and 25, four each. None of the remaining thirteen eights and one nine even contains a published seven-set. The construction scripts use geometric enumeration and search for disjoint completions. Even treating those first eight classes as published seeds leaves 113 cells requiring fourteen more dominating classes. The catalogue alone cannot yield this by symmetry and padding.

In fact 112 of the 288 sets avoid all corners and the centre, so #1618's five-cell argument does not transfer. All 288 meet the thirteen marks in encoding A. Taking the published census as complete, at most thirteen disjoint classes can have size seven, so 23 classes require at least 8 × 23 − 13 = 171 cells. This is why the attainment matters. Proof certification is evaluated separately.

[Direct read log](novelty-files/reads.jsonl) records URLs, UTC, SHA-256 and response status. Offline comparison from the evidence directory uses `python3 -B compare.py`. The scripts for live collection are archival and should not be rerun against these URLs.

pass: true
