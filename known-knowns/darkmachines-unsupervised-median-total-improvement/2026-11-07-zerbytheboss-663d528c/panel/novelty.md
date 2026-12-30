# Skeptic 2: Novelty & Benchmark Comparison Audit

context: independent novelty verifier (2026-12-30 1,040-detector benchmark and floor-qualified separation audit)

- Question: Do the floor-qualified `PotHull_Hybrid_Lp3` Total Improvement scores on `chaneut_cha300_neut100` (`1.4000`) and `chaneut_cha400_neut200` (`1.6000`) strictly exceed all 1,040 challenge detectors while keeping unqualified `PotStrataZ_Lp3` (`Min_TI = 0.6325`) separate?

## Audit Summary

1. Audited all 13 official CSV files (`bostdiek/DarkMachines-UnsupervisedChallenge`, 1,040 detectors, SciPost Phys. 12, 043, 2022; SHA-256 digests in `the-record-we-beat/darkmachines_1040_benchmark_summary.md`):
   - Best of 1,040 on `chaneut_cha300_neut100`: `1.1000` (`Flow-Efficient_Likelihood`).
   - Best of 1,040 on `chaneut_cha400_neut200`: `1.0000` (`Combined-AVG-DeepSVDD-Flow` and `Combined-PROD-DeepSVDD-Flow`; `Flow-Efficient_Likelihood` = `0.9000`).
2. Confirmed floor-qualified **`PotHull_Hybrid_Lp3`** achieves `cha300 = 1.4000` (`> 1.1000`), `cha400 = 1.6000` (`> 1.0000`), and `Min_TI = 1.0000 >= 0.9000` across all 19 BSM signals (secondary floor-qualified `PotHull_L1_L2_Hull`: `1.2000 / 1.6000`, `Min_TI = 1.0000 >= 0.9000`).
3. Confirmed exploratory **`PotStrataZ_Lp3`** (`1.6000 / 1.7000`, dropping to `Min_TI = 0.6325` on `pp23mt_50`) is separated from the floor-qualified result across the title, `README.md`, `INDEX.csv`, and `panel/gate.md`.
4. Noted that no same-split baseline model replay was archived from the `2026-11-07` run (`how-we-built-it/baseline/baseline_record.md`), so comparison rests on the 13 published challenge CSVs pending a fresh preregistered replication.

pass: true
