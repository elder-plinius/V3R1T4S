# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 e05977513ebac010b667d7ff7efb9639c74a1cc69df1c648123edd0c13183a1e
words: 6360, distinct: 6360
pairs: 20221620, distance histogram: {6: 624046, 8: 2211668, 10: 6071229, 12: 6853716, 14: 3755920, 16: 705041}
route 1 minimum distance: 6
route 2: 178080 subsets of size 6, 0 clashes
OK: A(28,6,8) >= 6360
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-28-6-8-6360words.txt 28 6 8 --lo=6359 --hi=12285`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a28.6.8.6359H (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 28 6 8 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
