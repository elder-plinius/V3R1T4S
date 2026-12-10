# Pre-registration — `iau-mdc-new-meteor-shower-gmn`

- **Target:** Public Global Meteor Network yearly trajectory summaries (`traj_summary_yearly_2026.txt`, cross-checked against `2024` and `2025`) vs complete live IAU MDC `streamfulldata2026.txt`.
- **Quality cuts frozen before scanning:** `IAU No == -1`, `Qc >= 10 deg`, `MedianFitErr <= 180 arcsec`, `nstat >= 2`, `0 < q < 1.2 AU`, `0 <= e < 1.15`, `5 <= Vg <= 75 km/s`, deduplication window `> 2 s`.
- **Acceptance thresholds (verbatim from bank):** `>= 15` distinct meteors, `D_SH < 0.10` to cluster median, `D_SH >= 0.20` and radiant separation `> 5 deg` (at `+-5 deg` solar longitude) to EVERY entry in live `streamfulldata2026.txt`, `> 5 sigma` over weather-normalised sporadic background and `>= 400` null bootstrap trials, `>= 3` stations in `>= 2` countries, zero prior reports in eMeteorNews/WGN/arXiv/CBET.
