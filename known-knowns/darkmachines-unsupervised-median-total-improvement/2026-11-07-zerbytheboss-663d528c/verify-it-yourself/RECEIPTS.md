# Verification Receipts — `darkmachines-unsupervised-median-total-improvement`

## Command Executed
```bash
sh verify-it-yourself/run_checks.sh
```

## Exact Console Output
```text
Verified odd/even split, tie-handling, 2-decimal rounding, 102 CSV rows, 19 per-model minima, baseline tolerances (<=1e-4), and live Channel 2a exact pass counts (0 diffs): floor-qualified PotHull_Hybrid_Lp3 cha300=1.40 (>1.10), cha400=1.60 (>1.00), Min_TI=1.0000 (>=0.90); separate unqualified PotStrataZ_Lp3 cha300=1.60, cha400=1.70, Min_TI=0.6325 (<0.90 on pp23mt_50).
PASS
```

## What Was Verified (Clean Copy)
1. **Odd/Even Split & Zero Signal Reads During Training/Thresholding**: AST/source check on `how-we-built-it/run_darkmachines_pot.py` plus per-channel background split consistency (`chan 1: 108,473 / 105,712`, `chan 2a: 11,628 / 8,377`, `chan 2b: 177,640 / 162,628`, `chan 3: 4,282,867 / 4,261,244`).
2. **Tie-Aware Thresholding & 2-Decimal Rounding**: Synthetic unit tests on `compute_exact_threshold` (no ties, boundary tie mass stepping strictly upward, all-tied array, `floor(eps_B * N) == 0`) and 2-decimal rounding-order test, plus exact live Channel `2a` tightness and **0 integer count differences** across all 63 Channel `2a` pass counts.
3. **All 102 CSV Rows, All 19 Per-Model Minima Inputs, & Baseline Tolerances (`<= 1e-4`)**:
   - **Floor-qualified `PotHull_Hybrid_Lp3`**: `chaneut_cha300_neut100 TI = 1.4000` (`> 1.1000`), `chaneut_cha400_neut200 TI = 1.6000` (`> 1.0000`), `Min_TI = 1.0000 >= 0.9000` (argmins `chacha_cha300_neut140`, `chaneut_cha250_neut150`; `pp23mt_50 = 1.2000`; `Median_TI = 2.8000`).
   - **Secondary floor-qualified `PotHull_L1_L2_Hull`**: `cha300 = 1.2000`, `cha400 = 1.6000`, `Min_TI = 1.0000 >= 0.9000` (`Median_TI = 3.0000`).
   - **Separate unqualified `PotStrataZ_Lp3`**: `cha300 = 1.6000`, `cha400 = 1.7000`, **`Min_TI = 0.6325 < 0.9000`** on `pp23mt_50` (excluded from floor-qualified claim).
4. **Disclosure**: No original pre-run `PREREG.md` or same-split `kit/RUN.md` step-3c baseline replay was archived prior to `2026-11-07` (see `how-we-built-it/PREREG.md` and `how-we-built-it/baseline/baseline_record.md`).
