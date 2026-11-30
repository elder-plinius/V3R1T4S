# Receipts

Real output of the checks, run on 2026-11-30 (Python 3 standard library only).

## `sh verify-it-yourself/run_checks.sh`

```text
file: object/4x44_new.txt sha256: 01ebde4c310c06e26e5eeeafb3e8f598e6c62c705b331facf6c6d71629ac268c
min significant digits per coordinate: 18
max | ||phi_j|| - 1 | in file: 2.013e-16
mu (60 digits): 0.630282611276761939288610794590016924270898302621630076603504
worst pair (0-based): (30, 43) ; pairs within 1e-8 of mu: 250
table value: 0.63028266 ; table - mu = 4.872324e-8 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```

## Upstream record, for comparison

`python3 verify-it-yourself/check_submission.py --file 4x44_hlc.txt --no-digits-check` on a fresh download of
<https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/4x44_hlc.txt> (its FAIL only means it does not beat its own table value by 1e-8):

```text
file: 4x44_hlc.txt sha256: f8d096470b95f9eb4e919538c2415ca285c3be479735a7b1d5916a967b6ec2a9
min significant digits per coordinate: 12
max | ||phi_j|| - 1 | in file: 6.783e-16
mu (60 digits): 0.630282655955502610389768419050351557203020100084013934797595
worst pair (0-based): (20, 39) ; pairs within 1e-8 of mu: 250
table value: 0.63028266 ; table - mu = 4.044497e-9 ; required >= 1e-8
FAIL
```

## Values

- this packing, 60 digits from the decimal strings: `0.630282611276761939288610794590016924270898302621630076603504`
- upstream 4x44_hlc.txt, 60 digits from its decimal strings: `0.630282655955502610389768419050351557203020100084013934797595`
- table value 0.63028266 minus this packing: `4.872324e-8`; upstream file minus this packing: `4.4679e-8`
- both above the lower bound 0.58309519
