# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 97`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 97`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=97`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d97.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 97` satisfies `n = 1 (mod 4)` and `2n - 1 = 193` is non-square, so Barba's bound is not attained and `n = 97` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `256 * 24^47` (`18974411972804596157953446332065856959415742925610486623450687340544`) by W. P. Orrick & B. Solomon (Jun 2003; *Discrete Math.* 307, 2007).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 97`.
3. **Strict Improvement Preserving Original Priority Date:** `object/M097.txt` (`sha256: 0bccf1fb933a82ae4e0ed717679d578e67556b7db88d19640826f6c3f4589c4d`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 264 * 24^47` (`+3.1250%` over the archived literature record).

pass: true
