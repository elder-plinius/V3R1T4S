# Independent domination on the 12 × 12 queens graph · upper bound

## What

The independent domatic number of the ordinary 12 by 12 queens graph is at most 19.

There are no independent dominating sets below seven squares. In a partition into 20 classes, at least 16 must have size seven. That leaves 32 squares for four classes. At least two of those classes must have size at most eight, since 7 + 9 + 9 + 9 exceeds 32. Every disjoint qualifying pair consists of two eights by exhaustive testing. A remaining seven could have paired with another small class, so all four must have size eight. The checker tries all triples and tests the forced fourth class. No fourth class works. At least 21 classes would need at least 147 squares.

The checker enumerates maximal nonattacking placements in increasing row order and groups the 840 sevens into 105 orbits. In a packing, take its first represented orbit and map a chosen member to that orbit's representative. All its other members remain eligible. A union of d−1 mutually intersecting families cannot supply d disjoint sets, so the recursion branches on every remaining option, excluding already handled choices. Symmetry expansion recovers 226,734 distinct packings. The eight lines of `object/remainders.txt` give the forced fourth teams after symmetry expansion, sorted as text. Each index is 12 times the zero-based row plus the column. The checker regenerates these from scratch and compares them to the file. It takes no list of prefixes on trust.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package folder. Expect final line `PASS` in roughly 69.10 seconds here. Requires Python 3, a C++17 compiler and assertions enabled. See [replay instructions](RUN_IT_YOURSELF.md).

## Compared to

[Juho Lauri, corrigendum, Table 1](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), idom at n = 12, 18–20, retrieved 2026-12-27T16:50:49.249694Z. The upper bound changes from 20 to 19.

## Not claimed

This is the independent upper bound only. DRAT checks the reduced formulas. The geometric enumeration and encoding arguments are separate. No result on ordinary or total domination follows here. No claim of historical priority or a new general algorithm.

## Credits

dashgetlow. See [Lauri's original paper](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf), [Hedetniemi and coauthors](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/), [Stackruns](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/), [OEIS](https://oeis.org/A075324) and the [comparison review](panel/novelty.md). Proof tools include [CaDiCaL](https://github.com/arminbiere/cadical/tree/rel-2.1.3) and [DRAT-trim](https://github.com/marijnheule/drat-trim).
