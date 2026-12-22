# Verification Receipts (`hadamard-maxdet-records`, `n = 101`)

## 1. Clean Verification + Built-In Duplicate-Row Control (`sh verify-it-yourself/run_checks.sh`)

- **Exit code:** `0`
- **Stdout:**

```text
=== Verifying hadamard-maxdet-records n=101 (Bareiss + 14-Prime CRT + SymPy=True) ===
  [OK] n=101 | D_norm = 7626 * 25^48 | +7.2574% vs lit | Barba ratio = 0.860635
PASS
Duplicate-row negative control rejected as expected (det = 0 -> FAIL).
PASS
```

## 2. Direct Duplicate-Row Negative Control (`python3 verify-it-yourself/verify.py --duplicate-row`)

- **Exit code:** `1`
- **Stdout:**

```text
VERIFICATION ERROR: duplicate-row control (row 1 := row 0 on M101.txt): matrix is singular (det = 0; duplicate or linearly dependent rows)
FAIL
```

## 3. Algebraic Core Reconstruction (`python3 how-we-built-it/reconstruct_n101.py`)

- **Exit code:** `0`
- **Stdout:**

```text
Reconstructed n=101 (hadamard_core_os2) -> 7626 * 25^48 bit-for-bit.
```
