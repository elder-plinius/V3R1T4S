# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T08:51:14Z on an Apple M4 Pro laptop, Python 3.12.0, 11 seconds.

```
sha256 018cf83217b6230fe357d1aa8f1b3f46afb7978dd9d8c781df4a680d3f71540f
words: 75726, distinct: 75726
pairs: 2867175675 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 19688760 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 378630 subsets of size 4, 0 clashes
OK: A(57,4,5) >= 75726
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
