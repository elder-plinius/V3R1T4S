# Novelty review · queens-graph-domatic-numbers · p2

context: fresh subagent

**Strict improvement found.** For unrestricted partitions into independent dominating sets of the ordinary 12 × 12 queens graph, the proposed upper bound is 19. The best prior upper bound I found is 20. This review concerns novelty of the bound only. The 19-board is a control. Soundness of the encodings and proof replay are separate checks.

## Public status

One plain GET of [Lauri’s corrigendum, Table 1](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) returned HTTP 200 on 2026-12-27 at 16:50:49 UTC. The idom row under 12 reads “18–20”. [Lauri 2025, Theorem 3.10](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf) gives the same ceiling by dividing 144 by 7. The corrigendum supersedes the nearby smaller-board results.

All three bank OEIS pages returned HTTP 200 that day. [A292192](https://oeis.org/A292192) at 16:51:06 UTC records ordinary dom through n = 10, still ending 13, 16. [A075458](https://oeis.org/A075458) at 16:51:09 and [A075324](https://oeis.org/A075324) at 16:51:11 give single-team minima 6 and 7 respectively at n = 12. None gives this partition bound. The earlier unavailable auxiliary A002568 concerns counts of minimum single teams. I left it unchecked and used no value from it. [Receipts](novelty-files/receipts.jsonl) give URLs, times, statuses and SHA-256 digests of the saved responses.

## Closest results

I searched 2024-12-27 through 2026-12-27, including post-corrigendum work, using the paper title, Lauri, errata, queens graph, idomatic, independent domatic, fall coloring, Q12 and the bank slug across web, arXiv, OEIS, Zenodo and GitHub indexes. No later correction, paper or code giving this exclusion surfaced. [Hedetniemi et al., Table 2](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/) stops at n = 9. [Stackruns, October 2026](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/) treats ordinary dom on 11 and 12. Its 12-board bound 21 cannot sharpen 20.

The [trophy case](novelty-files/trophy.md) had no matching entry, [releases](novelty-files/releases.json) had no assets or releases and the [known-knowns directory](novelty-files/known.json) contained only total domination on 10. I checked [open](novelty-files/pr-open.json) and [closed](novelty-files/pr-closed.json) PRs and cross-checked the [global slug search](novelty-files/global-pr.json). PRs 954 and 1069 concern ordinary dom on 11, 1062 ordinary dom on 12, 1063 and 1358 total dom on 10 and 11. PRs [1609](novelty-files/files-1609.json) and [1610](novelty-files/files-1610.json) give a superficially identical 19 on 12 for total domination. That requires teammates to attack members, which independence forbids. These searches cannot rule out unindexed work.

## Tests for immediate consequences

- My [comparison](novelty-files/compare.py) read both PDFs and public PR board patches. It found 57, 125 and 0 like-labelled attacking pairs in Lauri’s Figures 3.2c, 3.3c and 3.4c respectively. The independent example uses 18 labels. Corrected Figures 2b and 2c use 16 and 18 labels on smaller boards. PRs 1062, 1609 and 1610’s control have 45, 116 and 121 attacking pairs respectively. None matches the 19-control under board symmetries and arbitrary relabelling. Restricting a larger board can remove dominators, and a smaller-board bound need not persist on extension.
- Twenty teams need at least sixteen sevens, since fifteen sevens with five eights would use 145 squares. I verified eight packings of sixteen sevens plus three eights in the submitted data. Their eight leftover squares fail independence and domination. Thus cardinalities and even packing nineteen of the needed teams permit the target profile. Deciding joint completion across all packings requires additional work. The claimed exclusion allows arbitrary prefixes and remainders subject to the geometry, with no half-turn requirement. Above 20 the minimum size already suffices.
- PR 1610’s marks miss 280 supplied independent sevens in each orientation. More generally I constructed a [fractional cover](novelty-files/fraction.json) by [linear programming](novelty-files/fraction.py) and verified it with exact rational arithmetic. Spread each listed mass uniformly over eight symmetries. Every square has load one, with total mass 16 on valid sevens and 4 on valid eights. Any additive square weights assigning every admissible team weight at least one must therefore sum to at least 20. No such direct weighting can prove 19.

Run `python3 compare.py` in `novelty-files` with pypdf and assertions enabled to reproduce [the tests](novelty-files/comparison.txt), including the rational check without an optimizer.

pass: true
