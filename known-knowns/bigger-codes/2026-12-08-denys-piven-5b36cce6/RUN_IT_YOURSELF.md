# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 5b36cce649025edccf70fad43396e52586be59acc39477450b428712abe760b5
words: 3604, distinct: 3604
pairs: 6492606, distance histogram: {6: 270501, 8: 861819, 10: 2100070, 12: 2094196, 14: 1002545, 16: 163475}
route 1 minimum distance: 6
route 2: 100912 subsets of size 6, 0 clashes
OK: A(26,6,8) >= 3604
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-26-6-8-3604words.txt 26 6 8 --lo=3603 --hi=7891`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a26.6.8.3603H (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 26 6 8 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
