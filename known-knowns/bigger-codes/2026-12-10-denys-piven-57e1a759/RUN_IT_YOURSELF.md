# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 57e1a759a242f5c53d9ec050dcbd0def4bd78ed043ddc0883dc58756d67dc3ea
words: 775, distinct: 775
pairs: 299925, distance histogram: {8: 44296, 10: 78363, 12: 124415, 14: 52851}
route 1 minimum distance: 8
route 2: 27125 subsets of size 4, 0 clashes
OK: A(36,8,7) >= 775
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-36-8-7-775words.txt 36 8 7 --lo=768 --hi=1620`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d8/a36.8.7.768H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 36 8 7 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
