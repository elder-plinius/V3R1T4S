# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 28fc8df7b8964d083b1c20d5daf4905e709c38999d1e66059ab5ed192f528880
words: 7951, distinct: 7951
pairs: 31605225, distance histogram: {4: 509484, 6: 3398118, 8: 10417680, 10: 12425809, 12: 4854134}
route 1 minimum distance: 4
route 2: 47706 subsets of size 5, 0 clashes
OK: A(25,4,6) >= 7951
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-25-4-6-7951words.txt 25 4 6 --lo=7891 --hi=8379`.

To compare with the start code: https://github.com/elder-plinius/V3R1T4S/pull/1348 (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 25 4 6 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
