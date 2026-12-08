# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 5784db16e61ef1d1062e7be376fb43c0dfb416b1893c6029fcb6023f7e3b7d82
words: 1930, distinct: 1930
pairs: 1861485, distance histogram: {4: 83057, 6: 417041, 8: 852596, 10: 508791}
route 1 minimum distance: 4
route 2: 9650 subsets of size 4, 0 clashes
OK: A(24,4,5) >= 1930
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-24-4-5-1930words.txt 24 4 5 --lo=1928 --hi=2011`.

To compare with the start code: https://github.com/elder-plinius/V3R1T4S/pull/1357 (word format there: hex, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt` from how-we-built-it/, write
the start code as hex words (bit i = coordinate i, one per line) to start.txt, and run
`./hunt 24 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
