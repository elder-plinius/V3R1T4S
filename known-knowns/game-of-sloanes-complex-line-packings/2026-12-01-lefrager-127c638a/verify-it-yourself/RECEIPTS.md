# Receipts

Real output of the checks, run on 2026-12-01 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: 4x42_lfrg.txt sha256: 127c638a752916abbbaa102bd1ade3ae4875d72afc7e407d4421c43f45020f1d
min significant digits per coordinate (as written): 18
max | ||phi_j|| - 1 | in file: 2.194e-16
mu (from the decimal strings, 30 digits shown): 0.624095639660868351113247406963
worst pair (0-based): (0, 28) ; pairs within 1e-8 of mu: 231
table value: 0.62416041 ; table - mu = 6.477034e-5 ; required >= 1e-8
best published file: 0.6241372717195669 ; best - mu = 4.163206e-5 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Published files for this cell, for comparison

Each was downloaded fresh from the URL given and checked with
`python3 verify-it-yourself/check_submission.py --file <downloaded copy> --d 4 --n 42 --table 0.62416041 --lb 0.58038100 --no-digits-check`
(a PASS or FAIL there only says whether that file beats the table row by 1e-8).

### `4x42_owhs.txt` (owhs, pull request #18 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x42_owhs.txt>

```text
file: 4x42_owhs.txt sha256: 826a677d7fe7d0f64a487c445551734807ce7529a282c1bad831ef092bb2f934
min significant digits per coordinate (as written): 14
max | ||phi_j|| - 1 | in file: 2.009e-16
mu (from the decimal strings, 30 digits shown): 0.624137271719566919289353415527
worst pair (0-based): (13, 29) ; pairs within 1e-8 of mu: 244
table value: 0.62416041 ; table - mu = 2.313828e-5 ; required >= 1e-8
PASS
```

### `4x42_bmea.txt` (bmea, pull request #20 of gnikylime/GameofSloanes, open; the same coherence as 4x42_owhs.txt to 1.5e-13)

<https://raw.githubusercontent.com/TheBenMeadows/GameofSloanes/cd4bf5ea596b70c1eb9c65e4cad5903018f3e1ca/SubmittedPackings/4x42_bmea.txt>

```text
file: 4x42_bmea.txt sha256: f19d82be5d48bbe6cf1beca056a894cea3b26db37544a25479e0f29e2235a117
min significant digits per coordinate (as written): 18
max | ||phi_j|| - 1 | in file: 5.969e-21
mu (from the decimal strings, 30 digits shown): 0.624137271719714270096836890604
worst pair (0-based): (8, 33) ; pairs within 1e-8 of mu: 244
table value: 0.62416041 ; table - mu = 2.313828e-5 ; required >= 1e-8
PASS
```

### `4x42_hlc.txt` (hlc, the table's current file)

<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/4x42_hlc.txt>

```text
file: 4x42_hlc.txt sha256: fb6e6899ea084f162d050470334ee14d64008b965217244a1680a6d02137a364
min significant digits per coordinate (as written): 13
max | ||phi_j|| - 1 | in file: 6.927e-16
mu (from the decimal strings, 30 digits shown): 0.624160413735732026248054242749
worst pair (0-based): (23, 38) ; pairs within 1e-8 of mu: 243
table value: 0.62416041 ; table - mu = -3.735732e-9 ; required >= 1e-8
FAIL
```
