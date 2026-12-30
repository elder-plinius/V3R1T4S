# Skeptic 1: Reproducibility & Independent Rescore Audit

context: independent reproduction verifier (2026-12-30 clean-copy C99 kernel and 293-event rescore audit)

- Question: Does `verify-it-yourself/run_checks.sh` run cleanly with Python 3 standard library + C99 compiler, compile and unit-test `binary_lens_kernel.c`, independently rescore all 293 rows of `object/roman_dc18_predictions.tsv`, verify the corrected Team 1/Team 2 baseline table, and reject corrupted object files?

## Audit Summary

1. Executed `sh verify-it-yourself/run_checks.sh` from a clean temporary copy of the package using Python 3 standard library + system C99 compiler (`cc`).
2. Verified that `verify-it-yourself/check_roman_dc18.py` compiles and executes the C99 5th-degree complex binary-lens polynomial solver (`how-we-built-it/binary_lens_kernel.c`) in both the PSPL limit and a finite-source binary-lens case, audits `how-we-built-it/solve_roman_dc18.py` via `ast` for runtime input isolation, checks the forensic `_SHELL_MU`/`_SHELL_SD` match against the 124 challenge USBL events, verifies the corrected Team 1 (`41/51`, `9` false low-q, `268/293`) and Team 2 (`32/51`, `5` false low-q) records in `verify-it-yourself/data/roman_dc18_eval_ref.json.gz`, and independently recomputes every event's `dlog10_s`, `dlog10_q`, three-class accuracy (`280 / 293`), low-q recovery (`46 / 51`), false low-q (`5`), `p3` (`3 / 3`), and `p4` (`10 / 10`), matching all 293 rows of unchanged `object/roman_dc18_predictions.tsv`.
3. Confirmed that mutating a single digit in `object/roman_dc18_predictions.tsv` causes `run_checks.sh` to exit with status `1` and output `FAIL`.
4. Note: This reproduction confirms the prediction-only rescore and C99 kernel unit test; it does **not** certify a challenge-free derivation for `_SHELL_*` / `_SHELL_THR5 = -0.109359` (explicitly withdrawn in `panel/criterion.md` and `panel/gate.md`).

pass: true
