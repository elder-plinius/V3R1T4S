# A 343-row covering array on 38 five-level factors

## What

The explicit CA(343; 3, 38, 5) proves CAN(3, 38, 5) ≤ 343, strictly below the 361-row minimum in the supplied 28 December 2026 table and the 365-row frozen Colbourn bound.

## Check it yourself

Run **sh verify-it-yourself/run_checks.sh** from this folder with a C11 compiler and Python 3.8 or later. Expect PASS on the last line. The local run took 0.31 seconds including compilation.

## Compared to

At 2026-12-28T16:22:19Z, the [Smolen table](https://github.com/chrispbsmolen/ca-tools/blob/main/table/ca_table.csv#L14466) gave 361 rows for CAN(3,38,5) by projection from 44 columns. This design saves 18 rows (4.99%). [Record and scope](the-record-we-beat/record.md).

## Not claimed

Optimality, a lower bound, a general construction theorem, exclusive priority and external acceptance remain outside this claim.

## Credits

dashgetlow, with OpenAI model assistance in search, checking and documentation. The construction uses the [Raaphorst, Moura and Stevens blocks and shifted copies](https://rdrr.io/cran/CAs/man/RMScopies.html) and builds on [Bergeron's work](https://github.com/MichelBacon/covering-arrays-rms-extension). We compared against [Bai XunDi](https://doi.org/10.5281/zenodo.23787055) in [Christopher Smolen's table](https://github.com/chrispbsmolen/ca-tools), [Charles Colbourn's tables preserved by Ulrike Grömping](https://github.com/ugroempi/CAs/blob/main/ColbournTables.md), including TJ-IM, [Numaro](https://numaro.tech/research/covering-arrays-colbourn-2026/) and [Go Check Yourself](https://gocheckyourself.org/covering-arrays/). See [the independent review](panel/novelty.md) for additional comparisons.
