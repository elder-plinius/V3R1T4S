# Novelty Skeptic Report — `guts-weenie-rule-strong-equilibrium`

context: independent novelty verifier (fresh 2026-12-29 audit)
target_id: guts-weenie-rule-strong-equilibrium
review_utc: 2026-12-29T17:48:50Z

## 1. Primary Status Source Check (Fresh Fetch)
- **Status URL**: `https://arxiv.org/abs/2208.02788`
- **Fetch UTC**: `2026-12-29T17:48:50Z`
- **HTTP Status**: `200` (`sha256: 71b823f742b2169f793170b927efef2a950432e67d0b5cdb5891bf06669e7f91`)
- **Latest Version**: `arXiv:2208.02788v3 [math.OC]` (12 Dec 2022), *Continuous guts poker and numerical optimization of generalized recursive games* by Kevin Buck, Jae Hwan Lee, Jacob Platnick, Aric Wheeler, and Kevin Zumbrun.
- **Incumbent Status**: `Appendix B.1–B.2` analytically prove `n = 2, 3`; `Appendix B.3` tests only a `M = 1,001` numerical grid for `n = 3, 4, 5` and leaves `n >= 4` as an open conjecture (`"We conjecture that this property holds for general n >= 2"`).

## 2. Literature & Repository Audit
- Checked `arXiv:2108.06556v4` (bloc case only) and `arXiv:2412.19855v1` (standard 3-player Guts without Weenie rule); searched 2024–2026 literature for Weenie-rule strong-equilibrium certificates for `n >= 4` and found none.
- Updated `the-record-we-beat/record.md` to cite `Appendix B.1–B.2 (Propositions B.1–B.3 and Corollary B.4)` and the exact paper title.
- Inspected `TROPHY_CASE.md`, `known-knowns/`, and GitHub PRs on `elder-plinius/V3R1T4S`: zero merged or competing entries exist for `guts-weenie-rule-strong-equilibrium`.

pass: true
