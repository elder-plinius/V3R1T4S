# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 81`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 81`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=81`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d81.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 81` satisfies `n = 1 (mod 4)` and `2n - 1 = 161` is non-square, so Barba's bound is not attained and `n = 81` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `196 * 20^39` (`107752139522048000000000000000000000000000000000000000`) by N. Farmakis & S. Kounias (*Discrete Math.* 67, 1987).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 81`.
3. **Strict Improvement Preserving Original Priority Date:** `object/M081.txt` (`sha256: dd273876558a6ffc46574e3e80643bea34597a84151e31d07b76cd15c2adefaf`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 200 * 20^39` (`+2.0408%` over the archived literature record).

pass: true
