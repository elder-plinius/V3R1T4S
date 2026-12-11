# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 bc33a7d77935616048484b9f077fdb3bae2710975e8c9f6c7dc9eee92c840c77
words: 19570, distinct: 19570
pairs: 191482665, distance histogram: {4: 1704155, 6: 18171751, 8: 75318681, 10: 96288078}
route 1 minimum distance: 4
route 2: 97850 subsets of size 4, 0 clashes
OK: A(41,4,5) >= 19570
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-41-4-5-19570words.txt 41 4 5 --lo=19258 --hi=20254`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 41 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
