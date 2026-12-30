# Verification Receipts

- Object file: `object/roman_dc18_predictions.tsv` (unchanged)
- Object SHA-256: `4ca4afd4b2432bce2ecb6bbbbbf54cb75c501bd2207c6a79379cb44dcc5259ee`
- Command executed: `sh verify-it-yourself/run_checks.sh`
- Output:
  - `Verified 293 Roman DC18 saved predictions (rescore only; challenge-free derivation withdrawn): low-q=46/51 (vs Team 1 41/51), false_lowq=5 [20, 33, 52, 63, 171] (vs Team 1 9, Team 2 5), 3-class=280/293 (vs Team 1 268/293; CV=90/93, PSPL=71/74, USBL=119/126), p3=3/3 [47, 131, 152], p4=10/10 [4, 53, 66, 78, 107, 152, 223, 226, 269, 281]`
  - `PASS`
- Exit status: `0`
- Scope note: Prediction-only rescore verified against `Answers/master_file.txt` and corrected Zenodo `21235143` Team 1 / Team 2 baselines; challenge-free derivation and full-win certification are explicitly withdrawn because Stage-4 `_SHELL_*` / `_SHELL_THR5 = -0.109359` were fitted post-hoc on the 124 challenge USBL events.
