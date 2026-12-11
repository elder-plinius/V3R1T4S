# A(24,4,5) >= 1932

## What

The attached 1,932-word code is a valid A(24,4,5) construction strictly above the live table's 1,926 lower bound and the checked paper values for this cell.

The file object/A-24-4-5-1932words.txt (sha256 83efec37b04324d4cf091f8a6732bbe139aef92a2bcd7ec929e92cde93f4aed2) contains 1932 distinct binary words of length 24 and weight 5 with minimum Hamming distance at least 4; it exceeds Brouwer's 1926-word lower bound fetched on 2026-12-09 and the 1930-word V3R1T4S draft #1376.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this package folder. The expected last line is `PASS`. It uses Python 3 standard library and checks every potentially forbidden shared subset.

## Compared to

| Source | Cell | Value | Fetched UTC |
|---|---|---:|---|
| [Brouwer table](https://aeb.win.tue.nl/codes/Andw.html) | A(24,4,5) | 1926 | 2026-12-09T08:39:21Z |
| [Earlier V3R1T4S draft](https://github.com/elder-plinius/V3R1T4S/pull/1376) | A(24,4,5) | 1930 | 2026-12-09 |

## Not claimed

Optimality, a new search method, or byte-for-byte replay of a wall-clock-limited search. The listed code is also a lower bound for the complement cell A(24,4,19).

## Credits

The code contributor produced the 1932-word code in [source PR #17](https://github.com/DenysPiven/constant-weight-codes/pull/17). Denys Piven produced the 1930-word starting record in [V3R1T4S PR #1376](https://github.com/elder-plinius/V3R1T4S/pull/1376). A. E. Brouwer maintains the [table](https://aeb.win.tue.nl/codes/Andw.html). Benjamin Meadows supplied the 1926-word table code and the 1928-word V3R1T4S draft on which Denys Piven built. The iterated local-search moves follow D. V. Andrade, M. G. C. Resende, and R. F. Werneck; see the cited earlier package for the full lineage.
