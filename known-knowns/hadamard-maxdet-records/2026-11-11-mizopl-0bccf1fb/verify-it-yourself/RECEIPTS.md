# Verification Receipts (`hadamard-maxdet-records`, `n = 97`)

## 1. Clean Verification + Built-In Duplicate-Row Control (`sh verify-it-yourself/run_checks.sh`)

- **Exit code:** `0`
- **Stdout:**

```text
=== Verifying hadamard-maxdet-records n=97 (Bareiss + 14-Prime CRT + SymPy=True) ===
  [OK] n= 97 | D_norm = 264 * 24^47 | +3.1250% vs lit | Barba ratio = 0.791797
PASS
Duplicate-row negative control rejected as expected (det = 0 -> FAIL).
PASS
```

## 2. Direct Duplicate-Row Negative Control (`python3 verify-it-yourself/verify.py --duplicate-row`)

- **Exit code:** `1`
- **Stdout:**

```text
VERIFICATION ERROR: duplicate-row control (row 1 := row 0 on M097.txt): matrix is singular (det = 0; duplicate or linearly dependent rows)
FAIL
```

## 3. Algebraic Core Reconstruction (`python3 how-we-built-it/reconstruct_n097.py`)

- **Exit code:** `0`
- **Stdout:**

```text
Reconstructed n=97 (gs_os1) -> 264 * 24^47 bit-for-bit.
```
