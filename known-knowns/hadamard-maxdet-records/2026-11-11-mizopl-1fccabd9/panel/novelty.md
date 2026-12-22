# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 109`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 109`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=109`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d109.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 109` satisfies `n = 1 (mod 4)` and `2n - 1 = 217` is non-square, so Barba's bound is not attained and `n = 109` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `1.8775e+78 (Rokicki 2005)` (`1877483841834222713683125485573890072927341503771574105042244268774869908324352`) by T. Rokicki (April 2005) and merged V3R1T4S PR #155 (`291 * 27^53`, 2026-10-15).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 109`. On `elder-plinius/V3R1T4S`, merged `PR #155` (`2026-10-15`, `@calgulbenkian`) held `291 * 27^53` and earlier open `PR #540` reported `297 * 27^53`; `309 * 27^53` strictly exceeds both (`+6.1856%` and `+4.0404%`).
3. **Strict Improvement Preserving Original Priority Date:** `object/M109.txt` (`sha256: 1fccabd94b96c84918d52a1b7d1f19073c5e9a096fc63bf93d7896d683926e7a`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 309 * 27^53` (`+19.8565%` over the archived literature record).

pass: true
