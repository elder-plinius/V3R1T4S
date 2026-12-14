# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 00948243a8eb93be79a56ae5cc6af8f705b898e3b3bc6670d21ff63c0e29c588
words: 8761, distinct: 8761
pairs: 38373180, distance histogram: {6: 660117, 8: 2669715, 10: 8016943, 12: 12042751, 14: 9598855, 16: 4357068, 18: 923992, 20: 100730, 22: 3009}
route 1 minimum distance: 6
route 2: 481855 subsets of size 9, 0 clashes
OK: A(25,6,11) >= 8761
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-25-6-11-8761words.txt 25 6 11 --lo=8734 --hi=24630`.

To compare with the start code: https://github.com/elder-plinius/V3R1T4S/pull/567 (word format there: see the source).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 25 6 11 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
