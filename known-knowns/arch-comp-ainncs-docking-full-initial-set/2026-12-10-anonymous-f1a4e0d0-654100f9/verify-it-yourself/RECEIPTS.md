# Verification Receipts

## 1. Default Package Check (`sh verify-it-yourself/run_checks.sh`, Asymmetric CROWN)

Executed from the package root on `2026-12-10` with Python 3.12 (`numpy==2.5.5`, `mpmath==1.4.1`, `OMP_NUM_THREADS=4`, pinned `model.onnx` SHA-256 `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7`):

```text
Loaded 1739318 unique certified cells across 35 verified chunks (2.60s)
  [OK] Exact rational cover of X0 = [70,106]^2 x [-0.28,0.28]^2 at min_k=0 verified (0 gaps).
  [OK] Tier 0: verified 62716 non-terminal + 0 terminal cells (8.80s)
  [OK] Tier 1: verified 341872 non-terminal + 0 terminal cells (39.89s)
  [OK] Tier 2: verified 245783 non-terminal + 0 terminal cells (62.71s)
  [OK] Tier 3: verified 115474 non-terminal + 0 terminal cells (73.37s)
  [OK] Tier 4: verified 964983 non-terminal + 8490 terminal cells (160.54s)
Verified ALL 1730828 non-terminal + 8490 terminal = 1739318 cells!
  CROWN method: asymmetric
  Min U_cert slack (N(B) inside U_cert): +1.266003e-04
  Global max continuous-time g(t in [0,40]): -0.00193039 <= 0
  Elapsed: 160.54 s
PASS
real 160.83
user 170.75
sys 1.21
```

Total CPU time: `171.96 CPU-seconds = 0.04777 CPU-hours` (< 0.2% of the 24 CPU-hour budget).

## 2. Secondary CROWN Method (`CROWN_METHOD=parallel sh verify-it-yourself/run_checks.sh`)

```text
Loaded 1739318 unique certified cells across 35 verified chunks (2.44s)
  [OK] Exact rational cover of X0 = [70,106]^2 x [-0.28,0.28]^2 at min_k=0 verified (0 gaps).
  [OK] Tier 0: verified 62716 non-terminal + 0 terminal cells (6.96s)
  [OK] Tier 1: verified 341872 non-terminal + 0 terminal cells (29.61s)
  [OK] Tier 2: verified 245783 non-terminal + 0 terminal cells (46.66s)
  [OK] Tier 3: verified 115474 non-terminal + 0 terminal cells (54.55s)
  [OK] Tier 4: verified 964983 non-terminal + 8490 terminal cells (119.46s)
Verified ALL 1730828 non-terminal + 8490 terminal = 1739318 cells!
  CROWN method: parallel
  Min U_cert slack (N(B) inside U_cert): +1.265901e-04
  Global max continuous-time g(t in [0,40]): -0.00193039 <= 0
  Elapsed: 119.46 s
PASS
```

## 3. Negative-Control / Mutation Tests (5/5 Rejected with `FAIL`, exit 1)

- **Mutant 1 (manifest chunk sha256 1-char tamper):** `exit=1`, `FAIL`.
- **Mutant 2 (1 cell deleted from chunk 0, manifest updated):** `exit=1`, `FAIL` (`X0` cover gap).
- **Mutant 3 (`q0_hi` shrunk by `0.005 N` on row 1, manifest updated):** `exit=1`, `FAIL` (CROWN bound exceeds `U_cert`).
- **Mutant 4 (`min_k` shifted `0 -> 1` on row 1, manifest updated):** `exit=1`, `FAIL` (`X0` cover requires `min_k = 0`).
- **Mutant 5 (interior `min_k = 1` cell `(1,34,34,-17,-4)` deleted, manifest updated):** passed `X0` cover, then rejected on transition closure (`ERROR: uncovered child (1,34,34,-17,-4) req_k<=1`, `exit=1`, `FAIL`).
