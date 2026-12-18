# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T08:51:03Z on an Apple M4 Pro laptop, Python 3.12.0, 10 seconds.

```
sha256 07b6fc50f5b0c4ddcf57488b6fd09fb8787bac85874fbd0c9264500ead3a7e1f
words: 70248, distinct: 70248
pairs: 2467355628 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 17913240 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 351240 subsets of size 4, 0 clashes
OK: A(56,4,5) >= 70248
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
