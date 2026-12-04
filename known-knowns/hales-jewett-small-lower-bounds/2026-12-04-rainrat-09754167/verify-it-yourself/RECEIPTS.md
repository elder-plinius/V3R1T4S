# Receipts

Real output of `sh verify-it-yourself/run_checks.sh` from the package folder:

```
window: 98
homothets checked: 1552
monochromatic homothets: 0
PASS
```

Real output of the independent C checker:

```
$ cc -O2 -o check_gallai verify-it-yourself/check_gallai.c
$ ./check_gallai 98 object/colouring_98.txt
window: 98
homothets checked: 1552
monochromatic homothets: 0
PASS
```

Real output on the published baseline:

```
$ python3 verify-it-yourself/check_gallai.py object/paper_witness_93.txt 93
window: 93
homothets checked: 1395
monochromatic homothets: 0
PASS
```
