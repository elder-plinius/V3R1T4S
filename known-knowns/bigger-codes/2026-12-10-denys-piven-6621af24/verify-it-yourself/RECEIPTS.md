# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T21:51:01Z on an Apple M4 Pro laptop, Python 3.12.0, 218 seconds.

```
sha256 6621af24065c148922f710159e26a1feae2591fb1d3290fd732c98b564913979
words: 115339, distinct: 115339
pairs: 6651484791 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 33448310 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 576695 subsets of size 4, 0 clashes
OK: A(63,4,5) >= 115339
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
