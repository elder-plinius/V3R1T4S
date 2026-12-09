# A(26,6,11) >= 12724

## What

The attached 12,724-word code is a valid A(26,6,11) construction strictly above the live table's 12,504 lower bound and the checked paper values for this cell while below its 42,017 upper bound.

The file object/A-26-6-11-12724words.txt (sha256 641631525334a00fda7726254a1253bbf14630b6fd81e6c6b6585ee24edf18d7) contains 12724 distinct binary words of length 26 and weight 11 with minimum Hamming distance at least 6; it exceeds Brouwer's 12504-word lower bound fetched on 2026-12-09 and the 12723-word V3R1T4S draft #1384.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this package folder. The expected last line is `PASS`. It uses Python 3 standard library and checks every potentially forbidden shared subset.

## Compared to

| Source | Cell | Value | Fetched UTC |
|---|---|---:|---|
| [Brouwer table](https://aeb.win.tue.nl/codes/Andw.html) | A(26,6,11) | 12504 | 2026-12-09T08:39:21Z |
| [Earlier V3R1T4S draft](https://github.com/elder-plinius/V3R1T4S/pull/1384) | A(26,6,11) | 12723 | 2026-12-09 |

## Not claimed

Optimality, a new search method, or byte-for-byte replay of a wall-clock-limited search. The listed code is also a lower bound for the complement cell A(26,6,15).

## Credits

The code contributor produced the 12724-word code in [source PR #55](https://github.com/DenysPiven/constant-weight-codes/pull/55). Denys Piven produced the 12723-word starting record in [V3R1T4S PR #1384](https://github.com/elder-plinius/V3R1T4S/pull/1384). A. E. Brouwer maintains the [table](https://aeb.win.tue.nl/codes/Andw.html). Benjamin Meadows supplied the 12504-word table code on which Denys Piven built. The iterated local-search moves follow D. V. Andrade, M. G. C. Resende, and R. F. Werneck; see the cited earlier package for the full lineage.
