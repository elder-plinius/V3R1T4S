# Null Tests & Weather/Geometry Controls

## 1. Initial Weather-Normalised Sideband Bootstrap (1,000 trials)
- 2026 ON (5 deg solar longitude) vs 60 deg sideband, Southern Hemisphere (`Dec < -20 deg`) exposure control:
  - Observed: `22 / 1,146` (`191.97` per 10k) vs sideband `51 / 17,530` (`29.09` per 10k), expected `3.33`, `Z = 10.24 sigma`.
  - 1,000 random 5-day sideband draws: beat `1,000 / 1,000` (max null rate `94.34` per 10k).

## 2. Independent Skeptic 2 Controls (2,000 trials, exact Li & Ma 1983, SCP-wrapping full ON window)
- Full 2026 ON window (`sol in [212.75, 220.75]`, `D_SH < 0.10`): `N_on = 46` vs `N_off = 137` across 8 shifted-node sidebands:
  - Total SH (`LatBeg < 0`) normalized Li & Ma: `S = 6.73 sigma` (`6.82 sigma` around recomputed median).
  - Velocity-disjoint SCP exposure (`Dec < -75 deg`, `Vg < 12 or > 24 km/s`): `S = 8.60 sigma` (`Dec < -60 deg`: `5.85 sigma`).
  - 2,000-trial shuffled-solar-longitude bootstrap (clean sideband pool): `0 / 2,000 >= 46`, `Z = 8.27 sigma` (signal-inclusive: `0 / 2,000`, `Z = 7.39 sigma`).
- Strict multi-station subset (`nstat >= 3`, `N_on = 30`): SH-normalized Li & Ma `S = 6.07 sigma`; 2,000-trial bootstrap `0 / 2,000`, `Z = 7.95 sigma`.
- 2024 recurrence (`traj_summary_yearly_2024.txt`, 705,964 rows): `N_on = 61` (`36` with `nstat >= 3`), SH-normalized Li & Ma `S = 6.56 sigma` (`5.30 sigma` at `nstat >= 3`), `D_SH(2024 mean, 2026 mean) = 0.01510`.

## 3. 2025 Quiet-Year Check (`traj_summary_yearly_2025.txt`, 966,072 rows streamed in memory)
- 5-deg ON window (`sol = 216.4 +- 2.5 deg`): `6 / 1,288` SH meteors (`5` with `D_SH < 0.10`) vs sideband `55 / 17,788` (expected `3.98`), `Z = 1.01 sigma` — quiet off-year.
