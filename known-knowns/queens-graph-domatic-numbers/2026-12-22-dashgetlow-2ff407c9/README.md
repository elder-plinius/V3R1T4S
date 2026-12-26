# A 12-square certificate for total domination on the queens graph

## What

The total domatic number of the 12 by 12 queens graph is at most 19.

Each team must attack every square, including the squares occupied by its own members. Give the twelve marked squares in [the certificate](object/marks.txt) weight two and the others weight one. The board has weight 156. The exhaustive checker rules out a team of weight at most seven. Twenty disjoint teams would require at least 160.

## Check it yourself

From this directory run `sh verify-it-yourself/run_checks.sh`. Expect a final line of `PASS` in a few seconds with a C++17 compiler. [Full argument and instructions](RUN_IT_YOURSELF.md).

## Compared to

[Juho Lauri’s 2026 correction](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), Table 1, total domination at n = 12, gives 18–20. Retrieved 2026-12-22T17:58:26Z. The upper endpoint drops by one.

## Not claimed

This p2 claim is limited to the upper bound. It does not assert a construction, a new count of minimum teams, a novel general method or priority over unpublished work. The fast check proves the inequality directly. The two large solver traces are retained locally with their digests and reconstruction details. The fast check does not replay them. No public proof archive has been created.

## Credits

dashgetlow. Comparison with [Lauri’s original paper](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf) and the correction above. [Hedetniemi and coauthors](https://combinatorialpress.com/article/cn/volume%20235/on-the-domatic-numbers-of-queens-graphs.pdf) discuss packing small teams. [Stackruns](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/) used a related weighted argument for ordinary domination on Q11. [OEIS A002566](https://oeis.org/A002566) credits Eric W. Weisstein for the count 72. See also [minimum size](https://oeis.org/A303003), the [review of adjacent claims](panel/novelty.md), [CaDiCaL](https://github.com/arminbiere/cadical/tree/rel-2.1.3) and [DRAT-trim](https://github.com/marijnheule/drat-trim).
