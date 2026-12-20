# Baseline reproduction (kit step 3c)

The quantity measured here (G, cross-speaker information at a change of speaker) has no published value, so there
is no baseline for it. As a check of streams, folds, bins, tokens and scoring, the bank's R1 was rebuilt.

expected: 2.780154 bits/coda (open draft PR #1189, recipe: alpha leave-one-training-fold-out with the outer fold's
edges, fitted on all training transitions, loss summed over the 3,418 scored positions); tolerance 0.0005.

pre-registered recipe (order-statistic edges d[floor(k*n/5)]):
  command: python3 baseline_r1.py ../data/sperm-whale-dialogues.csv   (output: r1_output.txt)
  reproduced: 2.780997 bits/coda over 3418 positions, alpha 0.3 in every fold.
  verdict: MISSES the tolerance by 0.000843. Comparison unresolved under the frozen recipe; not retuned.

diagnosis (not the frozen recipe; run once after the miss):
  command: python3 baseline_r1_interp_diag.py ../data/sperm-whale-dialogues.csv   (output: r1_interp_diag_output.txt)
  The only change is the quantile rule: numpy's default linear interpolation, as in #1189's swlib.py
  (np.quantile(..., [0.2, 0.4, 0.6, 0.8])). Result: 2.780154 bits/coda, equal to #1189 at six decimals.
  So streams, folds, tokens and scoring match #1189 exactly, and the residual is a fifth free choice in the bank
  text ("5 equal-frequency Duration bins") that issue #1188 does not list: the quantile interpolation rule moves R1
  by 0.000843 bits/coda.

The measurement G uses the frozen order-statistic edges throughout. It does not depend on R1.
