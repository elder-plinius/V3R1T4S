# Run It Yourself

## 1. Quick Self-Contained Verification (`< 3` seconds)
From the package root directory, run:
```bash
sh verify-it-yourself/run_checks.sh
```
This script (Python 3 + NumPy):
1. Audits `how-we-built-it/run_darkmachines_pot.py` for the odd/even `event_ID` background split and zero signal reads during training/thresholding, and verifies all 4 channels' background split sizes in `verify-it-yourself/data/other_channels_eval_ref.json.gz`.
2. Runs synthetic unit tests on tie-aware thresholding (`compute_exact_threshold`, verifying tied scores count as passing and boundary tie masses step strictly upward) and 2-decimal `eps_S` rounding order.
3. Retrains `PotHull_Hybrid_Lp3`, `PotHull_L1_L2_Hull`, and exploratory `PotStrataZ_Lp3` live from scratch on the `11,628` odd-`event_ID` Channel `2a` SM background events (`chan2a_bg_odd.npz`), calibrates exact tie-aware thresholds on `8,377` even-`event_ID` SM background events (`chan2a_bg_even.npz`), and confirms **zero integer count difference** across all 63 Channel `2a` pass counts (`7 signals x 3 models x 3 working points`) against `object/darkmachines_27invariant_pot_results.csv`.
4. Audits all 102 CSV rows, all 19 per-model minima inputs in `object/darkmachines_19signals_summary.tsv`, and baseline reference tolerances (`<= 1e-4`), verifying floor-qualified `PotHull_Hybrid_Lp3` (`cha300 = 1.40 > 1.10`, `cha400 = 1.60 > 1.00`, `Min_TI = 1.00 >= 0.90`) separately from unqualified `PotStrataZ_Lp3` (`Min_TI = 0.6325 < 0.90` on `pp23mt_50`), printing `PASS` at exit code `0`.

## 2. Full End-to-End Reproduction From Raw Zenodo 3961917 CSVs
To re-run all 4 channels (`chan1`, `chan2a`, `chan2b`, `chan3`, 8.5M background events total) from the raw Zenodo 3961917 archive (`Unsupervised_DarkMachines.tar.gz`):
```bash
cc -O3 how-we-built-it/dm_featurize.c -lm -o dm_featurize
# Featurize each CSV into binary cache per channel, then run:
python3 how-we-built-it/run_darkmachines_pot.py --cache-dir /path/to/cache
```
