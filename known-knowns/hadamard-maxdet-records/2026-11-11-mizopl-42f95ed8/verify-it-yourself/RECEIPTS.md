# Verification Receipts (`hadamard-maxdet-records`, `n = 117`)

## 1. Clean Verification + Built-In Duplicate-Row Control (`sh verify-it-yourself/run_checks.sh`)

- **Exit code:** `0`
- **Stdout:**

```text
=== Verifying hadamard-maxdet-records n=117 (Bareiss + 14-Prime CRT + SymPy=True) ===
  [OK] n=117 | D_norm = 335 * 29^57 | +5.3179% vs lit (+3.0769% vs open PR #541) | Barba ratio = 0.756779
PASS
Duplicate-row negative control rejected as expected (det = 0 -> FAIL).
PASS
```

## 2. Direct Duplicate-Row Negative Control (`python3 verify-it-yourself/verify.py --duplicate-row`)

- **Exit code:** `1`
- **Stdout:**

```text
VERIFICATION ERROR: duplicate-row control (row 1 := row 0 on M117.txt): matrix is singular (det = 0; duplicate or linearly dependent rows)
FAIL
```

## 3. Algebraic Core Reconstruction (`python3 how-we-built-it/reconstruct_n117.py`)

- **Exit code:** `0`
- **Stdout:**

```text
Reconstructed n=117 (gs_os1) -> 335 * 29^57 bit-for-bit.
```
