# Run it yourself

From this folder, in a fresh shell (Python 3.10 or later, standard library only; `PYTHON=...` picks another
interpreter):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (the real run is in verify-it-yourself/RECEIPTS.md):

```
sha256 cc06835f24bcaa77dcf1ae0f404550f7287cb1a6eae31e76d8fb5ffcd2bf7396
words: 8271, distinct: 8271
pairs: 34200585, distance histogram: {8: 1002991, 10: 3510277, 12: 10628137, 14: 12826094, 16: 6233086}
route 1 minimum distance: 8
route 2: 463176 subsets of size 5, 0 clashes
OK: A(45,8,8) >= 8271
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```

The checker alone: `python3 -B verify-it-yourself/check_cw.py object/A-45-8-8-8271words.txt 45 8 8 --lo=8258 --hi=21285`.

To compare with the start code: https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H (word format there: a line `$BASE=16`, then one hex word per line, bit i = coordinate i).

To rebuild the object: `curl -s -o start.txt https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H` and then
`python3 how-we-built-it/shorten.py start.txt 46 out.txt`; out.txt has the sha256 above.
