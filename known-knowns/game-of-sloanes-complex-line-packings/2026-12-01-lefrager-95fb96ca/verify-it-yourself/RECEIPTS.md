# Receipts

Real output of the checks, run on 2026-12-01 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: 6x45_lfrg.txt sha256: 95fb96caeb236dba5f8467615c4ffeea7653da36bbf26ecb945e5a34c7544eca
min significant digits per coordinate (as written): 16
max | ||phi_j|| - 1 | in file: 1.971e-16
mu (from the decimal strings, 30 digits shown): 0.450349818372059093072487359484
worst pair (0-based): (0, 25) ; pairs within 1e-8 of mu: 416
table value: 0.45132430 ; table - mu = 9.744816e-4 ; required >= 1e-8
best published file: 0.4503506341028972 ; best - mu = 8.157308e-7 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Published files for this cell, for comparison

Each was downloaded fresh from the URL given and checked with
`python3 verify-it-yourself/check_submission.py --file <downloaded copy> --d 6 --n 45 --table 0.45132430 --lb 0.41931393 --no-digits-check`
(a PASS or FAIL there only says whether that file beats the table row by 1e-8).

### `6x45_bmea.txt` (bmea, object of pull request #1185 of elder-plinius/V3R1T4S, open)

<https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/ea95e1d34bef2e00900749b7fdbd9893f27756eb/known-knowns/game-of-sloanes-complex-line-packings/2026-11-19-benjamin-meadows-b197df4b/object/6x45_bmea.txt>

```text
file: 6x45_bmea.txt sha256: b197df4be95fd38c4ea50cfb785eb5dfc8d218f9ad10196443da19d098b5c990
min significant digits per coordinate (as written): 21
max | ||phi_j|| - 1 | in file: 1.981e-16
mu (from the decimal strings, 30 digits shown): 0.450350634102897258249016355118
worst pair (0-based): (13, 23) ; pairs within 1e-8 of mu: 416
table value: 0.45132430 ; table - mu = 9.736659e-4 ; required >= 1e-8
PASS
```

### `6x45_grai.txt` (grai, pull request #17 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/JosiahPark/GameofSloanes/134bb4bd8ef2d433f5a24a0bf8227fc98855607d/CurrentBestPackings/6x45_grai.txt>

```text
file: 6x45_grai.txt sha256: 294df6346c65e704e460e85dd3daf1f8752ff94138e416b0de5d1579bdb5fcb8
min significant digits per coordinate (as written): 13
max | ||phi_j|| - 1 | in file: 2.141e-16
mu (from the decimal strings, 30 digits shown): 0.451126609421110737490047114148
worst pair (0-based): (10, 24) ; pairs within 1e-8 of mu: 20
table value: 0.45132430 ; table - mu = 1.976906e-4 ; required >= 1e-8
PASS
```

### `6x45_djma.txt` (djma, pull request #15 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/djma/GameofSloanes/6f4a1bd2b3c14f0dee6d4cb52eafca77eb794b9c/SubmittedPackings/6x45_djma.txt>

```text
file: 6x45_djma.txt sha256: a16b94e07940b5d0dd486f057d92686d822c7ff4bb9cf4f0684fecf96da77762
min significant digits per coordinate (as written): 15
max | ||phi_j|| - 1 | in file: 6.659e-18
mu (from the decimal strings, 30 digits shown): 0.451128407280192668878110454787
worst pair (0-based): (37, 42) ; pairs within 1e-8 of mu: 1
table value: 0.45132430 ; table - mu = 1.958927e-4 ; required >= 1e-8
PASS
```

### `6x45_sol.txt` (sol, pull request #14 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/dustinmixon/GameofSloanes/04831504e5e74f42ca6742315a2eb2366503a10a/SubmittedPackings/6x45_sol.txt>

```text
file: 6x45_sol.txt sha256: e66a26a80de21b7c71fac0a07baa0810300e2b439ae36f7bbb798350794f5d81
min significant digits per coordinate (as written): 12
max | ||phi_j|| - 1 | in file: 8.226e-16
mu (from the decimal strings, 30 digits shown): 0.451157211487022470509543398329
worst pair (0-based): (25, 26) ; pairs within 1e-8 of mu: 414
table value: 0.45132430 ; table - mu = 1.670885e-4 ; required >= 1e-8
PASS
```

### `6x45_bmea.txt` (bmea, pull request #20 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/TheBenMeadows/GameofSloanes/cd4bf5ea596b70c1eb9c65e4cad5903018f3e1ca/SubmittedPackings/6x45_bmea.txt>

```text
file: 6x45_bmea.txt sha256: 16afd79beaff77683867e0a3e7fcd9fe16832e9f2f6082b6c81df2c42803b267
min significant digits per coordinate (as written): 17
max | ||phi_j|| - 1 | in file: 6.323e-21
mu (from the decimal strings, 30 digits shown): 0.451208645968827578171827020845
worst pair (0-based): (7, 10) ; pairs within 1e-8 of mu: 416
table value: 0.45132430 ; table - mu = 1.156540e-4 ; required >= 1e-8
PASS
```

### `6x45_hlc.txt` (hlc, the table's current file)

<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/6x45_hlc.txt>

```text
file: 6x45_hlc.txt sha256: d3f00db78a3c58caebdd4abbf680528041c0881ff13758dd437b2940e68124da
min significant digits per coordinate (as written): 12
max | ||phi_j|| - 1 | in file: 5.623e-16
mu (from the decimal strings, 30 digits shown): 0.451324295034729802869882831082
worst pair (0-based): (15, 18) ; pairs within 1e-8 of mu: 416
table value: 0.45132430 ; table - mu = 4.965270e-9 ; required >= 1e-8
FAIL
```
