# A(27,6,9) >= 8326

## What

The attached 8,326-word code is a valid A(27,6,9) construction strictly above the live table's 8,325 lower bound and the checked paper values for this cell while below its 23,673 upper bound.

The file `object/A-27-6-9-8326words.txt` has SHA-256 `8e827c7d9deafb0c9e90e5227ca654a0a2c5373c3d803a858a1d9a8a96631b5e`. It is byte-identical to the output preserved in the contributor's public search-source branch and to the code in source PR #64.

## Check it yourself

From this directory run `sh verify-it-yourself/run_checks.sh`. Its last line should be `PASS`. The Python standard-library checker validates the words and every potentially forbidden shared seven-subset in seconds.

## Compared to

| Source | Cell | Value | Fetched UTC |
|---|---|---:|---|
| [Brouwer table](https://aeb.win.tue.nl/codes/Andw.html) | A(27,6,9) | 8325 | 2026-12-09T10:41:07Z |
| [Existing V3R1T4S record](https://github.com/elder-plinius/V3R1T4S/blob/main/known-knowns/bigger-codes/README.md) | A(27,6,9) | 8325 | 2026-12-09 |

## Not claimed

Optimality or a deterministic replay of the time-limited search. Bitwise complement gives a code of the same size for A(27,6,18).

## Credits

The contributor published this code in [source PR #64](https://github.com/DenysPiven/constant-weight-codes/pull/64) and the search code and logs on the contributor fork's `improvement-search-sources` branch. The search started from the 8,325-word code in V3R1T4S, which improved Daniel Gangl's 8,324-word code. A. E. Brouwer maintains the [record table](https://aeb.win.tue.nl/codes/Andw.html).
