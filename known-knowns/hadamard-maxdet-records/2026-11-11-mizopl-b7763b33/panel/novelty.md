# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 89`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 89`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=89`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d89.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 89` satisfies `n = 1 (mod 4)` and `2n - 1 = 177` is non-square, so Barba's bound is not attained and `n = 89` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `220 * 22^43` (`1165729954414365496202893614947911393918604879059221018050560`) by N. Farmakis & S. Kounias (*Discrete Math.* 67, 1987; no explicit 89 x 89 matrix archived in Orrick's catalog).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 89`.
3. **Strict Improvement Preserving Original Priority Date:** `object/M089.txt` (`sha256: b7763b3336d5852105538221d915399dbefdec36b02b5c569bcd076af8a63ec6`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 226 * 22^43` (`+2.7273%` over the archived literature record).

pass: true
