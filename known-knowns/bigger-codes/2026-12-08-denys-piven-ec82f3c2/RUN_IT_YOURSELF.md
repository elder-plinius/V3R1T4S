# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 ec82f3c26c0d975b3d74bd3691f2923ce672f22be224a5ea7f5f895509088191
words: 16378, distinct: 16378
pairs: 134111253, distance histogram: {6: 1275153, 8: 6550509, 10: 21353663, 12: 38402855, 14: 37716071, 16: 21116645, 18: 6603558, 20: 1014699, 22: 75151, 24: 2774, 26: 175}
route 1 minimum distance: 6
route 2: 1277484 subsets of size 11, 0 clashes
OK: A(26,6,13) >= 16378
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-26-6-13-16378words.txt 26 6 13 --lo=16254 --hi=61174`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a26.6.13.16254H (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 26 6 13 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
