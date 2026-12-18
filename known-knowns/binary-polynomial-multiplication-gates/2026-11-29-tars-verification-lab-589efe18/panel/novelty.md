# NOVELTY review: binary-polynomial-multiplication-gates n=18 (433 gates)
context: fresh independent subagent (knowledgeWork), given only the claim/ copy and this role brief

Object: object/binpolymult_n18_433.slp (sha256 589efe187f4d1537978fc11c235b3fed1da23936aa4c8502bf5b41d77d66e4d1).
All times are UTC (Europe/Zurich = UTC+1). Every URL was fetched once, with no retries, User-Agent "V3R1T4S-panel-novelty (research; honest client)".

## 1. Status source and bar sources (fetched once each, this review)

| source | URL | fetched (UTC) | HTTP | value for n = 18 |
|---|---|---|---|---|
| NIST list of circuits (bank status_source) | https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits | 2026-11-29T10:58:47Z | 200 (134633 B) | 454 (195 AND, 259 XOR, depth 8, AND-depth 1). Page text: "18 SLP , Graph 195 259 454 8 1" |
| Bernstein m.html | https://binary.cr.yp.to/m.html | 2026-11-29T10:58:47Z | 200 (sha256 prefix cb23dcd6f65dc446, same as in TABLE_RECORD.md) | 456 ("18 456 2000.08 Bernstein") |
| Find-Peralta 2019 Table 5 (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC6774206/ | 2026-11-29T10:58:48Z | 200 | s_CH = 438, s_K = 438 (row "18 438 438 10 9 1"). This matches data/fp2019_table5_extract.txt |
| Peralta CMT page | https://www.cs.yale.edu/homes/peralta/CircuitStuff/CMT.html | 2026-11-29T10:58:48Z | 200 (sha256 prefix 8db7dd6385e40c8b, unchanged) | it only links BinPolMult.tar.gz for n = 18 (its explicit circuits are n = 10, 11, 12, 15) |
| BinPolMult.tar.gz | https://www.cs.yale.edu/homes/peralta/CircuitStuff/BinPolMult.tar.gz | 2026-11-29T10:59:18Z | 200 (sha256 b2b6047c...3cf1c, same as claimed) | s_18_m_1.opt.rem sha256 8f71948e...57f0, the same as published/s_18_m_1.opt.rem. Recounted at 438 |
| De Piccoli-Visconti-Rizzo, ePrint 2018/091 PDF | https://eprint.iacr.org/2018/091.pdf | 2026-11-29T10:57:57Z | **403** (text/html, 5495 B) | not readable this way |
| De Piccoli-Visconti-Rizzo, ePrint landing page (WebFetch) | https://eprint.iacr.org/2018/091 | 2026-11-29 ~10:58Z | 200 | abstract only |
| De Piccoli-Visconti-Rizzo, author-accepted manuscript of the JCEN 10(3) 2020 paper, pp. 197-210, in the Univ. Milano institutional repository (AIR) | https://air.unimi.it/bitstream/2434/640967/2/26_AV_PolynomialProduct.pdf (record https://air.unimi.it/handle/2434/640967) | 2026-11-29T10:58:07Z | 200 (application/pdf, 371310 B, sha256 c99f686c0933275bfb42d090f0ac18fd81131d7761b844097ae31ca3793e148f) | **no entry for n = 18** |
| Calik-Dworkin-Dykas-Peralta, "Searching for best Karatsuba recurrences" (NIST pub 928663) | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928663 | 2026-11-29T11:00:54Z | 200 | Table 2 "New circuit sizes and depths for n = 28 to 99". Nothing for n = 18 |

**De Piccoli-Visconti-Rizzo (MUST-read source).** I read Table 2 from the AIR manuscript with pdftotext. Its caption is "Table 2. Improvements of M(1) - M(128): we apply Three-, Four-, and Five-level Recursion algorithm". Its rows are n = 24 (697), 32 (1148), 40 (1700), 47 (2214), 48 (2238), 63 (3612), 64 (3640), 72 (4510), 79 (5313), 80 (5345), 95 (6978), 96 (7006), 120 (10294), 127 (11277) and 128 (11309). The smallest n it improves is 24, and it gives no value for n = 18.
- The ePrint version's table, as excerpted by the search engine's index of eprint.iacr.org/2018/091.pdf, also starts at n = 24 (702 -> 697).
- I then applied the paper's own concrete F2 recursions to n = 18 with the FP Table 5 values. Inputs: M(3) = 13, M(5) = 41, M(9) = 126, M(10) = 154.
  - (7) M(2n) <= 3M(n) + 7n - 3 at n = 9 gives 3*126 + 60 = **438**. This is exactly the published s_18.
  - (3) M(3n+k) <= M(2n) + 5M(n) + M(k) + 19n + 8k - 8 at n = 5, k = 3 gives 154 + 205 + 13 + 111 = 483.
  - FP/DPVR (6) M(6n) <= 17M(n) + 85n - 29 at n = 3 gives 447.
  - The 7n+k recursion has no admissible (n, k) for 18.
  - Their F4-extension recursions (5) and (18) need M over F4, which no table supplies. The paper itself says (5) "does not perform well for low degrees".
- So DPVR gives nothing below 438 for n = 18. **Bar = 438** (FP 2019 s_K = s_CH = 438, BinPolMult recount 438). 433 < 438 by 5, strictly.

## 2. Literature and code search (last 24 months and older)
These web searches turned up no published or posted value below 438 for n = 18, and no explicit 18-term circuit below 438:
- "binary polynomial multiplication bit operations new upper bounds 2024 2025 straight-line program"
- "polynomial multiplication GF(2) gates circuit ... Peralta Find Cenk 2023-2026 arXiv"
- "new smaller circuits binary polynomial multiplication 2025 2026"
- the DPVR title

Hits checked:
- arXiv 2505.03101 (2025). Asymptotic only.
- Calik-Dworkin-Dykas-Peralta. Gains start at n = 28.
- Springer Math. Notes 2025 (S0001434625605143). Lower bounds only.
- C. Toledo report (2026). About multiplicative complexity of truncated, cyclic and small products, not gate counts for n = 18.
- Wang arXiv 2603.07280 (2026). Lower bounds and a T9 product-count result. Not this cell.
- Swapnil Jain gf2m-circuits (Oct 2026). Field multipliers. The tree has a polynomial multiplier only for 128x128 (multipliers/circuits/M128.slp), and copies of BinPolMult/Bernstein files (bernstein_bbe251/18.gz, peralta_cmt/s_18_m_1.opt.rem). There are no releases, and its two PR titles are about field multipliers.
- usnistgov/Circuits. The last change to data/slp/polymult was 2020-07-24, and `gh api repos/usnistgov/Circuits/releases` returned no releases.
- `gh search code "s_18_m_1"` returned only unrelated finance data.

## 3. V3R1T4S repo (TROPHY_CASE, known-knowns, PRs)
- The local clone is at 738e712 (2026-11-26) and upstream main is at c18901bc (2026-11-28T23:45Z).
- Upstream TROPHY_CASE.md (raw.githubusercontent.com, 2026-11-29T11:00:36Z, HTTP 200, 100 lines) has no line matching polynomial or polymult. The local TROPHY_CASE.md has none either.
- known-knowns/ (local, plus the upstream contents listing): the only related folder is gf2-polymult-8term-25-products. That is a different target (its merged PRs #1096 and #1099 are GF(2^7) field multipliers). No binary-polynomial-multiplication-gates entry exists. The upstream tree has only known-unknowns/algorithms/binary-polynomial-multiplication-gates.md, which is the bank entry.
- `gh pr list -R elder-plinius/V3R1T4S --state all --search binary-polynomial` (and the same with "polynomial multiplication" and "polymult") finds only #658 "[bank] binary-polynomial-multiplication-gates", CLOSED, which is the bank PR and carries no value. There is no claim PR on this target, open or closed, so no unmerged value is relevant.
- `gh release list -R elder-plinius/V3R1T4S` shows no releases.

## 4. Independent correctness and count check (my own checker, mycheck.py in panel-work/novelty)
It is written from scratch, not from check_polymult.py. Monomials are 36-bit masks, XOR is symmetric difference, AND is the pairwise product, and "h = wire" aliases are free.

    object/binpolymult_n18_433.slp          AND 162 XOR 271 total 433 OK unparsed: []
    published/fp_s18_438_converted.slp      AND 162 XOR 276 total 438 OK
    published/nist_Bin-poly-mult-18_454.slp AND 195 XOR 259 total 454 OK
    BinPolMult s_18_m_1.opt.rem (parsed directly, not via rem2slp.py): gates 438 AND 162 correct True

## 5. Trivial edits of published objects (deletion, restriction, propagation, relabelling)
analyse.py and restrict.py (panel-work/novelty) work on wire values. They drop gates whose value is 0, an input, or a duplicate of an earlier value (after constant propagation), then drop gates not needed for any output:
- Seed s_18_m_1 (438) after dead, duplicate and zero removal: **438**, so no gain. Relabelling and reversal symmetry do not change the count.
- Object after the same pass: 433, so it has no slack of its own either.
- Restriction of the larger BinPolMult circuits to an 18-term window (inputs outside the window set to 0, propagated, then dead and duplicate gates removed), best window shown:
  - s_19: 468
  - s_20: 477
  - s_21: 484
  - s_22: 493
  - s_23: 471
  - s_24: 471
  - s_25: 541
  - s_26: 511
  - s_27: 446
  - s_28: 551
  - s_29: 534
  - s_30: 534

  All are at least 446, so none comes near 433.
- Compositions from the published recurrences (section 1) give at least 438. M(17) + 4*17 gives 406 + 68 = 474.

## 6. How much is new vs the seed (named in CLAIM.md: Find-Peralta s_18_m_1.opt.rem, 438)
These are value comparisons of each gate's polynomial:
- Top XOR layer: 72 gates, the same set as the seed.
- AND layer: 162 gates, the same products in the same order.
- Bottom XOR layer: 199 gates in the object vs 204 in the seed. 98 of the 199 values occur in the seed's bottom layer and **101 are new**.
- 332 of 433 gate values occur somewhere in the seed. 282 of 433 lines are the same as a seed gate (same op, same operand values).
- So about 23% of gates (101/433) are new. The whole gain (-5) comes from re-synthesising the 35x162 bottom linear map, 204 -> 199 XORs.

That is a genuine re-optimisation of a linear layer (randomised Paar CSE), not one of the listed trivial edits. The seed is named, as required, and it beats the best that the trivial edits give (438) by 5 gates. CLAIM.md is accurate on all of these numbers.

## 7. Verdict
- The bar for n = 18 is 438 (FP 2019 s_K and s_CH, and the recount of BinPolMult s_18). The other sources are higher: NIST 454 and Bernstein 456.
- DPVR 2020 was read honestly from the authors' institutional-repository manuscript. It has no n = 18 entry, and its recursions give at least 438 for n = 18.
- No 2020-2026 work, repo trophy entry or PR gives anything at or below 433.
- No trivial edit, restriction or composition of a published object reaches 433.
- 433 strictly beats 438. The object is new, but it is derived from the named seed, with about 101 new gate values in the bottom layer.

Caveat: the ePrint PDF itself still returns 403. The DPVR values used here come from the author-accepted manuscript of the JCEN article (AIR UniMi), not the publisher's version of record. Its Table 2 starts at n = 24, as the ePrint excerpt does.
pass: true
