# Post-Submission Pre-Registration Disclosure (No Original Pre-Run PREREG.md Archived)

- **Target ID**: `darkmachines-unsupervised-median-total-improvement` (`particle-physics`)
- **Disclosure Date (UTC)**: `2026-12-30T02:10:00Z` (explicitly NOT backdated to the `2026-11-07` run)
- **null_test**: not needed because evaluation scores deterministic anomaly detectors directly against the official Dark Machines benchmark CSVs under the fixed odd/even background split

## Honest Provenance Disclosure (`kit/RUN.md` Step 3b)

1. **No Original Pre-Run Plan Archived**: An audit of the local `v3r1t4s` workspace and repository history confirmed that **no original dated pre-run `PREREG.md` was archived prior to the `2026-11-07` run**. No plan has been backdated or fabricated here.
2. **Scope Consequence**: Because a frozen pre-run plan (`kit/RUN.md` step 3b) and a same-split baseline replay (`kit/RUN.md` step 3c; see `how-we-built-it/baseline/baseline_record.md`) were not archived prior to scoring, this in-place package update is explicitly scoped as an **unpreregistered post-hoc audit**. Full compliance with `kit/SUBMIT.md` and `kit/RUN.md` steps 3b–3c requires a fresh preregistered replication.

## Frozen Evaluation Protocol Verified by `verify-it-yourself/check_darkmachines.py`

- **Odd/Even Split & Signal Isolation**: Per channel (`1`, `2a`, `2b`, `3`), training and feature weighting use exclusively Standard Model background events with `event_ID % 2 == 1`, and threshold calibration uses exclusively SM background events with `event_ID % 2 == 0`. No signal files or labels are read during training or threshold calibration.
- **Tie-Aware Thresholding**: At each working point $\epsilon_B \in \{10^{-2}, 10^{-3}, 10^{-4}\}$, threshold $\tau$ leaves at most $\lfloor \epsilon_B N_{\text{bg,even}} \rfloor$ background events with $s_{\text{bg}} \ge \tau$, counting tied scores as passing.
- **2-Decimal Efficiency Rounding & Total Improvement**: Each signal efficiency $\epsilon_S$ is rounded to two decimal places before computing $\text{SI}(\epsilon_B) = \epsilon_S / \sqrt{\epsilon_B}$; a signal's Total Improvement is $\text{TI} = \max_{\text{chan}, \epsilon_B} \text{SI}(\epsilon_B)$, and $\text{Min\_TI}$ is the minimum $\text{TI}$ across all 19 BSM signals.
- **Floor-Qualified vs Unqualified Model Separation**:
  - **Floor-qualified (`Min_TI >= 0.90`)**: `PotHull_Hybrid_Lp3` (`chaneut_cha300_neut100 TI = 1.4000 > 1.1000`, `chaneut_cha400_neut200 TI = 1.6000 > 1.0000`, `Min_TI = 1.0000`, `Median_TI = 2.8000`) and secondary `PotHull_L1_L2_Hull` (`1.2000 / 1.6000`, `Min_TI = 1.0000`, `Median_TI = 3.0000`).
  - **Unqualified (`Min_TI < 0.90`, excluded from floor-qualified claim)**: `PotStrataZ_Lp3` (`cha300 = 1.6000`, `cha400 = 1.7000`, drops to `Min_TI = 0.6325` on `pp23mt_50` and `0.7000` on `chaneut_cha250_neut150`).
