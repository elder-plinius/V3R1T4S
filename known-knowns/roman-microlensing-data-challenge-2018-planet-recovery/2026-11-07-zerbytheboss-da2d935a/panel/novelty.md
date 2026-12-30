# Skeptic 2: Prior Art & Team Attribution Audit

context: independent novelty verifier (2026-12-30 Zenodo 21235143 Team 1 vs Team 2 attribution audit)

- Question: Are the official team baselines from Zenodo `21235143` accurately attributed across `the-record-we-beat/record.md`, `INDEX.csv`, `README.md`, `how-we-built-it/baseline/baseline_summary.md`, and `verify-it-yourself/data/roman_dc18_eval_ref.json.gz`?

## Audit Summary

1. Corrected the prior misattribution in this package (`Team 2` had been wrongly credited with `41 / 51` low-q and `74` false low-q, and an unrelated paper `arXiv:2601.03555` had been cited):
   - **Team 1** (`team1_entry.tar.gz`, Zenodo `21235143`, contact Etienne Bachelet): **`41 / 51`** (`80.39%`) low-q detections and **`9`** false low-q predictions when counting all listed `(s, q)` alternatives (including event `069` listed under PSPL); **`268 / 293`** (`91.47%`) three-class accuracy (first-listed models); **`1 / 3`** ultra-low-q (`log10 q < -5`); **`6 / 10`** wide-orbit low-q (`s > 2`).
   - **Team 2** (contact Etienne Bachelet): **`32 / 51`** (`62.75%`) low-q detections and **`5`** false low-q predictions.
   - **Team 4** (Clement Ranc & Arnaud Cassan): **`12 / 51`** low-q detections; **Team 3** (Geoffrey Bryden): **`2 / 51`** low-q detections (including event `267` with `q = 3162`).
2. Verified that the corrected credits reference Rachel Street (Zenodo `21235143`, July 2026), Matthew Penny (Zenodo `18041245` / `data-challenge-1`), Jennifer Yee (`Answers/master_file.txt`), and the official panel and team contacts.
3. Confirmed that while saved prediction numbers (`46 / 51`, `5` false low-q, `280 / 293`) numerically exceed Team 1's `41 / 51`, `9`, and `268 / 293`, this comparison is **not** certified as a challenge-free win because Stage-4 `_SHELL_*` / `_SHELL_THR5 = -0.109359` were calibrated post-hoc on the challenge events (claim withdrawn in `panel/gate.md`).

pass: true
