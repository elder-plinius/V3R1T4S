# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 9dd33b28f1346c7eb8b625f3600f63cb004fc43f0e4e8cfe1a52f7a223aeb033
words: 9915, distinct: 9915
pairs: 49148655, distance histogram: {6: 712042, 8: 3281831, 10: 9510595, 12: 15188576, 14: 12768298, 16: 5982728, 18: 1528276, 20: 163347, 22: 12893, 24: 69}
route 1 minimum distance: 6
route 2: 654390 subsets of size 10, 0 clashes
OK: A(25,6,12) >= 9915
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-25-6-12-9915words.txt 25 6 12 --lo=9910 --hi=30587`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a25.6.12.9910H (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 25 6 12 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
