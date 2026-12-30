# Empirical Baseline Disclosure (`kit/RUN.md` Step 3c)

- **Target ID**: `darkmachines-unsupervised-median-total-improvement`
- **Disclosure Date (UTC)**: `2026-12-30T02:10:00Z` (explicitly NOT backdated)
- **Primary Challenge Results Source**: https://github.com/bostdiek/DarkMachines-UnsupervisedChallenge (`data/*.csv`, 13 files covering 1,040 detectors; SHA-256 digests archived in `the-record-we-beat/darkmachines_1040_benchmark_summary.md`)
- **Dataset Source**: Zenodo `3961917` (https://zenodo.org/records/3961917, Dark Machines hackathon CSVs)

## Honest Step-3c Baseline Status

1. **No Same-Split Baseline Model Replay Archived**: No baseline detector from `arXiv:2105.14027` was retrained or replayed on the exact odd/even `event_ID` split during the `2026-11-07` run, and no `baseline/` command/output log was archived from that run.
2. **Published Code / Checkpoint Availability Context**: The `bostdiek/DarkMachines-UnsupervisedChallenge` repository distributes per-detector summary CSVs (`Signal, Model, Chan, AUC, 1e-2, 1e-3, 1e-4`) across 1,040 challenge detectors (which chose their own train/eval splits during the 2021 hackathon) rather than runnable same-split model checkpoints or per-event background/signal scores for `Flow-Efficient_Likelihood` or `Combined-AVG-DeepSVDD-Flow`.
3. **Published Reference Values Checked by `verify-it-yourself/check_darkmachines.py` (`tolerance <= 1e-4`)**:
   - `chaneut_cha300_neut100` (Channel `2a`): best of 1,040 = `1.1000` (`Flow-Efficient_Likelihood`).
   - `chaneut_cha400_neut200` (Channel `2a`): best of 1,040 = `1.0000` (`Combined-AVG-DeepSVDD-Flow` / `Combined-PROD-DeepSVDD-Flow`; `Flow-Efficient_Likelihood` = `0.9000`).
   - `Flow-Efficient_Likelihood` across all 19 signals: `Median_TI = 15.0000`, `Min_TI = 0.9000` (at `chaneut_cha400_neut200`), with `34 / 34` signal-channel rows reporting identical `eps_S(1e-3) == eps_S(1e-4)`.
4. **Requirement for Fresh Replication**: Because neither an original pre-run `PREREG.md` nor a same-split baseline replay (or pre-run documented fallback under `kit/RUN.md` step 3c) existed prior to scoring, this comparison is explicitly disclosed as lacking a same-split baseline replay and requires a fresh preregistered replication for full `kit/RUN.md` compliance.
