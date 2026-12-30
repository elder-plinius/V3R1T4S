# Skeptic 1: Reproducibility & Clean-Copy Computation Audit

context: independent reproduction verifier (2026-12-30 clean-copy odd/even, ties, rounding, and 19-minima audit)

- Question: Does `verify-it-yourself/run_checks.sh` run cleanly from a clean copy and verify odd/even split, tie-aware thresholds, 2-decimal rounding, live Channel `2a` retraining, all 102 CSV rows, all 19 per-model minima inputs, baseline tolerances, and object corruption rejection?

## Audit Summary

1. Executed `sh verify-it-yourself/run_checks.sh` from a clean temporary copy of the package (`object/` unchanged).
2. Confirmed live unsupervised retraining from scratch on the `11,628` odd-`event_ID` SM background events of Channel `2a`, exact tie-aware tightness on the `8,377` even-`event_ID` SM background events, synthetic unit tests on tie masses and 2-decimal rounding order, and **zero integer pass-count differences** across all 63 Channel `2a` evaluations (`7 signals x 3 models x 3 WPs`).
3. Confirmed all 102 CSV rows (`object/darkmachines_27invariant_pot_results.csv`), all 19 per-model minima inputs (`object/darkmachines_19signals_summary.tsv`), and published baseline reference tolerances (`<= 1e-4`):
   - Floor-qualified `PotHull_Hybrid_Lp3`: `cha300 = 1.4000`, `cha400 = 1.6000`, `Min_TI = 1.0000` (`>= 0.90`).
   - Secondary floor-qualified `PotHull_L1_L2_Hull`: `cha300 = 1.2000`, `cha400 = 1.6000`, `Min_TI = 1.0000` (`>= 0.90`).
   - Separate unqualified `PotStrataZ_Lp3`: `cha300 = 1.6000`, `cha400 = 1.7000`, `Min_TI = 0.6325` (`< 0.90` on `pp23mt_50`).
4. Confirmed that mutating a single digit in `object/` causes `run_checks.sh` to exit with status `1` and print `FAIL`.

pass: true
