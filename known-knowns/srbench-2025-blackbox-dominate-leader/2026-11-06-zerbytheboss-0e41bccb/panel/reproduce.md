# Skeptic 1: Reproducibility & Independent Computation Audit

context: independent clean-room reproducibility check on p2_size20 package and upstream SHA-256 fetches

## Audit Summary

1. **Inspected Package Artifacts:** Read `README.md`, `verify-it-yourself/check_srbench2025.py`, `verify-it-yourself/run_checks.sh`, and `object/srbench2025_verified_splits.csv` (90 `p2_size20` rows across 30 `random_state` seeds each for `579_fri_c0_250_5`, `1028_SWD`, and `650_fri_c0_500_50`). `check_srbench2025.py` uses Python 3 stdlib only, downloads each PMLB `.tsv.gz` directly from upstream GitHub, verifies exact SHA-256 digests, recomputes AST node count (`model_size`) and held-out test $R^2$ for every row, and checks median `model_size <= 20` against `small20_best_r2_median`.
2. **Clean-Room Execution (`sh verify-it-yourself/run_checks.sh`):** Executed in an isolated temporary copy; exited with code `0` and printed:
   - `Verified 90 SRBench p2_size20 splits: 579_fri_c0_250_5 R2=0.780392 sz=18.0 > 0.529910; 1028_SWD R2=0.358744 sz=18.0 > 0.243018; 650_fri_c0_500_50 R2=0.826157 sz=18.0 > 0.774987`
   - `PASS`
3. **Tamper / Corruption Negative Control:** In a second temporary copy, corrupted a single digit in `object/srbench2025_verified_splits.csv` (`0.421*oz1` -> `0.422*oz1`) and ran `sh verify-it-yourself/run_checks.sh`. It printed `FAIL` and exited with code `1`. Both temporary directories were removed afterward.
4. **Data & Helper Hygiene:** Confirmed `verify-it-yourself/data/` contains only `srbench_reference_splits.json` (no bundled `.tsv.gz` files) and `how-we-built-it/` contains `COMMANDS.md`, `PREREG.md`, `baseline/`, `requirements.txt`, and `verify_srbench_win.py` (no `symbolic_utils.py` or `read_file.py`).

pass: true
