# Novelty Skeptic Report — `hard-core-entropy-square-honeycomb-digits`

context: independent literature and OEIS desk audit (novelty-audit-2026-12-29-1da33b1d)
target_id: hard-core-entropy-square-honeycomb-digits
review_utc: 2026-12-29T18:15:00Z

## Novelty & Literature Audit

1. **Live Status Verification**:
   - Status Source URL: `https://oeis.org/A085850`
   - Canonical Page SHA-256: `afce68df28d781dc201cc3614014e35c7e69c64c1fbb9be4d1ef109181077447` (HTTP 200, fetched `2026-10-29T02:41:00Z`).
   - Related Sequence: `https://oeis.org/A006506`
   - Canonical Page SHA-256: `9a0912ed558c79b63c110f71b780a92547e78d4fe38c8f8053fa35df8a821880` (HTTP 200).
   - Live OEIS A085850 DATA records 40 fractional digits (41 significant digits): `1.5030480824753322643220663294755536893857`.
   - Rodney J. Baxter (1999, `cond-mat/9811264`) published 43 fractional digits (`1.5030480824753322643220663294755536893857810`), flagging the final three digits `810` as uncertain.

2. **Digits Confirmation and Scope Boundaries**:
   - Resolves Baxter's (1999) open uncertainty by confirming fractional digits 41–43 are `8, 1, 0` across three independent high-precision solvers (`p3`).
   - Delivers 64 fractional digits (65 total significant digits including the leading `1`):
     `1.5030480824753322643220663294755536893857810386103050620281017359`
     extending 24 fractional digits beyond the live 40-fractional-digit OEIS A085850 entry.
   - Partial win `p1` (rigorous 20-decimal enclosure) is explicitly NOT claimed because the width-16..20 Collatz-Wielandt enclosures span $2.50 \times 10^{-7}$ and $9.01 \times 10^{-8}$.

3. **Repository & Conflict Check**:
   - `TROPHY_CASE.md` and `known-knowns/` contain no prior accepted package for `hard-core-entropy-square-honeycomb-digits`.

pass: true
