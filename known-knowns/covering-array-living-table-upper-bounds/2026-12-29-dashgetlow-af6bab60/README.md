# A strength-three construction for odd prime powers, with 3970 rows at 146 columns

## What

The construction proves CAN(3,q²+2q+3,q) ≤ 3q³−2q−1 for every odd prime power q ≥ 9 and gives one exhaustively verified CA(3970;3,146,11) improving both the 29 December 2026 live and November 2024 frozen bounds of 3971, with no equal or better result found in the specified comparisons.

The [proof](THEOREM.md) supplies the general upper bound. Its eleven-symbol instance is the single record entry. Every ordered triple of symbols occurs on every three columns of [the array](object/array.txt). Each line is one row, with A representing 10.

## Check it yourself

From this folder run `sh verify-it-yourself/run_checks.sh`. Expect **PASS** on the last line. The offline run took 3.88 seconds with a C11 compiler and Python 3.9 or later. [Details](RUN_IT_YOURSELF.md)

## Compared to

At 2026-12-29T00:27:57Z, [Smolen’s live table](https://github.com/chrispbsmolen/ca-tools/blob/main/table/ca_table.csv#L5304) gave 3971 for CAN(3,146,11) by projection from 181 and 192 columns. This saves one row. [Comparison and sources](the-record-we-beat/record.md)

## Not claimed

Optimality, priority for the underlying methods, separate records at other widths or alphabets, and external acceptance remain open. A short search can also produce an eleven-symbol bit assignment. The general argument is what removes the need for such a search as q grows.

## Credits

dashgetlow with OpenAI assistance. The construction builds on [Raaphorst, Moura and Stevens](https://rdrr.io/cran/CAs/man/RMScopies.html), [Mickael Bergeron’s shifted copies](https://github.com/MichelBacon/covering-arrays-rms-extension) and the matching, complementary choices of zero positions and shared grids of the [earlier nine-symbol submission](https://github.com/elder-plinius/V3R1T4S/pull/1628). Comparisons include Charles Colbourn’s tables [preserved by Ulrike Grömping](https://data2intelligence.de/ColbournTables/t3v11.html), the CLS construction, [Jack Yuan’s wider design](https://github.com/chrispbsmolen/ca-tools/blob/main/table/ca_table.csv#L18945), [Walker’s same-width design](https://github.com/robbywalker/ca-phf-research/blob/7bce5bde73bd6d7314902687b3323dcaf93941a6/results/3-146-11-3.cphf) and the references in [the novelty review](panel/novelty.md).
