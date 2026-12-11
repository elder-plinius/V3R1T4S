# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 a0c5fa6db1b9e16876fec3dc03b7ecbf6a532c93f38daaa7b0a14f4cbf615e05
words: 1321, distinct: 1321
pairs: 871860, distance histogram: {6: 78635, 8: 218572, 10: 382102, 12: 192551}
route 1 minimum distance: 6
route 2: 19815 subsets of size 4, 0 clashes
OK: A(30,6,6) >= 1321
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-30-6-6-1321words.txt 30 6 6 --lo=1319 --hi=1820`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a30.6.6.1319H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 30 6 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
