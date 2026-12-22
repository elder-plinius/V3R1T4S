# Verification Receipts (`hadamard-maxdet-records`, `n = 81`)

## 1. Clean Verification + Built-In Duplicate-Row Control (`sh verify-it-yourself/run_checks.sh`)

- **Exit code:** `0`
- **Stdout:**

```text
=== Verifying hadamard-maxdet-records n=81 (Bareiss + 14-Prime CRT + SymPy=True) ===
  [OK] n= 81 | D_norm = 200 * 20^39 | +2.0408% vs lit | Barba ratio = 0.788110
PASS
Duplicate-row negative control rejected as expected (det = 0 -> FAIL).
PASS
```

## 2. Direct Duplicate-Row Negative Control (`python3 verify-it-yourself/verify.py --duplicate-row`)

- **Exit code:** `1`
- **Stdout:**

```text
VERIFICATION ERROR: duplicate-row control (row 1 := row 0 on M081.txt): matrix is singular (det = 0; duplicate or linearly dependent rows)
FAIL
```

## 3. Algebraic Core Reconstruction (`python3 how-we-built-it/reconstruct_n081.py`)

- **Exit code:** `0`
- **Stdout:**

```text
Reconstructed n=81 (hadamard_core_os1) -> 200 * 20^39 bit-for-bit.
```
