# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-11T09:28:03Z on an Apple M4 Pro laptop, Python 3.12.0, 185 seconds.

```
sha256 2039e7548cd9109704f3a888d805b56fea9f629b9c8396e751cd9bd1b6b19007
words: 80989, distinct: 80989
pairs: 3279568566 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 21462085 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 404945 subsets of size 4, 0 clashes
OK: A(58,4,5) >= 80989
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
