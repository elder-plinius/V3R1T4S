# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 f1496fa5622f2a66f155627ad0309ef795573dcec3de86e9dacc6d9c2d058389
words: 11865, distinct: 11865
pairs: 70383180, distance histogram: {6: 1259779, 8: 8635511, 10: 28752548, 12: 31735342}
route 1 minimum distance: 6
route 2: 177975 subsets of size 4, 0 clashes
OK: A(51,6,6) >= 11865
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-51-6-6-11865words.txt 51 6 6 --lo=11864 --hi=16660`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a51.6.6.11864H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 51 6 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
