controls: 400
best_control: 0.03996003996003996
real: 99.000999000999
real_beats_all_controls: yes
command: python attempts/lens-tolerance-curve/code/tolerance_curve.py data/verify_live.py attempts/lens-tolerance-curve/output/curve.json 9905

Frozen in `PREREG.v3.md` at 2026-12-26T03:37:00Z, before this pipeline was run.

## What was run

Real and controls go through the IDENTICAL code path: the gate's own `run_test()` (the
function inside `data/verify_live.py`, sha256
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`, fetched HTTP 200 at
2026-12-26T03:15:39Z) applied to a table submission.

* Real: the k_star witness — 9,905 distinct keys with the true sum for each, and one
  default value (10,000,000,000) for every miss. The gate printed
  `Status: QUALIFIED (threshold: 99%)`, 9910/10010, accuracy 99.000999000999 %.
* Controls: 400 cohorts, cohort i drawing each of the SAME 9,905 keys' answers
  uniformly from `random.Random(20261226000 + i)` over [0, 19999999998], each scored by
  the same full 10,010-invocation pipeline. Every cohort scored 0.03996003996003996 %
  (min 0.03996003996003996, mean 0.03996003996003996, max 0.03996003996003996) — the
  four invocations the shared default answers by accident, and nothing else.

The real result (99.000999000999 %) beats every one of the 400 controls
(best 0.03996003996003996 %).

This null is strictly stronger than the earlier one (runs/2026-12-25-2345/null_test.md),
which filled random answers over all 10,010 pairs: the controls here have the SAME TABLE
SIZE as the real witness and differ only in the CONTENT of the table.

## Reading the numbers out of the run output

    runs/2026-12-26-0314/attempts/lens-tolerance-curve/output/curve.json
    runs/2026-12-26-0314/attempts/lens-tolerance-curve/output/curve_stdout.txt

Keys: `real` (the real witness's gate verdict), `null_controls`
(controls/best_control/mean_control/min_control/max_control/control_table_size/
control_default), `real_beats_all_controls`.

## Rerun

From the run folder `runs/2026-12-26-0314`:

    python attempts/lens-tolerance-curve/code/tolerance_curve.py data/verify_live.py attempts/lens-tolerance-curve/output/curve.json 9905

The pipeline is deterministic: control seeds are fixed (`20261226000 + i`), the gate's own
seed is the public 2025.
