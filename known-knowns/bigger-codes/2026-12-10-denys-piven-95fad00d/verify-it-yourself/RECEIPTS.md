# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T08:51:45Z on an Apple M4 Pro laptop, Python 3.12.0, 19 seconds.

```
sha256 95fad00d05dff7f8835ca74440e214564bfb234d27b554135010069d8759436a
words: 115336, distinct: 115336
pairs: 6651138780 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 33447440 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 576680 subsets of size 4, 0 clashes
OK: A(63,4,5) >= 115336
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
