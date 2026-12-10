# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T08:51:26Z on an Apple M4 Pro laptop, Python 3.12.0, 12 seconds.

```
sha256 cce44809b53495b6da652ac085d0c452db724e6533662a164abd615a80ea682f
words: 80981, distinct: 80981
pairs: 3278920690 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 21459965 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 404905 subsets of size 4, 0 clashes
OK: A(58,4,5) >= 80981
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
