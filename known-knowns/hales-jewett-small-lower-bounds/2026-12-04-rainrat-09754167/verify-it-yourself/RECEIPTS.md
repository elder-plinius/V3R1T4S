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

Real output on the published baseline (downloaded from
`https://raw.githubusercontent.com/ysmouhib/hj-certificates/main/certificates/gallai_013_window93.txt`, sha256 `c591ca040598fd5ec2d2a586acf563de3cbb87989bcade620e3c561ef9f6d23e`):

```
$ python3 verify-it-yourself/check_gallai.py baseline_window93.txt 93
window: 93
homothets checked: 1395
monochromatic homothets: 0
PASS
```
