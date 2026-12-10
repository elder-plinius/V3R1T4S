# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 37f64349a14cff723a12d0b97c808898b61c9b9ca7f7b5f3d3506c5826a10c23
words: 10135, distinct: 10135
pairs: 51354045, distance histogram: {6: 1036182, 8: 6698852, 10: 21298788, 12: 22320223}
route 1 minimum distance: 6
route 2: 152025 subsets of size 4, 0 clashes
OK: A(49,6,6) >= 10135
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-49-6-6-10135words.txt 49 6 6 --lo=10134 --hi=13793`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a49.6.6.10134H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 49 6 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
