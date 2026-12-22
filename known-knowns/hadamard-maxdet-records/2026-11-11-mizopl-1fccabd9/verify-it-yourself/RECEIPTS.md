# Verification Receipts (`hadamard-maxdet-records`, `n = 109`)

## 1. Clean Verification + Built-In Duplicate-Row Control (`sh verify-it-yourself/run_checks.sh`)

- **Exit code:** `0`
- **Stdout:**

```text
=== Verifying hadamard-maxdet-records n=109 (Bareiss + 14-Prime CRT + SymPy=True) ===
  [OK] n=109 | D_norm = 309 * 27^53 | +19.8565% vs lit (+6.1856% vs merged V3R1T4S PR #155) (+4.0404% vs open PR #540) | Barba ratio = 0.776900
PASS
Duplicate-row negative control rejected as expected (det = 0 -> FAIL).
PASS
```

## 2. Direct Duplicate-Row Negative Control (`python3 verify-it-yourself/verify.py --duplicate-row`)

- **Exit code:** `1`
- **Stdout:**

```text
VERIFICATION ERROR: duplicate-row control (row 1 := row 0 on M109.txt): matrix is singular (det = 0; duplicate or linearly dependent rows)
FAIL
```

## 3. Algebraic Core Reconstruction (`python3 how-we-built-it/reconstruct_n109.py`)

- **Exit code:** `0`
- **Stdout:**

```text
Reconstructed n=109 (gs_os1) -> 309 * 27^53 bit-for-bit.
```
