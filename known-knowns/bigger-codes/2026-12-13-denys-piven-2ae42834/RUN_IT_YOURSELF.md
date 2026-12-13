# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 2ae428343067e2a9802f963a32bf14de30167998b6bcaa4fc48a43d41508b262
words: 377, distinct: 377
pairs: 70876, distance histogram: {6: 13597, 8: 29193, 10: 28086}
route 1 minimum distance: 6
route 2: 3770 subsets of size 3, 0 clashes
OK: A(31,6,5) >= 377
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-31-6-5-377words.txt 31 6 5 --lo=372 --hi=415`.

To compare with the seed: how-we-built-it/seed-A-32-6-5-404words.txt (hex words, bit i = coordinate i). Keep its words with
a zero in coordinate 31 (the coordinate with the fewest ones) and delete that coordinate: 357 words, 294 of which are in the
object. The table's code for this cell, https://aeb.win.tue.nl/codes/cwc/d6/i31.5 (a line `$EXEC cycle`, then 12 base words as
0/1 rows, character i = coordinate i; the code is all their cyclic shifts, 372 words), shares no word with the object.

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/, write the 357
shortened words as hex words (bit i = coordinate i, one per line) to start.txt, and run `./hunt3 31 6 5 start.txt best.txt 300 1`
repeatedly, each time from the last best.txt.
