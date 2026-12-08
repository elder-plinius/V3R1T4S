# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 ef919dfaa8d85c3fa0b22c2470f963f786440ceee53fb82f0d1d1b8e6131254e
words: 12723, distinct: 12723
pairs: 80931003, distance histogram: {6: 984595, 8: 4576009, 10: 14679142, 12: 24414836, 14: 21980740, 16: 11127661, 18: 2809235, 20: 345135, 22: 13650}
route 1 minimum distance: 6
route 2: 699765 subsets of size 9, 0 clashes
OK: A(26,6,11) >= 12723
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-26-6-11-12723words.txt 26 6 11 --lo=12548 --hi=42017`.

To compare with the start code: https://github.com/DenysPiven/constant-weight-codes/blob/aa65193/codes/d6/a26.6.11.12548.txt (word format there: see the source).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 26 6 11 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
