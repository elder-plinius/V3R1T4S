# Receipts

## run_checks.sh

Run 2026-12-27T18:33:32Z, macOS arm64 (Darwin), Python 3.15.3, from the package folder: `sh verify-it-yourself/run_checks.sh`. Wall time 0.90 s (`time -p`: real 0.90, user 0.86, sys 0.02).

```
== exact check of the code against the table cell
file sha256 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d
n = 19, d = 4, w = 7, words read: 3327
pairs checked: 5532801 (all of them)
distance distribution: 4:180894 6:803141 8:1945302 10:1797727 12:719405 14:86332
minimum distance: 4
table lower bound 3317, upper bound 3876, size 3327: margin over the lower bound 10
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 5, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The table shows no upper bound for the cell; 3876 is the recursive Johnson bound (A(n,4,w) <= floor(n/w * A(n-1,4,w-1)), A(n,4,2) = floor(n/2)).

## A second, separate check

Run 2026-12-27T18:33:42Z, a separate program (not in this package) that tests the equivalent condition for constant weight w and even d: no two words share a (w - d/2 + 1)-subset, here a 6-subset, of their supports.

```
A-19-4-7-3327words.txt words 3327 distinct 3327 len {19} wt {7} shared 0
```
