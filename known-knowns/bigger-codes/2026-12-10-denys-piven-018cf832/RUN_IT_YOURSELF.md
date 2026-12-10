# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 018cf83217b6230fe357d1aa8f1b3f46afb7978dd9d8c781df4a680d3f71540f
words: 75726, distinct: 75726
pairs: 2867175675 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 19688760 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 378630 subsets of size 4, 0 clashes
OK: A(57,4,5) >= 75726
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-57-4-5-75726words.txt 57 4 5 --lo=75700 --hi=79002`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a57.4.5.75700H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 57 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
