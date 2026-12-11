# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T08:50:53Z on an Apple M4 Pro laptop, Python 3.12.0, 9 seconds.

```
sha256 32d12f7d3eee7b0aa3aeb4082ae2ac7e6f1e654527897ddb7cc183b82dd26be0
words: 66598, distinct: 66598
pairs: 2217613503 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 16649500 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 332990 subsets of size 4, 0 clashes
OK: A(55,4,5) >= 66598
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
