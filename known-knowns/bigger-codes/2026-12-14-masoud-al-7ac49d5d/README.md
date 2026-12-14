# A(26,6,12) ≥ 15,131

## What

The explicit code in code.txt establishes A(26,6,12) ≥ 15131, improving the checked Brouwer lower bound of 15128.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` here. It checks every pair and finishes with `PASS`.
Allow roughly a minute on a laptop. The six-hour search is optional.

## Compared to

Brouwer's live lower bound for A(26,6,12) was **15,128** at 2026-12-14T13:08:51Z.
The local search started from **15,129** words. See the [table receipt](the-record-we-beat/RECORD.md)
and [novelty review](panel/novelty.md).

## Not claimed

This package establishes a lower bound for this cell. The exact maximum remains open.

## Credits

Masoud ([masoud-al](https://github.com/masoud-al)) ran the search and obtained the witness.
The search builds on [Denys Piven's constant-weight-codes project](https://github.com/DenysPiven/constant-weight-codes).
The search was seeded from the lineage of the 15,128-word code credited to Basma Smart with Claude.
[Brouwer's tables](https://aeb.win.tue.nl/codes/Andw.html) list the previous bound and attribution.
[Previous certificate](https://aeb.win.tue.nl/codes/cwc/d6/a26.6.12.15128H)
