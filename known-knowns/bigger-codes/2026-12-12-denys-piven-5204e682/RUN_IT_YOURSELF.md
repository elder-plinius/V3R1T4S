# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 5204e682605e985affde046221a468768fdd2c48f928cd22a7c010cd3288ac85
words: 10138, distinct: 10138
pairs: 51384453, distance histogram: {6: 1036774, 8: 6703109, 10: 21311413, 12: 22333157}
route 1 minimum distance: 6
route 2: 152070 subsets of size 4, 0 clashes
OK: A(49,6,6) >= 10138
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-49-6-6-10138words.txt 49 6 6 --lo=10135 --hi=13793`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a49.6.6.10135H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 49 6 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
