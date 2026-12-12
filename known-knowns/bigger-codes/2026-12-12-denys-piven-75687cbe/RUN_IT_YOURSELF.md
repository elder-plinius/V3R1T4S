# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 75687cbe0742ca9504dfee174f12466d989526239f9fcde829d5c6536ae2f3fd
words: 736, distinct: 736
pairs: 270480, distance histogram: {6: 35486, 8: 106396, 10: 128598}
route 1 minimum distance: 6
route 2: 7360 subsets of size 3, 0 clashes
OK: A(38,6,5) >= 736
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-38-6-5-736words.txt 38 6 5 --lo=714 --hi=842`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a37.6.5.676H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 38 6 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
