# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 e9cf40f929ca68bd9e8bfce9e7c7c09c0eb6c1de2881221ca9f813c208193df7
words: 5998, distinct: 5998
pairs: 17985003, distance histogram: {6: 423320, 8: 1593976, 10: 4611663, 12: 5924368, 14: 4049748, 16: 1242634, 18: 139294}
route 1 minimum distance: 6
route 2: 215928 subsets of size 7, 0 clashes
OK: A(26,6,9) >= 5998
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-26-6-9-5998words.txt 26 6 9 --lo=5997 --hi=16122`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5997H (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 26 6 9 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
