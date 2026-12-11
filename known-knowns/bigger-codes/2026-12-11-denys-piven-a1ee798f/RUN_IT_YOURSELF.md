# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 a1ee798fd6a7f903b181234c2eec94b11ddca4ba785b6c4dea5fba5facdf8baf
words: 1374, distinct: 1374
pairs: 943251, distance histogram: {8: 133368, 10: 136623, 12: 410147, 14: 196706, 16: 66407}
route 1 minimum distance: 8
route 2: 76944 subsets of size 5, 0 clashes
OK: A(31,8,8) >= 1374
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-31-8-8-1374words.txt 31 8 8 --lo=1366 --hi=2638`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d8/a31.8.8.1366H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 31 8 8 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
