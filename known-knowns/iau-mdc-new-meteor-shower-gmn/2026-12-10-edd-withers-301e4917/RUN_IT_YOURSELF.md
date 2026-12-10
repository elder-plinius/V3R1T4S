# Run It Yourself

## 1. Offline verification of the saved 29-member cluster (< 1 s)

```sh
sh verify-it-yourself/run_checks.sh
```

Expected final output line: `PASS`.

## 2. Full reproduction from public GMN & live IAU MDC archives (~5 min)

1. Download `https://globalmeteornetwork.org/data/traj_summary_data/traj_summary_yearly_2026.txt` and `https://www.ta3.sk/IAUC22DB/MDC2022/Etc/streamfulldata2026.txt`.
2. Verify each of the 29 trajectory IDs in `object/cluster_2026_members.csv` matches verbatim in `traj_summary_yearly_2026.txt` (`IAU No = -1`).
3. Re-run `how-we-built-it/scan_gmn_2026.py` (requires Python 3.11+, `numpy`, `scipy`) or write an independent `D_SH` & Li & Ma (1983) script against `traj_summary_yearly_2026.txt` and `traj_summary_yearly_2024.txt`.
