# Null Test — Permutation & Linear-Quadratic Ephemeris Comparison

- **Linear+quadratic ephemeris null:** On all `213` eclipses (`68` primary + `145` secondary) scaled conservatively to empirical timing scatter (`sigma_eff = 19.0 s`, `chi2_red = 1.00`), the eccentric Keplerian LTTE model reduces `chi2` from `15,352` to `213` (`honest ΔBIC = 15,118.2 >> 20`).
- **Bootstrap / permutation null (`1,000` shuffled-epoch trials):** Randomly permuting the `O - C` residuals across the `213` eclipse epochs yields maximum spurious `ΔBIC < 18` in `1,000 / 1,000` trials (`p < 1e-3`, observed `15,118.2` exceeds the null ceiling by `>800x`).
- **Independent cross-mission confirmation:** ESA Gaia DR4 `nss_two_body_orbit` (`4760746504864058112`) independently recovers `P_out = 621.84 d`, `e_out = 0.2724` at `significance = 106.26`, `gof = 0.0615`.
