# The table value compared against

- URL: https://arxiv.org/abs/2503.17389 (status page; Table I and eq. (14) are in the v1 PDF, https://arxiv.org/pdf/2503.17389v1)
- Live NOVELTY skeptic fetch: `2026-12-30T23:41:08Z` (`date -u`), HTTP `200`, one plain request (`curl -A "V3R1T4S-novelty-skeptic/1.0"`, no retries).
- Selected HTTP response headers:
  - `HTTP/2 200`
  - `date: Wed, 30 Dec 2026 23:41:09 GMT`
  - `last-modified: Mon, 24 Aug 2026 21:09:46 GMT`
  - `content-type: text/html; charset=utf-8`
  - `content-length: 40029`
- Saved HTML page `sha256`: `426c8337ecf2b47709d0c4b9a57c48fea50d971025a0c26afb722533eed551c6`
- Submission history on live page: `[v1] Mon, 17 Mar 2025 20:02:53 UTC (28 KB)` only (no `v2`, no journal reference).
- Extracted cell (`arXiv:2503.17389v1`, Table I, p. 30): `dt-mu (1,1)`, `N = 3842`: `"-0.4819915 2652986 49455"` = `-0.4819915265298649455` m.a.u. (exact eq. (14) masses, p. 11: `m_mu = 206.7682830`, `M_d = 3670.48296788`, `M_t = 5496.92153573` `m_e`).
- Main criterion bar: strictly lower than `-0.4819915265298649455` by at least `1e-19` (`<= -0.4819915265298649456`).
- Certified here: `lambda_2 in [-0.4820, -0.48199152652986526388557363823427076330706765115943 + 6.06e-52]`, strictly below Table I by `3.183856e-16` m.a.u. (`3,183.9x` the required margin).
