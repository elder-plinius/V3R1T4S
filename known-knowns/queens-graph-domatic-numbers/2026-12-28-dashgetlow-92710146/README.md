# The ordinary domatic number of the 13 × 13 queens graph

## What

The ordinary domatic number of the 13 by 13 queens graph is exactly 22.

**PROVED-HERE.** The [partition](object/board.txt) reaches 22. A partition into 23 teams would need at least 15 disjoint teams of seven, each meeting a common set of only 13 squares. The [proof](PROOF.md) and [independent reviews](panel/gate.md) establish one exact value under p3.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

The last line should be PASS. The local run took 5.8 seconds using Python and C++17. See [reproduction](RUN_IT_YOURSELF.md) for additional SAT checks and construction replay.

## Compared to

**KNOWN.** [Lauri’s corrected Table 1](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), read at 2026-12-28T14:31:36.398156+00:00, ends at 12. At 13, the strongest earlier ordinary lower bound we found was 21, from [PR 1618](https://github.com/elder-plinius/V3R1T4S/pull/1618). See [prior work](panel/novelty.md) and the [source record](the-record-we-beat/record.md).

## Not claimed

No change to smaller boards, independent or total domination. No separate novelty claim for the single-team census, weighting argument or upper bound. The priority search is limited to public sources checked.

## Credits

Contribution by dashgetlow. [Hedetniemi et al.](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/) and [Juho Lauri](https://doi.org/10.47443/dml.2025.112) studied this partition problem. See [Lauri’s corrigendum](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) for the corrected values. [Bozóki, Gál, Marosi and Weakley](https://www.combinatorics.org/files/v26i4p45/13x13_7Q.html) list the minimum dominating sets. Our eight small teams are images of representatives 14 and 25. [Stackruns](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/) used a weighted exclusion on a smaller board. Compare [PR 1062](https://github.com/elder-plinius/V3R1T4S/pull/1062) and the earlier independent partition linked above. The certification uses [CaDiCaL](https://github.com/arminbiere/cadical) and [DRAT-trim](https://github.com/marijnheule/drat-trim).
