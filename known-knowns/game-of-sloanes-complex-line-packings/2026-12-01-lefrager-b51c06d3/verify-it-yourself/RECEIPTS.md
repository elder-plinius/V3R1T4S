# Receipts

Real output of the checks, run on 2026-12-01 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: 7x31_lfrg.txt sha256: b51c06d3298108c944b05b6dde573fa1225d8b9ecac52e909647f3b6de9fac8f
min significant digits per coordinate (as written): 17
max | ||phi_j|| - 1 | in file: 1.551e-16
mu (from the decimal strings, 30 digits shown): 0.348508968851422212342135746680
worst pair (0-based): (21, 29) ; pairs within 1e-8 of mu: 325
table value: 0.34941560 ; table - mu = 9.066311e-4 ; required >= 1e-8
best published file: 0.3485093138521599 ; best - mu = 3.450007e-7 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Published files for this cell, for comparison

Each was downloaded fresh from the URL given and checked with
`python3 verify-it-yourself/check_submission.py --file <downloaded copy> --d 7 --n 31 --table 0.34941560 --lb 0.33806170 --no-digits-check`
(a PASS or FAIL there only says whether that file beats the table row by 1e-8).

### `7x31_bmea.txt` (bmea, object of pull request #1184 of elder-plinius/V3R1T4S, open)

<https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/564cd557fba08db53e588d65ce1e5635e82fce0a/known-knowns/game-of-sloanes-complex-line-packings/2026-11-19-benjamin-meadows-accf82a6/object/7x31_bmea.txt>

```text
file: 7x31_bmea.txt sha256: accf82a6ee2089b168a50f6100f78a3b3a7edf28ca8af3bf01ed8e0386c01d5c
min significant digits per coordinate (as written): 21
max | ||phi_j|| - 1 | in file: 2.437e-16
mu (from the decimal strings, 30 digits shown): 0.348509313852159918932231015894
worst pair (0-based): (5, 28) ; pairs within 1e-8 of mu: 325
table value: 0.34941560 ; table - mu = 9.062861e-4 ; required >= 1e-8
PASS
```

### `7x31_owhs.txt` (owhs, pull request #18 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/7x31_owhs.txt>

```text
file: 7x31_owhs.txt sha256: 9722fdc2350d324e47abd9e6e24cc6e17d1cb4625f3dc3c704275b548e54b1f5
min significant digits per coordinate (as written): 13
max | ||phi_j|| - 1 | in file: 2.503e-16
mu (from the decimal strings, 30 digits shown): 0.349359418702982094374030660208
worst pair (0-based): (18, 21) ; pairs within 1e-8 of mu: 325
table value: 0.34941560 ; table - mu = 5.618130e-5 ; required >= 1e-8
PASS
```

### `7x31_jrr.txt` (jrr, the table's current file)

<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/7x31_jrr.txt>

```text
file: 7x31_jrr.txt sha256: 7d0e57f131750209b9f9d41994093a37c9783f182b9e1eeda2d9c811272b8d84
min significant digits per coordinate (as written): 0
max | ||phi_j|| - 1 | in file: 6.447e-16
mu (from the decimal strings, 30 digits shown): 0.349415604066667732769960540087
worst pair (0-based): (0, 8) ; pairs within 1e-8 of mu: 325
table value: 0.34941560 ; table - mu = -4.066668e-9 ; required >= 1e-8
FAIL
```

### `7x31.txt` (a working file in pull request #1149 of elder-plinius/V3R1T4S, open)

<https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/e6b89091fa94e3b64be26f23003fe361b5640a70/known-knowns/game-of-sloanes-complex-line-packings/2026-11-18-benjamin-meadows-c3a325a4/how-we-built-it/src/prev/out/7x31.txt>

```text
file: 7x31.txt sha256: e532fbd8380887949701fa334e26a65383143e38a658ee516926f98286e0d6a8
min significant digits per coordinate (as written): 21
max | ||phi_j|| - 1 | in file: 1.679e-16
mu (from the decimal strings, 30 digits shown): 0.349420232123857622126339170938
worst pair (0-based): (21, 29) ; pairs within 1e-8 of mu: 325
table value: 0.34941560 ; table - mu = -4.632124e-6 ; required >= 1e-8
FAIL
```
