# Pre-Registration (`chime-frb-cat2-hidden-repeater`)

- **Target:** `chime-frb-cat2-hidden-repeater` (full win)
- **Dataset:** Public CHIME/FRB Catalog 2 release `20251231` (`chimefrbcat2.csv`, SHA-256 `5108ada779d279a2547d9f9e73ae25bfdd40d8496d6ba7255ec29c6629057a48`).
- **Selection:** Unique primary bursts (`sub_num == 0`), `sidelobe_flag == 0`, `excluded_flag == 0`, empty `repeater_name`, finite positive `ra_err`, `dec_err`, and finite non-negative `dm_fitb_err` (`N = 3,187` one-offs, `5,076,891` pairs).
- **Criteria:** (1) `|ΔRA * cos(Dec)| <= 1.96 * hypot(ra_err1, ra_err2)` and `|ΔDec| <= 1.96 * hypot(dec_err1, dec_err2)`; (2) `|Δdm_fitb| <= 1.96 * hypot(dm_err1, dm_err2) + 2.0 pc/cm^3`; (3) post-trials chance-coincidence `FAP < 1e-3` via full-catalog shuffled-sky Monte Carlo (`>= 20,000` trials, preserving CHIME's declination exposure distribution while drawing uniform RA and permuting DM); (4) absent from CHIME Catalog 2, Catalog 1, Cook et al. (`arXiv:2605.08410`), and live arXiv/literature.
- **Primary Statistic:** Parameter-free 3D Gaussian pairwise Bayes factor `log B` weighted by empirical catalog background densities `p_sky(Dec)` and `p(DM)`, cross-checked against independent non-KDE density estimators, empirical `R_cc`, Fellegi-Sunter `W_FS`, and fixed-sky `DM_exc` permutation tests.
