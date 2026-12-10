# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 bcc65d37103ba87d834f6ef818435dffb9a298eccbfafd751fc37c6fd4738454
words: 17504, distinct: 17504
pairs: 153186256, distance histogram: {4: 1466291, 6: 15167159, 8: 60990739, 10: 75562067}
route 1 minimum distance: 4
route 2: 87520 subsets of size 4, 0 clashes
OK: A(40,4,5) >= 17504
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-40-4-5-17504words.txt 40 4 5 --lo=17495 --hi=17784`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17495H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 40 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
