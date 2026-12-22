# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 93`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 93`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=93`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d93.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 93` satisfies `n = 1 (mod 4)` and `2n - 1 = 185` is non-square, so Barba's bound is not attained and `n = 93` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `239 * 23^45` (`4530545764797772467125412055473257402652070190439124366323586777`) by W. P. Orrick & B. Solomon (Dec 2003; *Discrete Math.* 307, 2007).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 93`.
3. **Strict Improvement Preserving Original Priority Date:** `object/M093.txt` (`sha256: cc421e742b8cbab33385f5a449fa77b6162eba44a4901457af757e3722461c1e`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 243 * 23^45` (`+1.6736%` over the archived literature record).

pass: true
