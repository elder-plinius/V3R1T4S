# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 5f115443435946756e5d1df040537dd5e9234dea790d45537d93e58e642b628a
words: 2177, distinct: 2177
pairs: 2368576, distance histogram: {8: 235692, 10: 225980, 12: 801860, 14: 624633, 16: 360314, 18: 110814, 20: 9283}
route 1 minimum distance: 8
route 2: 261240 subsets of size 7, 0 clashes
OK: A(28,8,10) >= 2177
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-28-8-10-2177words.txt 28 8 10 --lo=2175 --hi=7016`.

To compare with the start code: https://github.com/elder-plinius/V3R1T4S/pull/1346 (word format there: see the source).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 28 8 10 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
