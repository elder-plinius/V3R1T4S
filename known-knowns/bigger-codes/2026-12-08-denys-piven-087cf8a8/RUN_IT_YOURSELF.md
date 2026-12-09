# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 087cf8a86d1206e9c08255a00f630bf8b04d80b32b38c683b31036517d2f0471
words: 3650, distinct: 3650
pairs: 6659425, distance histogram: {6: 248023, 8: 769975, 10: 1844259, 12: 2131527, 14: 1198256, 16: 415273, 18: 49555, 20: 1784, 22: 773}
route 1 minimum distance: 6
route 2: 200750 subsets of size 9, 0 clashes
OK: A(23,6,11) >= 3650
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-23-6-11-3650words.txt 23 6 11 --lo=3649 --hi=7953`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3649H (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 23 6 11 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
