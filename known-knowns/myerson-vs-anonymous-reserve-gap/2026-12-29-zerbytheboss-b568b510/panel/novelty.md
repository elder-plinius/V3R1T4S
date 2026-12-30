# Novelty Skeptic Report — `myerson-vs-anonymous-reserve-gap`

context: independent novelty verifier (fresh 2026-12-29 audit)
target_id: myerson-vs-anonymous-reserve-gap
review_utc: 2026-12-29T17:48:58Z

## 1. Primary Source & Literature Audit (Fresh Fetch)
Fetched both primary arXiv status pages directly (`HTTP 200`):
- **Status source**: `https://arxiv.org/abs/2411.03583`
  - `fetch_utc`: `2026-12-29T17:48:58Z`, `http_status`: `200`, `sha256`: `4c7f1379255a1828871f699459c8d7660df28258252add7ae72145dbe6ab8116`
  - **Title & version**: *"Beyond Regularity: Simple versus Optimal Mechanisms, Revisited"* by Yiding Feng and Yaonan Jin (`arXiv:2411.03583v1`, submitted 2024-11-06).
  - **Verified content**: Table 1, Result 3, and Theorem 7 report `C^{SPABOUR}_{BOM} in [0.3817, 0.4630]` for asymmetric regular buyers (upper end `0.4630` inherited from JLTX Theorem 3) and `[0.2770, 0.4630]` for asymmetric quasi-regular buyers, explicitly stating that the exact regular bound remains open.
- **Incumbent source**: `https://arxiv.org/abs/1804.00480`
  - `fetch_utc`: `2026-12-29T17:48:58Z`, `http_status`: `200`, `sha256`: `bdc30c6ffb4d9a58427d0513a840ba58843e2ade40bac783e5ff81eac719ba17`
  - **Title & version**: *"Tight Revenue Gaps among Simple Mechanisms"* by Yaonan Jin, Pinyan Lu, Zhihao Gavin Tang, and Tao Xiao (SODA 2019; `arXiv:1804.00480v2`, 2020-01-22).
  - **Verified content**: Theorem 3 constructs a 4-buyer numerical triangular instance with `AR ~ 1.0000` and `OPT ~ 2.1596`.
- **24-month literature search (2024–2026)**: Queried arXiv and web search; no published work improves the asymmetric regular `OPT/AR` lower bound beyond JLTX's `2.1596` (or `2.16309683042`).

## 2. Repository, `TROPHY_CASE.md`, and Package Check
- Inspected `TROPHY_CASE.md` and `known-knowns/`: zero merged or competing entries exist for `myerson-vs-anonymous-reserve-gap`.
- `the-record-we-beat/RECORD.md` updated to cite the exact verbatim arXiv paper titles.
- The certified 5-buyer rational regular instance (`OPT/AR = 108154841521/50000000000 = 2.16309683042`) strictly exceeds both the published JLTX numerical incumbent (`2.1596`) and the bank separation bar (`2.1600`).

pass: true
