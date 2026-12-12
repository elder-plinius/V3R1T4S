# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 9bdf29dacdd50392b4c7f478d9b40cc7aee9fe6508443c263dd153700584f5a1
words: 12727, distinct: 12727
pairs: 80981901, distance histogram: {6: 984553, 8: 4579826, 10: 14687283, 12: 24430752, 14: 21994062, 16: 11135360, 18: 2811114, 20: 345286, 22: 13665}
route 1 minimum distance: 6
route 2: 699985 subsets of size 9, 0 clashes
OK: A(26,6,11) >= 12727
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-26-6-11-12727words.txt 26 6 11 --lo=12724 --hi=42017`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 26 6 11 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
