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

## Published baseline (93 points)

The repository file is two `#` comment lines followed by one 93-digit string.
Convert it to the `position colour` format the checkers read, then check:

```sh
curl -sS -o gallai_013_window93.txt \
  https://raw.githubusercontent.com/ysmouhib/hj-certificates/main/certificates/gallai_013_window93.txt
python3 - <<'PY'
s = ''.join(l.strip() for l in open('gallai_013_window93.txt') if not l.startswith('#'))
with open('baseline_93.txt', 'w') as f:
    for i, ch in enumerate(s):
        f.write(f'{i} {int(ch)}\n')
PY
python3 verify-it-yourself/check_gallai.py baseline_93.txt 93
```

Verified output of the converted copy:

```
window: 93
homothets checked: 1395
monochromatic homothets: 0
PASS
```

sha256 of the repository file: `c591ca040598fd5ec2d2a586acf563de3cbb87989bcade620e3c561ef9f6d23e`.
