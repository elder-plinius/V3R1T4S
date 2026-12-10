# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 0de2938f95fc4099f83c771b7ef78963af5df1f7877f27cb01fd68264ae5d9af
words: 165, distinct: 165
pairs: 13530, distance histogram: {8: 5526, 10: 4304, 12: 3700}
route 1 minimum distance: 8
route 2: 3300 subsets of size 3, 0 clashes
OK: A(31,8,6) >= 165
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-31-8-6-165words.txt 31 8 6 --lo=161 --hi=217`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d8/a31.8.6.161 (word format there: one word per line as 31 characters 0/1, character i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 31 8 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
