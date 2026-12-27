# Independent domatic lower bound on the 12 × 12 queens graph

context: fresh subagent

**p1 passes.** The supplied partition raises the published lower bound from 18 to 19. This leaves 19 or 20 on the evidence considered here. The scope is this single entry. The search found no prior result establishing 19 or better, and cannot guarantee historical priority.

## Status on 27 December 2026

I made one plain GET per bank document, with no retries. Each returned HTTP 200. UTC request times, response dates, raw files and SHA-256 digests are in [the receipts](novelty-files/receipts.jsonl) and their directory.

- At 16:47:16 UTC [Lauri's corrigendum](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), p. 34, Table 1, gave “idom(Qn) 5 7 8 10 12 15 16 18 18–20” for n = 4 through 12. The last interval agrees with [the original paper](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf), Fig. 3.4c and Theorem 3.10, retrieved at 16:47:27 UTC.
- [A292192](https://oeis.org/A292192) at 16:47:45 UTC ends at ordinary dom(10) with outdated terms 13, 16. [A075458](https://oeis.org/A075458) at 16:47:46 and [A075324](https://oeis.org/A075324) at 16:47:48 give minimum single-set sizes 6 and 7 at n = 12, respectively. None lists a competing idomatic partition. The previously unavailable auxiliary A002568 remains unchecked. It counts minimum single sets and is outside the bank's three entries.

## Prior art checked

I searched the 24 months ending 27 December 2026, including post-corrigendum searches for Lauri, errata, queens graphs, idomatic and independent domatic partitions, idom(Q12), 19, 20, fall coloring and fall colouring, including arXiv, OEIS, GitHub and Zenodo. [Hedetniemi et al.](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/) end Table 5 at n = 9. [Stackruns, 12 October 2026](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/) report ordinary dom values 19 and 21 for n = 11 and 12. Their 12-board has 45 within-class attacking pairs.

The [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md) had no matching entry. The [known-knowns directory](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/queens-graph-domatic-numbers) contained only the total Q10 result. [Releases](https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100) returned an empty list, hence no release assets. I checked [default-branch code hits](novelty-files/gh-code-urls.json), public repository and issue searches, and [all seven matching PRs](novelty-files/pulls.json). Open #954, #1069 and #1062 address ordinary domination, open #1358, #1609 and #1610 and closed #1063 address total domination. [PR #1609](https://github.com/elder-plinius/V3R1T4S/pull/1609) also uses 19 teams of the same sizes but has 116 attacking pairs. Total domination requires a teammate attacking each member. Ordinary domination need not enforce independence. Neither supplies this lower bound.

## Object comparison

[Offline code](novelty-files/compare.py) and [results](novelty-files/compare.txt) check all 144 positions, with eight teams of seven and eleven of eight, zero attacking pairs and zero missed square–team pairs. The candidate has half-turn symmetry up to renaming. I extracted all 17 boards from both Lauri PDFs and two from the Stackruns SVG, checked four PR transcriptions against their public SHA-256 values and read the fifth board from #1609.

For all eight board symmetries and every order-preserving choice of rows and columns of the smaller size, I allowed each old label to map to its most frequent new label, even allowing mergers. The remaining mismatches lower-bound edits under bijective relabeling. I repeated this in reverse to allow splits. In the forward direction the six 12-board comparisons require at least 91 changes each, including 100 for Fig. 3.4c and 103 for #1609. At most one team coincides with Fig. 3.4c and none with the other five. At sizes 11, 10 and 9 the respective minima are 70, 56 and 48 changes on retained cells. This rules out direct restriction, border extension, renaming or a few local edits of these examples.

Splitting any independent class leaves each piece unable to dominate omitted classmates. Merging two independent dominating classes creates internal attacks. The minimum size 7 yields only the upper bound floor(144/7) = 20. Retaining all 18 teams of the corrected Q11 board unchanged on its old squares would confine the new team to one added row and column. At most two independent queens fit there. No larger partition implying this value was found. The supplied search combines independent sets via exact cover. Novelty attaches to the stronger bound, with no claim of a new algorithm.

pass: true
