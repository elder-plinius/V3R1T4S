# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 6868484dec9699d15110d60714390636e3d7d5d1ad04ffa1c4f4f1f07aa29006
words: 19583, distinct: 19583
pairs: 191737153, distance histogram: {4: 1706169, 6: 18194753, 8: 75418428, 10: 96417803}
route 1 minimum distance: 4
route 2: 97915 subsets of size 4, 0 clashes
OK: A(41,4,5) >= 19583
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-41-4-5-19583words.txt 41 4 5 --lo=19258 --hi=20254`.

To compare with the start code: https://raw.githubusercontent.com/DenysPiven/constant-weight-codes/main/codes/d4/a40.4.5.17513.txt (word format there: one hex word per line, with no `$BASE=16` line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line) to start.txt,
and run `./hunt3 41 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
