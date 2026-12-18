# Receipts

Real output of the checks, run on 2026-12-01 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: 5x38_lfrg.txt sha256: f64bafd03942c26eb8c685268c6bcc5150bd27bedc7d47301f88b0759040e27e
min significant digits per coordinate (as written): 18
max | ||phi_j|| - 1 | in file: 1.880e-16
mu (from the decimal strings, 30 digits shown): 0.499978076748297900091758004945
worst pair (0-based): (5, 18) ; pairs within 1e-8 of mu: 281
table value: 0.49998890 ; table - mu = 1.082325e-5 ; required >= 1e-8
best published file: 0.4999808158274404 ; best - mu = 2.739079e-6 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Published files for this cell, for comparison

Each was downloaded fresh from the URL given and checked with
`python3 verify-it-yourself/check_submission.py --file <downloaded copy> --d 5 --n 38 --table 0.49998890 --lb 0.48199920 --no-digits-check`
(a PASS or FAIL there only says whether that file beats the table row by 1e-8).

### `5x38_lpcl.txt` (lpcl, loopstudioapp/science, tag v1.0 (2026-11-28))

<https://raw.githubusercontent.com/loopstudioapp/science/a9b986c5/results/004-complex-line-packings/packings/5x38_lpcl.txt>

```text
file: 5x38_lpcl.txt sha256: 6d25a3d707f86b3e5a6032aaf9430ae466812573ad19e58083dc7b39bbd8abf0
min significant digits per coordinate (as written): 15
max | ||phi_j|| - 1 | in file: 1.994e-16
mu (from the decimal strings, 30 digits shown): 0.499980815827440481736139321770
worst pair (0-based): (7, 13) ; pairs within 1e-8 of mu: 277
table value: 0.49998890 ; table - mu = 8.084173e-6 ; required >= 1e-8
PASS
```

### `5x38_bmea.txt` (bmea, pull request #20 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/TheBenMeadows/GameofSloanes/cd4bf5ea596b70c1eb9c65e4cad5903018f3e1ca/SubmittedPackings/5x38_bmea.txt>

```text
file: 5x38_bmea.txt sha256: 386918bcc87c79220d9738c9244850bae315e9f8f5b1bcc547f274870bbc9642
min significant digits per coordinate (as written): 17
max | ||phi_j|| - 1 | in file: 6.045e-21
mu (from the decimal strings, 30 digits shown): 0.499980998839978899992989845882
worst pair (0-based): (2, 7) ; pairs within 1e-8 of mu: 272
table value: 0.49998890 ; table - mu = 7.901160e-6 ; required >= 1e-8
PASS
```

### `5x38_bmea.txt` (bmea, object of pull request #1138 of elder-plinius/V3R1T4S, open)

<https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/38e7109da05cdc8300fd780492e0098263f4e9a9/known-knowns/game-of-sloanes-complex-line-packings/2026-11-18-benjamin-meadows-386918bc/object/5x38_bmea.txt>

```text
file: 5x38_bmea.txt sha256: 386918bcc87c79220d9738c9244850bae315e9f8f5b1bcc547f274870bbc9642
min significant digits per coordinate (as written): 17
max | ||phi_j|| - 1 | in file: 6.045e-21
mu (from the decimal strings, 30 digits shown): 0.499980998839978899992989845882
worst pair (0-based): (2, 7) ; pairs within 1e-8 of mu: 272
table value: 0.49998890 ; table - mu = 7.901160e-6 ; required >= 1e-8
PASS
```

### `5x38_grai.txt` (grai, pull request #17 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/JosiahPark/GameofSloanes/134bb4bd8ef2d433f5a24a0bf8227fc98855607d/CurrentBestPackings/5x38_grai.txt>

```text
file: 5x38_grai.txt sha256: d57d22ddfefd89084a707d29f25a2cc67c07ab0d44212961c72f8ac55fd34539
min significant digits per coordinate (as written): 11
max | ||phi_j|| - 1 | in file: 1.947e-16
mu (from the decimal strings, 30 digits shown): 0.499985790617094887594182064459
worst pair (0-based): (28, 35) ; pairs within 1e-8 of mu: 4
table value: 0.49998890 ; table - mu = 3.109383e-6 ; required >= 1e-8
PASS
```

### `5x38_djma.txt` (djma, pull request #15 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/djma/GameofSloanes/6f4a1bd2b3c14f0dee6d4cb52eafca77eb794b9c/SubmittedPackings/5x38_djma.txt>

```text
file: 5x38_djma.txt sha256: 79dda7004215f8b2e53b275f6deeff4e6ff273b1db648e164128a3cafec2bec6
min significant digits per coordinate (as written): 15
max | ||phi_j|| - 1 | in file: 6.830e-18
mu (from the decimal strings, 30 digits shown): 0.499986475694805005587476058461
worst pair (0-based): (2, 35) ; pairs within 1e-8 of mu: 1
table value: 0.49998890 ; table - mu = 2.424305e-6 ; required >= 1e-8
PASS
```

### `5x38_jrr.txt` (jrr, the table's current file)

<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/5x38_jrr.txt>

```text
file: 5x38_jrr.txt sha256: f65b0a2aa852c5d3f10fa85d7a78e6784f1e344cbea57f96a4cd356cdd423e09
min significant digits per coordinate (as written): 0
max | ||phi_j|| - 1 | in file: 7.079e-16
mu (from the decimal strings, 30 digits shown): 0.499988903350309332999234692109
worst pair (0-based): (7, 37) ; pairs within 1e-8 of mu: 281
table value: 0.49998890 ; table - mu = -3.350309e-9 ; required >= 1e-8
FAIL
```

### `5x38.txt` (a working file in pull request #1138 of elder-plinius/V3R1T4S, open)

<https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/38e7109da05cdc8300fd780492e0098263f4e9a9/known-knowns/game-of-sloanes-complex-line-packings/2026-11-18-benjamin-meadows-386918bc/how-we-built-it/src/prev/out/5x38.txt>

```text
file: 5x38.txt sha256: 604acce5b010b403b8a90ca96d60e3ea5e18e755b0f894d485e417267ade0588
min significant digits per coordinate (as written): 21
max | ||phi_j|| - 1 | in file: 1.629e-16
mu (from the decimal strings, 30 digits shown): 0.499994667066044646125251626391
worst pair (0-based): (16, 20) ; pairs within 1e-8 of mu: 263
table value: 0.49998890 ; table - mu = -5.767066e-6 ; required >= 1e-8
FAIL
```
