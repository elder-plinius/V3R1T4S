# Receipts: real output of `sh verify-it-yourself/run_checks.sh`

Run 2026-12-10T21:44:55Z on an Apple M4 Pro laptop, Python 3.12.0, 121 seconds.

```
sha256 97e1c0583a7f9d6649209de40dacf4a9b80ebdaa113835865765db6f2f1422ee
words: 80982, distinct: 80982
pairs: 3279001671 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 21460230 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 404910 subsets of size 4, 0 clashes
OK: A(58,4,5) >= 80982
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
