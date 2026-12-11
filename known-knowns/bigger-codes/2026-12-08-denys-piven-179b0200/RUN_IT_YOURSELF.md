# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 179b02003738081c3d694f706ad3ca1ca7b34708e640bfd4cec2f98d46e1b34a
words: 15995, distinct: 15995
pairs: 127912015, distance histogram: {4: 1288227, 6: 10308001, 8: 37370511, 10: 53602818, 12: 25342458}
route 1 minimum distance: 4
route 2: 95970 subsets of size 5, 0 clashes
OK: A(28,4,6) >= 15995
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-28-4-6-15995words.txt 28 4 6 --lo=15985 --hi=16380`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a28.4.6.15985H (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 28 4 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
