# Verification Receipts (`hadamard-maxdet-records`, `n = 105`)

## 1. Clean Verification + Built-In Duplicate-Row Control (`sh verify-it-yourself/run_checks.sh`)

- **Exit code:** `0`
- **Stdout:**

```text
=== Verifying hadamard-maxdet-records n=105 (Bareiss + 14-Prime CRT + SymPy=True) ===
  [OK] n=105 | D_norm = 7413 * 26^50 | +8.0164% vs lit (+2.9297% vs open PR #539) | Barba ratio = 0.758532
PASS
Duplicate-row negative control rejected as expected (det = 0 -> FAIL).
PASS
```

## 2. Direct Duplicate-Row Negative Control (`python3 verify-it-yourself/verify.py --duplicate-row`)

- **Exit code:** `1`
- **Stdout:**

```text
VERIFICATION ERROR: duplicate-row control (row 1 := row 0 on M105.txt): matrix is singular (det = 0; duplicate or linearly dependent rows)
FAIL
```

## 3. Algebraic Core Reconstruction (`python3 how-we-built-it/reconstruct_n105.py`)

- **Exit code:** `0`
- **Stdout:**

```text
Reconstructed n=105 (gs_os1) -> 7413 * 26^50 bit-for-bit.
```
