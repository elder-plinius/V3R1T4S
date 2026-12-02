# Receipts

Real output of the checks, run on 2026-12-01 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: 5x34_lfrg.txt sha256: a86cf4608e18eb4a571a02b7e8099cadb36b6f3b8b7cd80e066ad38b1e0696a1
min significant digits per coordinate (as written): 18
max | ||phi_j|| - 1 | in file: 2.570e-16
mu (from the decimal strings, 30 digits shown): 0.496952538630254973637829401383
worst pair (0-based): (2, 23) ; pairs within 1e-8 of mu: 249
table value: 0.49721217 ; table - mu = 2.596314e-4 ; required >= 1e-8
best public file: 0.4969618284249980 ; best - mu = 9.289795e-6 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Published files for this cell, for comparison

Each was downloaded fresh from the URL given and checked with
`python3 verify-it-yourself/check_submission.py --file <downloaded copy> --d 5 --n 34 --table 0.49721217 --lb 0.46732302 --no-digits-check`
(a PASS or FAIL there only says whether that file beats the table row by 1e-8).

### `5x34_lpcl.txt` (lpcl, loopstudioapp/science, tag v1.0 (2026-11-28))

<https://raw.githubusercontent.com/loopstudioapp/science/a9b986c5/results/004-complex-line-packings/packings/5x34_lpcl.txt>

```text
file: 5x34_lpcl.txt sha256: f2f5fa0cfea655fb18fc086c7657482750b5966f25228b5a4d8a258a16f0b5b5
min significant digits per coordinate (as written): 14
max | ||phi_j|| - 1 | in file: 1.640e-16
mu (from the decimal strings, 30 digits shown): 0.496961828424998091493493105887
worst pair (0-based): (13, 16) ; pairs within 1e-8 of mu: 249
table value: 0.49721217 ; table - mu = 2.503416e-4 ; required >= 1e-8
PASS
```

### `5x34_owhs.txt` (owhs, pull request #18 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/5x34_owhs.txt>

```text
file: 5x34_owhs.txt sha256: 2442069e5850fc571844744530d6f459d2a69bf8a26fddbf87e50fbd234ccd91
min significant digits per coordinate (as written): 14
max | ||phi_j|| - 1 | in file: 2.405e-16
mu (from the decimal strings, 30 digits shown): 0.496973049157273620977021482681
worst pair (0-based): (0, 29) ; pairs within 1e-8 of mu: 249
table value: 0.49721217 ; table - mu = 2.391208e-4 ; required >= 1e-8
PASS
```

### `5x34.txt` (a working file in pull request #1147 of elder-plinius/V3R1T4S, open)

<https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/e918cac1cb281c18cc1ad42e177c50ff0df96ea7/known-knowns/game-of-sloanes-complex-line-packings/2026-11-18-benjamin-meadows-b627ac48/how-we-built-it/src/prev/out/5x34.txt>

```text
file: 5x34.txt sha256: f47333f4332f24627bc2c35ddce46b78df3fcccfa5c219efc59e360c45eb11f3
min significant digits per coordinate (as written): 21
max | ||phi_j|| - 1 | in file: 1.955e-16
mu (from the decimal strings, 30 digits shown): 0.497212172295557037500953033054
worst pair (0-based): (21, 22) ; pairs within 1e-8 of mu: 249
table value: 0.49721217 ; table - mu = -2.295557e-9 ; required >= 1e-8
FAIL
```

### `5x34_jrr.txt` (jrr, the table's current file)

<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/5x34_jrr.txt>

```text
file: 5x34_jrr.txt sha256: 11e29cbef0ab3e92c955405250a60060753bc2b2e1feec0716f06a0f390b4d68
min significant digits per coordinate (as written): 0
max | ||phi_j|| - 1 | in file: 5.972e-16
mu (from the decimal strings, 30 digits shown): 0.497212172305934548024171266310
worst pair (0-based): (26, 32) ; pairs within 1e-8 of mu: 249
table value: 0.49721217 ; table - mu = -2.305935e-9 ; required >= 1e-8
FAIL
```
