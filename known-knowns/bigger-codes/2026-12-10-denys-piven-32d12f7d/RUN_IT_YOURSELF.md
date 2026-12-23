# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 32d12f7d3eee7b0aa3aeb4082ae2ac7e6f1e654527897ddb7cc183b82dd26be0
words: 66598, distinct: 66598
pairs: 2217613503 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 16649500 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 332990 subsets of size 4, 0 clashes
OK: A(55,4,5) >= 66598
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-55-4-5-66598words.txt 55 4 5 --lo=66596 --hi=68013`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a55.4.5.66596H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 55 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
