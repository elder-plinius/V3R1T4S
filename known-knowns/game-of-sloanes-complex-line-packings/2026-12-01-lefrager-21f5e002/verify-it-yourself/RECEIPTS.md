# Receipts

Real output of the checks, run on 2026-12-01 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: 4x25_lfrg.txt sha256: 21f5e002da2286aedfa3e9c0afe23730e13d58b19800069732da6777aec39026
min significant digits per coordinate (as written): 18
max | ||phi_j|| - 1 | in file: 2.232e-16
mu (from the decimal strings, 30 digits shown): 0.566463983204005118017303220142
worst pair (0-based): (6, 12) ; pairs within 1e-8 of mu: 136
table value: 0.56649311 ; table - mu = 2.912680e-5 ; required >= 1e-8
best published file: 0.5664651690935697 ; best - mu = 1.185890e-6 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Published files for this cell, for comparison

Each was downloaded fresh from the URL given and checked with
`python3 verify-it-yourself/check_submission.py --file <downloaded copy> --d 4 --n 25 --table 0.56649311 --lb 0.53452248 --no-digits-check`
(a PASS or FAIL there only says whether that file beats the table row by 1e-8).

### `4x25_owhs.txt` (owhs, pull request #18 of gnikylime/GameofSloanes, open)

<https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x25_owhs.txt>

```text
file: 4x25_owhs.txt sha256: 2ffe8273ecfcffb57e667e1112e8c8b73afc0e0c1c5afe6fe1b32690bc2ad7ab
min significant digits per coordinate (as written): 15
max | ||phi_j|| - 1 | in file: 1.973e-16
mu (from the decimal strings, 30 digits shown): 0.566465169093569783105018094889
worst pair (0-based): (8, 12) ; pairs within 1e-8 of mu: 136
table value: 0.56649311 ; table - mu = 2.794091e-5 ; required >= 1e-8
PASS
```

### `4x25_hlc.txt` (hlc, the table's current file)

<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/4x25_hlc.txt>

```text
file: 4x25_hlc.txt sha256: 4601ac058659d51e84ba6985cbdad3f2f9f8bd30e0f01d4152f09199c34340e9
min significant digits per coordinate (as written): 13
max | ||phi_j|| - 1 | in file: 6.321e-16
mu (from the decimal strings, 30 digits shown): 0.566493109666440660166104665032
worst pair (0-based): (4, 16) ; pairs within 1e-8 of mu: 136
table value: 0.56649311 ; table - mu = 3.335593e-10 ; required >= 1e-8
FAIL
```
