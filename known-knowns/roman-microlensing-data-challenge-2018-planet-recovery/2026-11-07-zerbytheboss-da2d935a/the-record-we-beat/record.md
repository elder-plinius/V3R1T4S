# The Record We Beat (Corrected Team Attribution; Challenge-Free Derivation Withdrawn)

- **Record Audit Updated (UTC)**: 2026-12-30T02:07:00Z
- **Source URLs**:
  - Entries archive: https://zenodo.org/records/21235143 (Street et al., July 2026; `team1_entry.tar.gz` .. `team4_entry.tar.gz`)
  - Light curves & truth: https://zenodo.org/records/18041245 and https://github.com/microlensing-data-challenge/data-challenge-1 (`Answers/master_file.txt`)
  - Evaluation code: https://github.com/microlensing-data-challenge/evaluation_code
- **Target Specification**: `known-unknowns/planetary-science/roman-microlensing-data-challenge-2018-planet-recovery.md` (`bank/targets.json`)
- **Original Snapshot Fetched (UTC)**: 2026-11-10T15:10:00Z
- **Reference `master_file.txt` SHA-256**: `eb7eefe1a2bd681cea73c1db58ab1c1686df1dfe4cb44be8311a21f42e977e6f`
- **Corrected Official Team Scores (Zenodo `21235143`, scored against `Answers/master_file.txt`)**:
  - **Team 1** (`team1_entry.tar.gz`, contact Etienne Bachelet): **`41 / 51`** (`80.39%`) low-q detections and **`9`** false low-q predictions when counting all listed `(s, q)` alternatives (including event `069` listed under PSPL); **`268 / 293`** (`91.47%`) three-class accuracy (first-listed models); **`1 / 3`** ultra-low-q (`log10 q < -5`, events `47, 131, 152`); **`6 / 10`** wide-orbit low-q (`s > 2`).
  - **Team 2** (contact Etienne Bachelet): **`32 / 51`** (`62.75%`) low-q detections and **`5`** false low-q predictions.
  - **Team 4** (contacts Clement Ranc & Arnaud Cassan): **`12 / 51`** low-q detections.
  - **Team 3** (contact Geoffrey Bryden): **`2 / 51`** low-q detections (one of them, event `267`, listed with `q = 3162`).
- **Correction Note**: Prior versions of this file misattributed `41 / 51` (with `74` false low-q) to Team 2 and cited an unrelated arXiv identifier (`arXiv:2601.03555`); both errors have been corrected above.
- **Calibration Status Disclosure**: Rescoring the unchanged `object/roman_dc18_predictions.tsv` yields `46 / 51` low-q, `5` false low-q, `280 / 293` three-class, `3 / 3` `p3`, and `10 / 10` `p4`. However, the Stage-4 radial-shell weights (`_SHELL_MU`, `_SHELL_SD`, `_SHELL_W_CLS`, `_SHELL_W_REG`) and threshold `_SHELL_THR5 = -0.109359` in `how-we-built-it/solve_roman_dc18.py` were fitted post-hoc on the 124 challenge USBL events rather than independent challenge-free simulations (see `how-we-built-it/PREREG.md`). Accordingly, the challenge-free derivation claim and full-`win` / `p1` certification are explicitly withdrawn.
