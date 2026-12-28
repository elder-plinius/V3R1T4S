# A 2,168-row covering array for 102 nine-level factors

## What

The supplied array proves CAN(3,102,9) ≤ 2168, one row below the minimum of 2169 in both the supplied ca_table.csv and the November 2024 Colbourn series for strength 3 and nine symbols at widths of at least 102.

This is one explicit upper bound. For any three columns, every ordered choice of their three symbols occurs at least once among the rows.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` in this folder. The last line should be **PASS**. A local run took 1.67 seconds including compilation. The [replay instructions](RUN_IT_YOURSELF.md) require Python 3.9 or newer and a C11 compiler. No downloads are needed.

## Compared to

At 2026-12-28T17:20:29Z, [Christopher Smolen’s table](https://github.com/chrispbsmolen/ca-tools/blob/main/table/ca_table.csv#L4092) gave 2,169 rows at 102 columns by projection from widths 134 and 140. The [historical comparison](the-record-we-beat/record.md) gives the same minimum. This matrix saves one test.

## Not claimed

The minimum possible number of rows, a general family theorem, priority for the underlying methods and external acceptance remain outside this claim.

## Credits

dashgetlow, with OpenAI assistance for construction, verification and documentation. This work builds on [Raaphorst, Moura and Stevens](https://rdrr.io/cran/CAs/man/RMScopies.html), [Mickael Bergeron’s shifted copies](https://github.com/MichelBacon/covering-arrays-rms-extension) and the [earlier five-symbol repair](https://github.com/chrispbsmolen/ca-tools/tree/main/submissions/gettings-2026-12-t3v5). Comparisons include the CLS entry in [Charles Colbourn’s tables preserved by Ulrike Grömping](https://github.com/ugroempi/CAs/blob/main/ColbournTables.md), [Jack Yuan](https://github.com/chrispbsmolen/ca-tools/pull/293) and the sources documented in the [novelty review](panel/novelty.md).
