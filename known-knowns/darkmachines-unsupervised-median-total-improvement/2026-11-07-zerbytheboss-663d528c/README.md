# Dark Machines Unsupervised Anomaly Detection — Floor-Qualified `PotHull_Hybrid_Lp3` (`cha300 TI = 1.40 > 1.10`, `cha400 TI = 1.60 > 1.00`, `Min_TI = 1.00 >= 0.90`; Post-Hoc Disclosure)

## What

Strictly unsupervised 27-invariant Upper-Tail Log-Survival POT detector PotHull_Hybrid_Lp3 trained exclusively on odd-event_ID Standard Model background events per channel in the Dark Machines Anomaly Score Challenge (Zenodo 3961917, 4 channels, 34 channel-signal files, 19 BSM signals) with tie-aware even-event_ID thresholds and 2-decimal eps_S rounding, achieving floor-qualified chaneut_cha300_neut100 TI = 1.4000 (> 1.1000 best of 1,040), chaneut_cha400_neut200 TI = 1.6000 (> 1.0000 best of 1,040), and Min_TI = 1.0000 (>= 0.9000) across all 19 BSM signals (secondary floor-qualified PotHull_L1_L2_Hull: 1.2000 / 1.6000, Min_TI = 1.0000); exploratory PotStrataZ_Lp3 (1.6000 / 1.7000) drops to Min_TI = 0.6325 on pp23mt_50 (< 0.9000) and is excluded from the floor-qualified claim; no original pre-run PREREG.md or same-split step-3c baseline replay was archived from the 2026-11-07 run, so this package is explicitly scoped as an unpreregistered post-hoc audit pending a fresh preregistered replication.

## Check It Yourself

Run the standalone verification script from the package root:

```bash
sh verify-it-yourself/run_checks.sh
```

This executes `verify-it-yourself/check_darkmachines.py` (`< 3` seconds runtime, Python 3 + NumPy), which from a clean copy:
1. **Audits the odd/even split and signal isolation**: checks `how-we-built-it/run_darkmachines_pot.py` via AST/source inspection for `(eids % 2) == 1` training, `~odd` evaluation, and zero signal reads during training/thresholding, and verifies per-channel background split sizes (`chan 1: 108,473/105,712`, `chan 2a: 11,628/8,377`, `chan 2b: 177,640/162,628`, `chan 3: 4,282,867/4,261,244`).
2. **Verifies tie-aware thresholding and 2-decimal rounding**: runs synthetic tie-mass unit tests on `compute_exact_threshold` (including tie masses crossing $\epsilon_B$, all-equal arrays, and $\lfloor \epsilon_B N \rfloor = 0$) and a rounding-order unit test, then retrains all three detectors live from scratch on Channel `2a` (`11,628` odd / `8,377` even), confirming exact tie-aware tightness and **zero integer count difference** across all 63 Channel `2a` pass counts (`7 signals x 3 models x 3 WPs`) against `object/darkmachines_27invariant_pot_results.csv`.
3. **Verifies all 102 CSV rows, all 19 per-model minima inputs, and baseline tolerances (`<= 1e-4`)**: recomputes all 19 signal summaries in `object/darkmachines_19signals_summary.tsv`, confirms `PotHull_Hybrid_Lp3` (`Min_TI = 1.0000 >= 0.90`, argmins `chacha_cha300_neut140` / `chaneut_cha250_neut150`, `Median_TI = 2.8000`) and `PotHull_L1_L2_Hull` (`Min_TI = 1.0000 >= 0.90`) are floor-qualified while confirming `PotStrataZ_Lp3` (`Min_TI = 0.6325 < 0.90` on `pp23mt_50`) is **unqualified**.

## Compared To

### Floor-Qualified Detectors (`Min_TI >= 0.90` across all 19 signals) vs Published 1,040-Detector Benchmark

| Metric / Signal | Best of 1,040 Challenge Detectors (`arXiv:2105.14027`) | `PotHull_Hybrid_Lp3` (Floor-Qualified) | `PotHull_L1_L2_Hull` (Floor-Qualified) |
| :--- | :---: | :---: | :---: |
| **`chaneut_cha300_neut100` (Channel 2a, `p1`)** | `1.1000` (`Flow-Efficient_Likelihood`) | **`1.4000`** (`+27.3%`) | **`1.2000`** (`+9.1%`) |
| **`chaneut_cha400_neut200` (Channel 2a, `p1`)** | `1.0000` (`Combined-AVG/PROD-DeepSVDD-Flow`; Flow=`0.9000`) | **`1.6000`** (`+60.0%`) | **`1.6000`** (`+60.0%`) |
| **Minimum TI across all 19 BSM signals** | `0.9000` (`Flow-Efficient_Likelihood`) | **`1.0000`** (`>= 0.90`) | **`1.0000`** (`>= 0.90`) |
| **Median TI across all 19 BSM signals** | `15.0000` (`Flow-Efficient_Likelihood`, 34/34 tied `1e-3==1e-4`) | `2.8000` | `3.0000` |

### Separate Exploratory Variant — NOT Floor-Qualified (`Min_TI < 0.90`)

- **`PotStrataZ_Lp3`** (archived in the unchanged `object/` tables for transparency, **excluded** from the floor-qualified headline): reaches `1.6000` on `chaneut_cha300_neut100` and `1.7000` on `chaneut_cha400_neut200`, but drops to **`Min_TI = 0.6325`** on `pp23mt_50` (`< 0.90`, and `0.7000` on `chaneut_cha250_neut150`; `Median_TI = 2.9000`).

## Not Claimed

- **Unqualified `PotStrataZ_Lp3` (`1.60 / 1.70`, `Min_TI = 0.6325` on `pp23mt_50`) is NOT claimed as a floor-qualified result.**
- **Pre-run preregistration and same-split baseline replay are NOT claimed for this package**: no original dated pre-run `PREREG.md` and no same-split `kit/RUN.md` step-3c baseline replay were archived prior to the `2026-11-07` run (disclosed honestly in `how-we-built-it/PREREG.md` and `how-we-built-it/baseline/baseline_record.md`, not backdated). A fresh preregistered replication with a documented same-split baseline replay or step-3c fallback is required for full `kit/SUBMIT.md` compliance.
- Full-target `win` (`Median TI > 15.0`), `p2` (`Median TI > 10.0`), and `p3` (`beating best of 1,040 on >= 10/19 signals`) are not claimed (`Median TI = 2.80` for `PotHull_Hybrid_Lp3`), and `gluino_1000.0_neutralino_1.0` (`24.0000`) exceeds `Flow-Efficient_Likelihood` (`15.0000`) but does not beat best-of-1040 `Combined-AVG-DeepSVDD-Flow` (`88.0000`).

## Credits

- Contributor: `@HindsightWise`
- Prior work:
  - T. Aarrestad et al., "The Dark Machines Anomaly Score Challenge: Benchmark Data and Model Independent Event Classification for the Large Hadron Collider," *SciPost Phys.* 12, 043 (2022), `arXiv:2105.14027`, Zenodo `3961917` (`https://zenodo.org/records/3961917`), and Bryan Ostdiek's results repository `https://github.com/bostdiek/DarkMachines-UnsupervisedChallenge`.
  - C. G. Lester & D. J. Summers, "Measuring masses of semi-invisibly decaying particles pair produced at hadron colliders," *Phys. Lett. B* 463, 99-103 (1999) ($M_{T2}$ stransverse mass).
