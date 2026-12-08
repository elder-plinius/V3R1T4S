# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 0d82438e418ad204a206d29cf495f9e85e47d8aa924cbc9f055c694bf0f5794d
words: 8389, distinct: 8389
pairs: 35183466, distance histogram: {4: 516072, 6: 3200832, 8: 9933839, 10: 12962371, 12: 7241907, 14: 1328445}
route 1 minimum distance: 4
route 2: 58723 subsets of size 6, 0 clashes
OK: A(22,4,7) >= 8389
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-22-4-7-8389words.txt 22 4 7 --lo=8356 --hi=10032`.

To compare with the start code: https://github.com/elder-plinius/V3R1T4S/pull/1355 (word format there: see the source).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 22 4 7 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
