# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 cce44809b53495b6da652ac085d0c452db724e6533662a164abd615a80ea682f
words: 80981, distinct: 80981
pairs: 3278920690 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 21459965 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 404905 subsets of size 4, 0 clashes
OK: A(58,4,5) >= 80981
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-58-4-5-80981words.txt 58 4 5 --lo=80980 --hi=83311`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d4/a58.4.5.80980H (word format there: a line `$BASE=16`, then one hex word per line,
bit i = coordinate i).

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `hunt3` from how-we-built-it/,
write the start code as hex words (bit i = coordinate i, one per line, without the `$BASE=16` line) to start.txt,
and run `./hunt3 58 4 5 start.txt best.txt 300 1` repeatedly, each time from the last best.txt.
