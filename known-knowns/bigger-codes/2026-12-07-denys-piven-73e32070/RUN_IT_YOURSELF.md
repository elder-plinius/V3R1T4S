# Run it yourself

From this folder, in a fresh shell (Python 3.8 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (about 10 seconds on a laptop; the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 73e320703328c24c5874fcf83349fc2b36fd7dad8ac17f5c64dafbf2f9315cb7
words: 12544, distinct: 12544
pairs: 78669696, distance histogram: {6: 963134, 8: 4467473, ...}
route 1 minimum distance: 6
route 2: 689920 subsets of size 9, 0 clashes
OK: A(26,6,11) >= 12544
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 verify-it-yourself/check_cw.py object/A-26-6-11-12544words.txt 26 6 11 --lo=12504 --hi=42017`.

To compare with the start code: download https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H (hex, bit i =
coordinate i) and convert each word to a 26-character string with character i = bit i.

To rerun the search (not byte for byte, see how-we-built-it/COMMANDS.md): build `cwc` and `mis2` from
how-we-built-it/, put the 12504 start words plus 001F003F into start.txt as hex, and run
`python3 rr.py 26 6 11 start.txt best.txt 2 100000 work 0.1 10` for about an hour, then continue from its best
code with `python3 rr.py 26 6 11 best.txt best2.txt 13 100000 work2 0.15 15`. `rr.py` expects `cwc` and `mis2`
in its own folder.
