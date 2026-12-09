# A(25,4,6) >= 7954

## What

The attached 7,954-word code is a valid A(25,4,6) construction strictly above the live table's 7,800 lower bound and the checked paper values for this cell.

The file object/A-25-4-6-7954words.txt (sha256 14236bae699d4ee3dc860f9a96cdfe54b3e439aad054360d849486e91efb32ef) contains 7954 distinct binary words of length 25 and weight 6 with minimum Hamming distance at least 4; it exceeds Brouwer's 7800-word lower bound fetched on 2026-12-09 and the 7951-word V3R1T4S draft #1375.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this package folder. The expected last line is `PASS`. It uses Python 3 standard library and checks every potentially forbidden shared subset.

## Compared to

| Source | Cell | Value | Fetched UTC |
|---|---|---:|---|
| [Brouwer table](https://aeb.win.tue.nl/codes/Andw.html) | A(25,4,6) | 7800 | 2026-12-09T08:39:21Z |
| [Earlier V3R1T4S draft](https://github.com/elder-plinius/V3R1T4S/pull/1375) | A(25,4,6) | 7951 | 2026-12-09 |

## Not claimed

Optimality, a new search method, or byte-for-byte replay of a wall-clock-limited search. The listed code is also a lower bound for the complement cell A(25,4,19).

## Credits

The code contributor produced the 7954-word code in [source PR #4](https://github.com/DenysPiven/constant-weight-codes/pull/4). Denys Piven produced the 7951-word starting record in [V3R1T4S PR #1375](https://github.com/elder-plinius/V3R1T4S/pull/1375). A. E. Brouwer maintains the [table](https://aeb.win.tue.nl/codes/Andw.html). Peter Adel supplied the 7800-word table code; Benjamin Meadows supplied the 7891-word code on which Denys Piven built. The iterated local-search moves follow D. V. Andrade, M. G. C. Resende, and R. F. Werneck; see the cited earlier package for the full lineage.
