# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-11T21:12:35Z on an Apple M4 Pro laptop, Python 3.12.0, 31 seconds.

```
sha256 5cc97ceb2427fa854f76a4bc1e0cf41a5c48e0e9d3fbff6239700edaf052bf8a
words: 47797, distinct: 47797
pairs: 1142252706 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 10993310 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 238985 subsets of size 4, 0 clashes
OK: A(51,4,5) >= 47797
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
