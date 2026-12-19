# A(26,6,12) ≥ 15,132

## What

The explicit code in `object/code.txt` establishes A(26,6,12) ≥ 15,132, improving the checked Brouwer lower bound of 15,128.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory. It checks all words and every unordered pair of codewords and prints `PASS`. The archived six-hour search is optional; the witness check is deterministic.

## Compared to

Brouwer’s table currently lists 15,128 ≤ A(26,6,12) ≤ 50,169. The table was fetched from https://aeb.win.tue.nl/codes/Andw.html at 2026-12-19T22:33:14Z (HTTP 200). The separate open V3R1T4S claim PR #1495 is for 15,131; this witness is larger. See [the table receipt](the-record-we-beat/RECORD.md) and the panel reviews.

## Not claimed

This package establishes a lower bound for this cell. It does not establish the exact maximum.

## Credits

The search builds on [Denys Piven’s constant-weight-codes project](https://github.com/DenysPiven/constant-weight-codes). Its starting code is the 15,131-word witness in [V3R1T4S PR #1495](https://github.com/elder-plinius/V3R1T4S/pull/1495), seeded from the lineage of the 15,128-word code credited to Basma Smart with Claude. Brouwer’s table is the comparator.
