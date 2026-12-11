# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 50a0e7e2ceb005bea1b7a42ac7c919d152a25a11f447adef51f10ad40f7221b2
words: 75729, distinct: 75729
pairs: 2867402856 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 19689540 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 378645 subsets of size 4, 0 clashes
OK: A(57,4,5) >= 75729
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-57-4-5-75729words.txt 57 4 5 --lo=75727 --hi=79002`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a57.4.5.75727H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 57 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
