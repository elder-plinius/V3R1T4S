# Skeptic 2 — Novelty & Baseline Audit (`novelty.md`, `n = 101`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 101`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=101`
- `sources_checked`: `Orrick MaxDet Wayback archive (fullPage.shtml, bounds.html, d101.html), Math-AI-Caltech/hadamard-maxdet, arXiv:2608.22518v3, OEIS A003432, and elder-plinius/V3R1T4S main & PRs (2026-11-10 snapshot)`

## Audit Findings

1. **Primary-Source Attribution & Openness:** Order `n = 101` satisfies `n = 1 (mod 4)` and `2n - 1 = 201` is non-square, so Barba's bound is not attained and `n = 101` is marked open (`??`) in W. P. Orrick's MaxDet catalog. The prior archived literature record is `7110 * 25^48` (`89740816577942302983638241586569761487623964058002457022666931152343750`) by W. P. Orrick & B. Solomon (Dec 2003; *Discrete Math.* 307, 2007).
2. **2026 Literature & `V3R1T4S` Check:** G. Butbaia et al. (`arXiv:2608.22518v3`, Oct 2026, and `Math-AI-Caltech/hadamard-maxdet`) improved only `n = 3 (mod 4)` orders (`51, 103, 107, 111, 115, 119`) and carry no row for `n = 101`.
3. **Strict Improvement Preserving Original Priority Date:** `object/M101.txt` (`sha256: 7a73437f328d439894c0371878c17a9e83e0a93b2c04e0fdf90d8fbb8effc8b4`, originally submitted `2026-11-11` in `PR #1053`) achieves `D_norm = 7626 * 25^48` (`+7.2574%` over the archived literature record).

pass: true
