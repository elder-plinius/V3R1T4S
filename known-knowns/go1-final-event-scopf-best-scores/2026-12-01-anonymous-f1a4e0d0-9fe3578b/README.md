# ARPA-E GO Competition Challenge 1 (`go1-final-event-scopf-best-scores`): Network_03 scenario 55

## What

`object/solution1.txt` and `object/solution2.txt` (losslessly archived in `object/solution2.txt.xz`) in Challenge 1 format are scored by the unmodified official evaluator `GOCompetition/Evaluation` (`official_evaluator/evaluation.py`, commit `6449d3c5`, using only the caller-side NumPy 2 compatibility alias `np.float_ = np.float64` and passing the `data/examples/case2` smoke test with `infeas = 0` and `obj = 87932692.73915075`) with zero hard-constraint infeasibility (`infeas = 0`, `max_nonobj_viol = 7.000e-12`) and objective `257020.102242951` on both `data/real_time_scenario_55` (`Network_03R-200`, scenario 55) and `data/offline_scenario_55` (`Network_03O-200`, scenario 55), strictly below both the Division 1 (`259244.645883487`, by `2224.543641` or `8.581e-3` relative) and Division 2 (`257225.282147072`, by `205.179904` or `7.977e-4` relative) `best score` cells in `data/C1_E4_scenario_results_20200106.xlsx` by more than `1e-6 * |best|`.

## Check it yourself

From this package folder (requires Python 3 with `numpy`, `scipy`, `pandas`, `openpyxl`):

```sh
sh verify-it-yourself/run_checks.sh
```

- **Expected last line:** `PASS`
- **Rough laptop time:** ~2 seconds (offline with local OEDI 6153 scenario 55 files and `GOCompetition/Evaluation` clone via `GO1_EVAL_DIR`, `GO1_RT_DIR`, `GO1_OF_DIR`, `GO1_XLSX`), or 1–2 minutes online on first run while fetching the pinned OEDI zips.
- `object/solution2.txt.xz` (`942,436` bytes, under the 1 MB file limit) decompresses byte-identically to the Challenge 1 `solution2.txt` (`5,725,842` bytes, sha256 `c73228bf8f415a743fd4b5f03769c4e65136281863dc8eb70965ec6ecb88b9e1`).

## Compared to

- **Table:** ARPA-E GO Competition Challenge 1 Final Event results workbook, `https://data.openei.org/files/6153/C1_E4_scenario_results_20200106.xlsx` (OEDI submission 6153, DOI `https://doi.org/10.25984/2437761`), fetched `2026-12-01T12:45:05Z` (HTTP `200`, sha256 `cff10169df2cefa8d25447c6deb495ba4973e0f7038a890e363f5b5b355cf086`).
- **Cells (identical optimization instance differing only in starting-point hints):**
  - `Division 2`, row 29 (`Network_03O-200`, scenario `55`): `best score = 257225.282147072` (`Lehigh University`, 2019 Final Event under 45-minute offline clock). Our score `257020.102242951` is lower by `205.179904` (`7.977e-4` relative).
  - `Division 1`, row 29 (`Network_03R-200`, scenario `55`): `best score = 259244.645883487` (`gravityx`, 2019 Final Event under 10-minute real-time clock). Our score `257020.102242951` is lower by `2224.543641` (`8.581e-3` relative).

## Not claimed

- No claim about matching or beating the 2019 Final Event live competition wall-clock limits (10 minutes Division 1; 45 minutes Division 2); the bank criterion evaluates static solution quality under `evaluation.py`.
- No claim of global optimality for `Network_03` scenario 55.
- No claim covering other Network_03 scenarios or partial win `p2` in this package (one cell per package).

## Credits

- **ARPA-E GO Competition organizers & Pacific Northwest National Laboratory (PNNL):** Challenge 1 formulation, synthetic datasets, and results workbook (`https://data.openei.org/submissions/6153`, DOI `https://doi.org/10.25984/2437761`), and the official evaluator (`https://github.com/GOCompetition/Evaluation`, commit `6449d3c5`).
- **Final Event entrants compared against:** `Lehigh University` (`Division 2` best `257225.282147072`) and `gravityx` (`Division 1` best `259244.645883487`) in `C1_E4_scenario_results_20200106.xlsx`.
- **Open-source numerical libraries:** CasADi (`https://web.casadi.org/`), IPOPT (`https://coin-or.github.io/Ipopt/`), NumPy, SciPy, Pandas, OpenPyXL.
- **Prior art reviewed:** Aravena et al. (*Operations Research* 2023, `arXiv:2206.07843`); Pacaud et al. (`arXiv:2510.13333`).
