# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 105`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 105`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=105`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d105.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 105` satisfies `n = 1 (mod 4)` and `2n - 1 = 209` is non-square, so Barba's bound is not attained and `n = 105` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `3.8474e+74 (Rokicki 2005)` (`384743747284587846942188483608583600735563257274079045682562818122226665625`) by T. Rokicki (April 2005 two-circulant record archived in Orrick's MaxDet catalog).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 105`. On `elder-plinius/V3R1T4S`, earlier open `PR #539` (`@calgulbenkian`) reported `7202 * 26^50`; `7413 * 26^50` strictly exceeds it by `+2.9297%`.
3. **Strict Improvement Preserving Original Priority Date:** `object/M105.txt` (`sha256: c6c7e3d360076fdccb389c5c77f4512d5035fbdbc6f4773178f4609370c69e4d`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 7413 * 26^50` (`+8.0164%` over the archived literature record).

pass: true
