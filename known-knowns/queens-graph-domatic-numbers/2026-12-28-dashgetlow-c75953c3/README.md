# Independent domination on the 13 × 13 queens graph

## What

The maximum number of independent dominating classes in a partition of all 169 squares of the ordinary 13 by 13 queens graph is 21.

**PROVED-HERE.** One exact value under p3. The [grid](object/board.txt) and [proof](PROOF.md) give both directions. Twenty teams have eight members and one has nine. Every seven-member team uses one of five special squares, so even 22 teams would require at least 171 squares.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` with Python 3.9 or later. Expect a final line of `PASS`. The local replay took 29.51 seconds. [Full instructions](RUN_IT_YOURSELF.md) include a separate replay of both SAT proofs.

## Compared to

**KNOWN.** [Lauri’s Table 1](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), requested at 2026-12-28T00:27:58Z, stops at 12. No Q13 value is listed. The [novelty review](panel/novelty.md) found no previous exact result or matching construction in the sources checked.

## Not claimed

No ordinary or total domatic value, change to a smaller board, separate credit for the counting bound, new minimum-team classification, or proof of historical priority.

## Credits

Contribution by dashgetlow. [Hedetniemi et al.](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/) and [Lauri](https://doi.org/10.47443/dml.2025.112) studied the partition problem. Use the [corrigendum](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) for corrected values. Prior minimum-set work includes [Gibbons and Webb](https://citeseerx.ist.psu.edu/document?doi=a91d3db97dfb441757ea2be53e0a7628e6aa661e&repid=rep1&type=pdf#page=9), [Bozóki et al.](https://www.combinatorics.org/files/v26i4p45/13x13_7Qi.html), [Davies](https://github.com/jasondavies/queen-domination) and [OEIS A002567](https://oeis.org/A002567). Compare the weighted bounds in [Stackruns](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/), [PR 1610](https://github.com/elder-plinius/V3R1T4S/pull/1610), and the previous [Q12 independent partition](https://github.com/elder-plinius/V3R1T4S/pull/1615). Solver checks use [CaDiCaL](https://github.com/arminbiere/cadical) and [DRAT-trim](https://github.com/marijnheule/drat-trim). See [comparisons](panel/novelty.md) for the remaining sources.
