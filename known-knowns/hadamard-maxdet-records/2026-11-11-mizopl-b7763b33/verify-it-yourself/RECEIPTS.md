# Verification Receipts (`hadamard-maxdet-records`, `n = 89`)

## 1. Clean Verification + Built-In Duplicate-Row Control (`sh verify-it-yourself/run_checks.sh`)

- **Exit code:** `0`
- **Stdout:**

```text
=== Verifying hadamard-maxdet-records n=89 (Bareiss + 14-Prime CRT + SymPy=True) ===
  [OK] n= 89 | D_norm = 226 * 22^43 | +2.7273% vs lit | Barba ratio = 0.772145
PASS
Duplicate-row negative control rejected as expected (det = 0 -> FAIL).
PASS
```

## 2. Direct Duplicate-Row Negative Control (`python3 verify-it-yourself/verify.py --duplicate-row`)

- **Exit code:** `1`
- **Stdout:**

```text
VERIFICATION ERROR: duplicate-row control (row 1 := row 0 on M089.txt): matrix is singular (det = 0; duplicate or linearly dependent rows)
FAIL
```

## 3. Algebraic Core Reconstruction (`python3 how-we-built-it/reconstruct_n089.py`)

- **Exit code:** `0`
- **Stdout:**

```text
Reconstructed n=89 (hadamard_core_os1) -> 226 * 22^43 bit-for-bit.
```
