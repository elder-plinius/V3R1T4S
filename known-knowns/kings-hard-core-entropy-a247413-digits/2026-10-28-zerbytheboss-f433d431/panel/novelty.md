# Novelty Skeptic Report — `kings-hard-core-entropy-a247413-digits`

context: independent literature and OEIS desk audit (novelty-audit-2026-12-29-f433d431)
target_id: kings-hard-core-entropy-a247413-digits
review_utc: 2026-12-29T17:15:00Z

## Novelty & Literature Audit

1. **Live Status Verification**:
   - Status Source URL: `https://oeis.org/A247413`
   - Canonical Page SHA-256: `c1abba56516d1f3abdc2bddffcda5a2a7a1d7bf49942a953aed124ad861bcdf5` (HTTP 200, fetched `2026-10-28T22:26:00Z`).
   - Text Data SHA-256: `a00c2171a759f4b3b082153c48332f74e0d27f1cf0e8d84714e2ceba3f82b3eb` (HTTP 200).
   - Live OEIS A247413 DATA records 26 digits: `1,3,4,2,6,4,3,9,5,1,1,2,4,6,0,1,2,9,7,8,5,1,7,3,0,1` (updated October 18, 2026 by Anzal Abidi).
   - Prior published literature: Kai Liang (*Independent Set Enumeration in King Graphs by Tensor Network Contractions*, arXiv:2505.12776v2, added to OEIS October 24, 2025) reported 18 digits (`1.34264395112460129`).

2. **Target Decimals Requirement**:
   - Success criterion specifies $D \ge (\text{number of terms in A247413 DATA}) + 4 = 26 + 4 = 30$.
   - This submission delivers 36 fractional digits (`1.342643951124601297851730161875740395`, stored to 37 fractional digits ending in `7`), extending 10 digits beyond the live 26-digit OEIS entry and 18 digits beyond Kai Liang's published 18-digit value.

3. **Scope Boundary (`p1` Dropped)**:
   - Partial win `p1` (rigorous 12-decimal enclosure) is explicitly NOT claimed because the width-20/24 Collatz-Wielandt interval spans $1.10 \times 10^{-7}$ (6 shared decimal places).

4. **Repository & Conflict Check**:
   - `TROPHY_CASE.md` and `known-knowns/` contain no prior accepted package for `kings-hard-core-entropy-a247413-digits`.

pass: true
