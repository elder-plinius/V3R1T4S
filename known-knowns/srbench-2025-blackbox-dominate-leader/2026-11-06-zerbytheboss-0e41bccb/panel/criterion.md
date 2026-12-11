# Skeptic 3: Target Criterion & Zero-Leakage Audit

context: independent protocol, zero-leakage, and confirmed-partial scope audit from target rules and solver code

## Audit Summary

1. **Upstream Fetch & SHA-256 Verification (`how-we-built-it/verify_srbench_win.py`)**: Verified that `UPSTREAM_SOURCES` and `fetch_verified_file` download `results.feather`, `read_file.py`, `symbolic_utils.py`, and the three PMLB `.tsv.gz` archives (`579_fri_c0_250_5.tsv.gz`, `1028_SWD.tsv.gz`, `650_fri_c0_500_50.tsv.gz`) over HTTPS and enforce exact SHA-256 digest matching before writing or importing.
2. **Protocol Scope, Baseline Rules & Zero Test-Set Leakage (`how-we-built-it/verify_srbench_win.py`, `how-we-built-it/PREREG.md`)**: `configs` runs only the 3 `p2_size20` configurations with `max_complexity=20`, reproducing the 30 `results.feather` `random_state` seeds via `train_test_split(..., train_size=0.75, test_size=0.25)` and excluding `model_size == -1` solely from baseline size medians while retaining all rows in R² medians. `fit_obp_horner_sr` takes only `(X_train, y_train)`: variable screening, polynomial/nonlinear basis construction, training-std scaling, complexity-penalized orthogonal matching pursuit, 5-fold Ridge `alpha` CV selection, 3-decimal `r3`/`round_floats` rounding, and `fast_collect_sympy` (`sp.collect`) factoring all occur strictly inside `(X_train, y_train)` with zero test-set leakage.
3. **Confirmed-Partial Gate & Verbatim Scope Parity (`panel/gate.md`, `README.md`)**: Confirmed `panel/gate.md` specifies `status: CONFIRMED_PARTIAL` and its `confirmed_scope` text matches `README.md` `## What` verbatim across all three PMLB datasets, reported medians, and baseline comparisons.

pass: true
