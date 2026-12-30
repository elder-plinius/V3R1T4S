# Record We Beat — `guts-weenie-rule-strong-equilibrium`

target_id: guts-weenie-rule-strong-equilibrium
table_url: https://arxiv.org/abs/2208.02788
reverified_utc: 2026-12-30T00:31:05Z
reverified_http_status: 200
reverified_page_sha256: 71b823f742b2169f793170b927efef2a950432e67d0b5cdb5891bf06669e7f91
fetch_time: 2026-10-29T04:46:30Z
http_status: 200
page_sha256: 98bc226513106104ff0b2ee9800c900a8a350746a79b967402854f7efc737b17

## Published Incumbent Status
- Primary Reference: Kevin Buck, Jae Hwan Lee, Jacob Platnick, Aric Wheeler, Kevin Zumbrun, "Continuous guts poker and numerical optimization of generalized recursive games", arXiv:2208.02788v3 [math.OC] (2022), Appendix B.
- Status Source: arXiv:2208.02788v3 page retrieved 2026-10-29T04:46:30Z (HTTP 200).
- Published Record:
  - Appendix B.1–B.2 (Propositions B.1–B.3 and Corollary B.4): Verified symmetric threshold equilibrium resistance analytically for n=2 and n=3.
  - Appendix B.3 explicitly states: "We conjecture that this property holds for general n ≥ 2."
  - Numerical evaluations were performed for n=3, 4, 5, but no proof or exact nonnegativity certificates existed for n >= 4.
- Open Gap: The conjecture min_{t in [0,1]^{n-1}} alpha(3^{-1/(n-1)}, t) >= 0 remained unproven for all n >= 4.
- Resolution: This package establishes exact global algebraic nonnegativity certificates over Q[a] for n=4 (partial win p1) and n=5 (partial win p2), resolving both cases with machine-checkable certificates across all ordering chambers and boundaries.
