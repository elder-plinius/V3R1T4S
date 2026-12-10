# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T21:47:19Z on an Apple M4 Pro laptop, Python 3.12.0, 142 seconds.

```
sha256 50a0e7e2ceb005bea1b7a42ac7c919d152a25a11f447adef51f10ad40f7221b2
words: 75729, distinct: 75729
pairs: 2867402856 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 19689540 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 378645 subsets of size 4, 0 clashes
OK: A(57,4,5) >= 75729
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
