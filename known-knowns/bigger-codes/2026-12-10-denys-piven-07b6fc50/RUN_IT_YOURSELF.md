# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 07b6fc50f5b0c4ddcf57488b6fd09fb8787bac85874fbd0c9264500ead3a7e1f
words: 70248, distinct: 70248
pairs: 2467355628 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 17913240 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 351240 subsets of size 4, 0 clashes
OK: A(56,4,5) >= 70248
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-56-4-5-70248words.txt 56 4 5 --lo=70242 --hi=72072`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a56.4.5.70242H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 56 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
