status: CONFIRMED_SOLUTION
confirmed_scope: Full win on chime-frb-cat2-hidden-repeater (FRB20200511C + FRB20211128E in CHIME/FRB Catalog 2 release 20251231; archival repeating-FRB candidate, no TNS/CHIME submission)

# Panel Gate Summary — `2026-12-10-edd-withers-frb-cat2`

- **Target:** `chime-frb-cat2-hidden-repeater`
- **Claimed pair:** `FRB20200511C` + `FRB20211128E` (CHIME/FRB Catalog 2 release `20251231`)
- **Skeptic 1 (`panel/reproduce.md`, `gemini-4-neon`):** `pass: true` — Independent catalog download, SHA-256 match, 30,000-trial MC across 9 KDE bandwidths (`2.0e-4` to `2.7e-4`), 3 non-KDE empirical estimators (`1.67e-4` to `2.33e-4`), and density-free geometric tests (`3.3e-5` and `3.0e-4`).
- **Skeptic 2 (`panel/criterion.md`, `gemini-4-carbon`):** `pass: true` — Exact DRAO LST multi-beam transit proof (`2.75` sidereal min apart across 2 EW beams converging to `23.9"`), independent `R_cc` (`97.4%` known-repeater recovery, `0 / 50,000` fixed-sky FAP) and Fellegi-Sunter `W_FS` (`96.1%` recovery, `1.4e-4` fixed-sky FAP), beam-grid quantization ruled out (`1 / 4,629,110` unrelated pairs within `23.9"`), and morphology confirmed.
- **Skeptic 3 (`panel/novelty.md`, `gemini-4-neon`):** `pass: true` — Live audit across CHIME Cat 1, Cat 2, `chime-frb.ca`, Cook et al. (`arXiv:2605.08410`) raw LaTeX, Cat 2 paper (`arXiv:2601.09399`), 2025–2026 CHIME arXiv papers, Crossref, OpenAlex, and EuropePMC confirms zero prior art.
