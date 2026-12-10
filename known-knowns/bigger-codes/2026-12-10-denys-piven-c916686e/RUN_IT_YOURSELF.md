# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 c916686efdab93d29c8eabe44cf7e619f7521483200bea4f4ddc8196604e8854
words: 10136, distinct: 10136
pairs: 51364180, distance histogram: {6: 1036294, 8: 6700424, 10: 21302736, 12: 22324726}
route 1 minimum distance: 6
route 2: 152040 subsets of size 4, 0 clashes
OK: A(49,6,6) >= 10136
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-49-6-6-10136words.txt 49 6 6 --lo=10135 --hi=13793`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a49.6.6.10135H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 49 6 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
