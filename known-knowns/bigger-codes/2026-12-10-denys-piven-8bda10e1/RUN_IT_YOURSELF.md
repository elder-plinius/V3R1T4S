# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 8bda10e1d8c3b9e757648fdab8ca7b945a16a5e0e1248fc8acd53074e5d08065
words: 12713, distinct: 12713
pairs: 80803828, distance histogram: {6: 1368993, 8: 9624793, 10: 32759367, 12: 37050675}
route 1 minimum distance: 6
route 2: 190695 subsets of size 4, 0 clashes
OK: A(52,6,6) >= 12713
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-52-6-6-12713words.txt 52 6 6 --lo=12712 --hi=17680`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a52.6.6.12712H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 52 6 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
