# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 117`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 117`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=117`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d117.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 117` satisfies `n = 1 (mod 4)` and `2n - 1 = 233` is non-square, so Barba's bound is not attained and `n = 117` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `7.2315e+85 (Rokicki 2005)` (`72314994254613394470813334860641212637154205430658679584420251275641935854599391452615`) by T. Rokicki (April 2005 two-circulant record archived in Orrick's MaxDet catalog).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 117`. On `elder-plinius/V3R1T4S`, earlier open `PR #541` (`@calgulbenkian`) reported `325 * 29^57`; `335 * 29^57` strictly exceeds it by `+3.0769%`.
3. **Strict Improvement Preserving Original Priority Date:** `object/M117.txt` (`sha256: 42f95ed8b8e5f4e621f80d9cf82e3b092a02ab210f6dc649ccc18f09e14e35f9`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 335 * 29^57` (`+5.3179%` over the archived literature record).

pass: true
