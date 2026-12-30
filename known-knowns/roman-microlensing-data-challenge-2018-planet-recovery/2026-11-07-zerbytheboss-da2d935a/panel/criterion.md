# Skeptic 3: Target Criterion & Calibration Provenance Audit

context: independent criterion verifier (2026-12-30 post-hoc _SHELL_THR5 calibration audit)

- Question: Does `how-we-built-it/solve_roman_dc18.py` satisfy the target's requirement that every threshold and prior be fixed beforehand and tuned only on independently simulated light curves?

## Audit Summary

1. **Runtime Input Isolation**: Static AST and source audit confirms `how-we-built-it/solve_roman_dc18.py` and `how-we-built-it/binary_lens_kernel.c` do not read `master_file.txt`, `Answers/`, or team entries at inference time.
2. **Calibration Provenance Failure on Stage-4 Shell Constants**:
   - The target criterion requires all thresholds and priors to be fixed beforehand and tuned only on independently simulated light curves.
   - Forensic audit confirmed that **no independent simulation inputs, seeds, or challenge-free calibration script exist** for Stage 4 (`refine_sq_with_radial_shells`: `_SHELL_MU`, `_SHELL_SD`, `_SHELL_TOP20`, `_SHELL_W_CLS`, `_SHELL_W_REG`, `_SHELL_THR5 = -0.109359`).
   - Moreover, `_SHELL_MU` and `_SHELL_SD` match the exact sample means and population standard deviations of the 124 challenge USBL events in `object/roman_dc18_solver_outputs.json.gz` to `< 5e-7`, and `_SHELL_THR5 = -0.109359` branches predictions across `q = 0.03`.
3. **Narrowed Scope & Explicit Withdrawal**:
   - Because Stage 4 was tuned post-hoc on the challenge events without an independent challenge-free simulation script, **the challenge-free derivation claim and full `win` / `p1` certification are explicitly withdrawn**.
   - `panel/gate.md`, `README.md`, `INDEX.csv`, `how-we-built-it/PREREG.md`, and `the-record-we-beat/record.md` have all been narrowed consistently to a prediction-only rescore audit with honest disclosure of post-hoc calibration.

pass: true
