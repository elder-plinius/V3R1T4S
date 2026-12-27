# Independent domination on the 12 × 12 queens graph · lower bound

## What

The explicit partition in `candidates/half19.txt` proves idom(Q₁₂) ≥ 19, raising the lower endpoint of Lauri’s corrected Table 1 by one.

The reviewed file `candidates/half19.txt` is included byte for byte as [object/board.txt](object/board.txt). Each row is a board row. Equal labels indicate one team. All labels 0 through 18 occur. Eight teams contain seven squares and eleven contain eight. The checker rejects repeated lines within teams and any exterior square with no teammate on its row, column or either diagonal. Other colours never block attacks.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package folder. Expect final line `PASS` in roughly 0.58 seconds here. Requires Python 3 with its standard library. See [replay instructions](RUN_IT_YOURSELF.md).

## Compared to

[Juho Lauri, corrigendum, Table 1](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), idom at n = 12, 18–20, retrieved 2026-12-27T16:47:16.855672Z. The lower bound changes from 18 to 19.

## Not claimed

This partition proves a lower bound only. It does not exclude a twentieth team or address total domination. No claim of historical priority or a new general algorithm.

## Credits

dashgetlow. See [Lauri's original paper](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf), [Hedetniemi and coauthors](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/), [Stackruns](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/), [OEIS](https://oeis.org/A075324) and the [comparison review](panel/novelty.md).
