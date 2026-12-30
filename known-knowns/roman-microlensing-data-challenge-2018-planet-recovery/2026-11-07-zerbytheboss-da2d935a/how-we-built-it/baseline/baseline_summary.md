# Baseline Reproduction Summary (Corrected Team Attribution)

Official human team submissions in the Zenodo `21235143` archive (`team1_entry.tar.gz` .. `team4_entry.tar.gz`, Street et al., July 2026), scored against `Answers/master_file.txt` (Zenodo `18041245` / `github.com/microlensing-data-challenge/data-challenge-1`) using the target tolerances (`|dlog10 s| <= 0.1` with `s <-> 1/s` allowed, `|dlog10 q| <= 0.3`, listed `q > 1` read as `1/q`):

- **Team 1** (`team1_entry.tar.gz`, contact Etienne Bachelet):
  - **`41 / 51`** (`80.39%`) low-q (`q < 0.03`) planetary events recovered when counting all listed `(s, q)` alternatives (including event `069` listed under PSPL).
  - **`9`** false low-q predictions (events whose true parameters are not `q < 0.03` for which a `q < 0.03` model is listed).
  - **`268 / 293`** (`91.47%`) three-class accuracy (`CV` / `PSPL` / `USBL`) from first-listed models.
  - **`1 / 3`** ultra-low-q planets (`log10 q < -5`, events `47, 131, 152`).
  - **`6 / 10`** wide-orbit low-q planets (`s > 2`).
- **Team 2** (contact Etienne Bachelet): **`32 / 51`** (`62.75%`) low-q detections and **`5`** false low-q predictions.
- **Team 4** (contacts Clement Ranc & Arnaud Cassan): **`12 / 51`** low-q detections.
- **Team 3** (contact Geoffrey Bryden): **`2 / 51`** low-q detections (one of them, event `267`, listed with `q = 3162`).

*Correction note*: Earlier text misattributed `41 / 51` (and `74` false low-q) to Team 2 and cited an unrelated arXiv ID (`arXiv:2601.03555`); both have been corrected to match Zenodo `21235143` and the target specification.
