# Receipts

Real output of the checks, run on 2026-12-01 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: 4x45_lfrg.txt sha256: fe54f32bb63254691c4f53266e923d3b88607cdddba38d8aff45ac9b1268535a
min significant digits per coordinate (as written): 18
max | ||phi_j|| - 1 | in file: 2.556e-16
mu (from the decimal strings, 30 digits shown): 0.632059945386204099586234201422
worst pair (0-based): (5, 38) ; pairs within 1e-8 of mu: 256
table value: 0.63206547 ; table - mu = 5.524614e-6 ; required >= 1e-8
best published file: 0.6320647294098053 ; best - mu = 4.784024e-6 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Published files for this cell, for comparison

Each was downloaded fresh from the URL given and checked with
`python3 verify-it-yourself/check_submission.py --file <downloaded copy> --d 4 --n 45 --table 0.63206547 --lb 0.58434871 --no-digits-check`
(a PASS or FAIL there only says whether that file beats the table row by 1e-8).

### `4x45_owhs.txt` (owhs, pull request #18 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x45_owhs.txt>

```text
file: 4x45_owhs.txt sha256: ce5e70363907a08ce55d6d1ef4416672729afc287e6845bc876ad4cacdaeb2b2
min significant digits per coordinate (as written): 15
max | ||phi_j|| - 1 | in file: 1.793e-16
mu (from the decimal strings, 30 digits shown): 0.632064729409805380311830794181
worst pair (0-based): (10, 30) ; pairs within 1e-8 of mu: 256
table value: 0.63206547 ; table - mu = 7.405902e-7 ; required >= 1e-8
PASS
```

### `4x45_bmea.txt` (bmea, pull request #20 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/TheBenMeadows/GameofSloanes/cd4bf5ea596b70c1eb9c65e4cad5903018f3e1ca/SubmittedPackings/4x45_bmea.txt>

```text
file: 4x45_bmea.txt sha256: 7b4d5ca613f8da819760f4cdd5e4d0ed5c9b8e496814e79eb38763882676fa0b
min significant digits per coordinate (as written): 18
max | ||phi_j|| - 1 | in file: 5.836e-21
mu (from the decimal strings, 30 digits shown): 0.632064825500507835394150574836
worst pair (0-based): (15, 39) ; pairs within 1e-8 of mu: 256
table value: 0.63206547 ; table - mu = 6.444995e-7 ; required >= 1e-8
PASS
```

### `4x45_bmem.txt` (bmem, the table's current file)

<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/4x45_bmem.txt>

```text
file: 4x45_bmem.txt sha256: 36be4bc7e2b5f31a72c22378c37313238b5b419858fa436d99a52b1478bbf9eb
min significant digits per coordinate (as written): 0
max | ||phi_j|| - 1 | in file: 6.363e-16
mu (from the decimal strings, 30 digits shown): 0.632065472808224205389363919372
worst pair (0-based): (28, 42) ; pairs within 1e-8 of mu: 4
table value: 0.63206547 ; table - mu = -2.808224e-9 ; required >= 1e-8
FAIL
```
