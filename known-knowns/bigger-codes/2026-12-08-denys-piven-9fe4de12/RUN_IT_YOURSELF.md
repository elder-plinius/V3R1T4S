# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 9fe4de126ae77e507a643ede45775001e12e3cb53c6747a9420549fe2c50ad39
words: 16572, distinct: 16572
pairs: 137307306, distance histogram: {4: 1262397, 6: 8455942, 8: 30467219, 10: 47844883, 12: 36222562, 14: 11758323, 16: 1295980}
route 1 minimum distance: 4
route 2: 132576 subsets of size 7, 0 clashes
OK: A(22,4,8) >= 16572
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-22-4-8-16572words.txt 22 4 8 --lo=16545 --hi=20674`.

To compare with the start code: https://github.com/elder-plinius/V3R1T4S/pull/1356 (word format there: see the source).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 22 4 8 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
