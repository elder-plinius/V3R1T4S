# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 87ca17dd278f75b305d7715d17bd87c54c619fd768f7674119a09039265f4960
words: 17513, distinct: 17513
pairs: 153343828, distance histogram: {4: 1467264, 6: 15181659, 8: 61054338, 10: 75640567}
route 1 minimum distance: 4
route 2: 87565 subsets of size 4, 0 clashes
OK: A(40,4,5) >= 17513
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-40-4-5-17513words.txt 40 4 5 --lo=17504 --hi=17784`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 40 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
