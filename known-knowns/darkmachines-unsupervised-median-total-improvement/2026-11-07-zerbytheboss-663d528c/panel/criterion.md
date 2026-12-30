# Skeptic 3: Target Criterion & Preregistration/Baseline Compliance Audit

context: independent criterion verifier (2026-12-30 kit/SUBMIT.md PREREG and step-3c baseline disclosure audit)

- Question: Does the package honestly separate floor-qualified `PotHull_Hybrid_Lp3` from unqualified `PotStrataZ_Lp3`, verify the odd/even split, ties, rounding, 19 per-model minima, and baseline tolerances, and disclose the missing original `PREREG.md` and step-3c baseline replay?

## Audit Summary

1. **Odd/Even Split, Ties, Rounding, and 19 Minima**: Verified in `verify-it-yourself/check_darkmachines.py` that training uses only `event_ID % 2 == 1`, thresholding uses only `event_ID % 2 == 0` with tie-inclusive FPR compliance, `eps_S` is rounded to 2 decimals before computing `SI`, and all 19 per-model minima inputs are checked (`PotHull_Hybrid_Lp3` `Min_TI = 1.0000 >= 0.90`; `PotStrataZ_Lp3` `Min_TI = 0.6325 < 0.90` on `pp23mt_50`).
2. **Floor-Qualified Separation**: Confirmed `PotStrataZ_Lp3` (`1.60 / 1.70`, `Min_TI = 0.6325`) is explicitly separated from floor-qualified `PotHull_Hybrid_Lp3` (`1.40 / 1.60`, `Min_TI = 1.00`) across `README.md`, `INDEX.csv`, `panel/gate.md`, and the PR title/body.
3. **Honest `kit/RUN.md` Step 3b/3c Disclosure**: Confirmed that no original pre-run `PREREG.md` and no same-split baseline replay were archived from the `2026-11-07` run. Rather than backdating or fabricating either record, `how-we-built-it/PREREG.md` and `how-we-built-it/baseline/baseline_record.md` disclose both omissions honestly (dated `2026-12-30`), and `panel/gate.md` explicitly scopes this package as an unpreregistered post-hoc audit pending a fresh preregistered replication.

pass: true
