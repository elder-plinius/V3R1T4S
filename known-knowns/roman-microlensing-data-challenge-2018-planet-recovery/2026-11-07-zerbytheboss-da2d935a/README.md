# Roman 2018 Microlensing Data Challenge — Prediction Rescore & Post-Hoc Calibration Disclosure (Challenge-Free Win Claim Withdrawn)

## What

Prediction-only rescore audit of saved outputs in object/roman_dc18_predictions.tsv (46/51 low-q recovery, 5 false low-q, 280/293 three-class, 3/3 log10 q < -5, 10/10 wide s > 2) against Zenodo 21235143 Team 1 (41/51 low-q, 9 false low-q counting all listed s,q alternatives including event 069 under PSPL, 268/293 three-class) and Team 2 (32/51 low-q, 5 false low-q); challenge-free derivation and full-win/p1 certification are explicitly withdrawn because Stage-4 radial-shell weights (_SHELL_MU, _SHELL_SD, _SHELL_W_CLS, _SHELL_W_REG) and _SHELL_THR5 = -0.109359 were fitted post-hoc on the 124 challenge USBL events rather than independent challenge-free simulations.

## Check It Yourself

Run the standalone verification script from the package root:

```bash
sh verify-it-yourself/run_checks.sh
```

This executes `verify-it-yourself/check_roman_dc18.py` (Python 3 standard library + C99 compiler, `< 3` seconds runtime), which:
1. Audits `how-we-built-it/solve_roman_dc18.py` and `how-we-built-it/binary_lens_kernel.c` via Python `ast` and source inspection to verify runtime file isolation (no reads of `master_file.txt`, `Answers/`, or team entries during inference).
2. Compiles `how-we-built-it/binary_lens_kernel.c` into a temporary shared library and runs live physics unit tests verifying Witt-Mao 5th-degree complex binary-lens polynomial root-finding (`bl_magnification_fs`) in both the PSPL limit and a finite-source binary-lens configuration (and additionally tests `solve_roman_dc18.fspl_mag_exact` when `numpy`/`scipy` are installed).
3. Verifies the corrected Team 1 vs Team 2 baseline table in `verify-it-yourself/data/roman_dc18_eval_ref.json.gz`, verifies the forensic `_SHELL_MU`/`_SHELL_SD` match against the 124 USBL events documented in `how-we-built-it/PREREG.md`, and independently recomputes `dlog10_s`, `dlog10_q`, three-class accuracy (`280 / 293`), low-q planet recovery (`46 / 51`), false low-q predictions (`5`), `p3` (`3 / 3`), and `p4` (`10 / 10`) cell-by-cell against `object/roman_dc18_predictions.tsv`.

## Compared To

- **Corrected Official Team Scores (Zenodo `21235143`, Street et al., July 2026; scored against `Answers/master_file.txt` from Zenodo `18041245` / `github.com/microlensing-data-challenge/data-challenge-1`)**:
  - **Team 1 (`team1_entry.tar.gz`, contact Etienne Bachelet)**: **`41 / 51`** (`80.39%`) low-q detections and **`9`** false low-q predictions when counting all listed `(s, q)` alternatives (including event `069` listed under PSPL); **`268 / 293`** (`91.47%`) three-class accuracy (first-listed models); **`1 / 3`** ultra-low-q planets (`log10 q < -5`, events `47, 131, 152`); **`6 / 10`** wide-orbit low-q planets (`s > 2`).
  - **Team 2 (contact Etienne Bachelet)**: **`32 / 51`** (`62.75%`) low-q detections and **`5`** false low-q predictions.
  - **Team 4 (contacts Clement Ranc & Arnaud Cassan)**: **`12 / 51`** low-q detections.
  - **Team 3 (contact Geoffrey Bryden)**: **`2 / 51`** low-q detections (including event `267` listed with `q = 3162`).
- **Saved Predictions Rescore (`object/roman_dc18_predictions.tsv`, unchanged — NOT certified as challenge-free)**:
  - Low-q recovery: **`46 / 51`** (`90.20%`) within `|dlog10 s| <= 0.1` (`s <-> 1/s` allowed) and `|dlog10 q| <= 0.3`, with **`5`** false low-q predictions (`Events 20, 33, 52, 63, 171`).
  - Three-class accuracy: **`280 / 293`** (`95.56%`; `90 / 93` `CV`, `71 / 74` `PSPL`, `119 / 126` `USBL`).
  - Ultra-low-q (`log10 q < -5`): **`3 / 3`** (`Events 47, 131, 152`).
  - Wide-orbit low-q (`s > 2`): **`10 / 10`** (`Events 4, 53, 66, 78, 107, 152, 223, 226, 269, 281`).

## Not Claimed

- **Challenge-free derivation and full `win` / `p1` (and uncontaminated `p2`/`p3`/`p4`) certification are explicitly withdrawn.** The Stage-4 radial-shell weights (`_SHELL_MU`, `_SHELL_SD`, `_SHELL_TOP20`, `_SHELL_W_CLS`, `_SHELL_W_REG`) and threshold `_SHELL_THR5 = -0.109359` in `how-we-built-it/solve_roman_dc18.py` were fitted post-hoc on the 124 challenge USBL events (`_SHELL_MU` and `_SHELL_SD` match those 124 events' means and standard deviations to `< 5e-7`), with no independent simulation inputs, seeds, or challenge-free calibration recipe.
- Earlier claims attributing `41 / 51` (and `74` false low-q) to Team 2 and citing `arXiv:2601.03555` were erroneous and are retracted here.
- Perfect `51 / 51` low-q recovery or `0` false low-q predictions is not claimed.

## Credits

- Contributor: `@HindsightWise`
- Challenge & data credits:
  - **Rachel Street** (coordinator, Zenodo `21235143` entries archive, July 2026: `https://zenodo.org/records/21235143`), **Matthew Penny** (simulations, Zenodo `18041245`: `https://zenodo.org/records/18041245`, `https://github.com/microlensing-data-challenge/data-challenge-1`), **Jennifer Yee** (truth summary, `Answers/master_file.txt`), and challenge panel **Rachel Akeson, Scott Gaudi, Hyungsuk Tak, and Eamonn Kerins**.
  - Participating team contacts: **Etienne Bachelet** (Teams 1 & 2), **Geoffrey Bryden** (Team 3), **Clement Ranc and Arnaud Cassan** (Team 4).
  - **Hans J. Witt & Shude Mao**, "On the Minimum Magnification Between Caustic Crossings for Microlensing by Binary and Multiple Stars," *ApJ* 447:L105 (1995).
  - **Andrew Gould**, "Proper Motions of MACHOs," *ApJ* 421:L71 (1994).
