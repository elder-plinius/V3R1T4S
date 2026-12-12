# CRITERION review: binary-polynomial-multiplication-gates n=18 (433 gates)
context: fresh independent subagent (knowledgeWork), given only the claim/ copy and this role brief
confirmed_scope: The straight-line program object/binpolymult_n18_433.slp (sha256 589efe187f4d1537978fc11c235b3fed1da23936aa4c8502bf5b41d77d66e4d1) uses only two-input AND and XOR gates with no constants, computes all 35 coefficients h0..h34 of the product of two 18-term polynomials over GF(2) exactly (symbolic check), and has 433 gates (162 AND + 271 XOR), strictly fewer than 438, the smallest n = 18 value found in the bank's listed sources and in the later literature checked here.

Read: claim/ (CLAIM.md, TABLE_RECORD.md, REPRODUCE.md, check_polymult.py, object/, published/, data/), the bank entry
(bank/targets.json and known-unknowns/algorithms/binary-polynomial-multiplication-gates.md) and kit/RULES.md, kit/RUN.md
in the public repo, and public sources. Scratch files (independent checker, a negative control, fetched PDFs) are in the
reviewer's work folder outside claim/. claim/ was not edited.

## 1. Criterion text
CLAIM.md quotes the success criterion and verification method; I compared them with the bank entry (repo HEAD
738e7124, 2026-11-26) and they match word for word. Clauses, and how each one is met:

| clause | finding |
|---|---|
| some 2 <= n <= 100 | n = 18. Main criterion, not partial win p1 or p2. |
| inputs f0..f(n-1), g0..g(n-1); outputs h0..h(2n-2) | header `Inputs: f0:f17 g0:g17`, `Outputs: h0:h34`; all 35 outputs defined (29 directly as gate outputs, 6 as free `h_k = w` aliases) |
| each line a two-input AND or XOR of earlier values, no constants, no other gate types | strict parser (below) accepts only `AND/XOR out a b` with already-defined operands, `h_k = w` aliases and the two header lines. 0 other lines (`rg -v` count = 0). No redefinitions, no constant operands. 162 AND lines + 271 XOR lines |
| symbolic checker confirms every h_k = sum_{i+j=k} f_i g_j exactly | yes: the claim's checker and my own independent checker both pass (section 2) |
| gate count: each AND/XOR line counts 1, renaming/outputs free | 433 |
| STRICTLY LESS than the minimum over all listed sources + later literature | bar is 438 (section 3); 433 < 438 |
| paywalled clause | met: a human read the source by hand, and this review read the revised author manuscript (section 4). Caveat recorded |
| composition clause | CLAIM.md says the object is one flat circuit seeded from FP s_18_m_1.opt.rem, not a composition, and names the seed. Composition bars checked in section 3 |
| unmerged PR values not bars | none relevant |

Hidden quantifiers I checked: "for some n" is existential, so one n is enough. "every h_k" is checked exactly, by
symbolic evaluation, not by sampling. "minimum over ALL sources" is section 3. Depth is not part of the record, and the
claim makes no depth claim.

## 2. Exact check (claim checker + independent checker)
```
$ python3 check_polymult.py object/binpolymult_n18_433.slp 18
n=18 AND=162 XOR=271 gates=433 OK
exit 0
$ sha256sum object/binpolymult_n18_433.slp
589efe187f4d1537978fc11c235b3fed1da23936aa4c8502bf5b41d77d66e4d1  object/binpolymult_n18_433.slp
```
I wrote an independent checker from the bank definition. Each wire is an exact GF(2) polynomial of degree <= 2:
(constant, linear bitmask, set of quadratic pairs), with x*x = x. Any product of degree > 2 or any constant term
aborts with FAIL. The checker also rejects undefined operands, wire redefinitions, double-assigned outputs and any
line that is not a gate, an alias or a header. On top of that it runs 200 x 64 random carry-less multiplications,
bit-parallel, as a numeric cross-check.
```
$ python3 indep_check.py claim/object/binpolymult_n18_433.slp 18
outputs via alias=6, via gate=29
n=18 AND=162 XOR=271 gates=433 outputs=6 OK      (exit 0)
$ python3 indep_check.py claim/published/fp_s18_438_converted.slp 18
n=18 AND=162 XOR=276 gates=438 outputs=35 OK     (counter calibration on the published seed)
negative control (first gate changed from f0^f9 to f0^f8): FAIL h9, FAIL h10, ... FAIL numeric -> FAIL
```
The claim's checker also recounts published/nist_Bin-poly-mult-18_454.slp as 454 OK.

## 3. Bar for n = 18 (minimum over the sources)
- Find-Peralta 2019 Table 5 (data/fp2019_table5_extract.txt, from PMC6774206): n=18 s_CH 438, s_K 438.
- BinPolMult s_18_m_1.opt.rem, recounted by both checkers: 438 (published/fp_s18_438_converted.slp; the rem file
  sha256 8f71948e... matches TABLE_RECORD.md).
- NIST list: 454 (SLP file recounted as 454; its sha256 5d87d59a... matches TABLE_RECORD.md). Bernstein m.html: 456 (from TABLE_RECORD.md, not re-fetched here).
- De Piccoli-Visconti-Rizzo 2020: no n = 18 entry (section 4).
- Later literature: I fetched Calik, Dworkin, Dykas, Peralta, "Searching for best Karatsuba recurrences" once,
  honestly (tsapps.nist.gov pub_id=928663, HTTP 200, 2026-11-29 14:52:54 Europe/Zurich, sha256 ef92db68...). Its
  Table 2 covers n = 28 to 99 only, so it has no n = 18 value. Its 6-way recurrence gives 17*M(3)+83*3-26 = 444 for
  n = 18. A web search found no other classical gate-count bound for n = 18 (the 2025-26 hits are quantum or
  asymptotic results).
- Compositions of published circuits (recomputed): refined Karatsuba 2x9, 3*M(9)+7*9-3 = 438; 6-way Calik et al.,
  444; CMT extension M(17)+4*17 = 474; any naive 17 -> 18 extension needs at least 35 new products, 406+35 = 441. I did
  not enumerate every 3-way or 9-way recurrence independently (6*M(6) = 342 would need overhead < 91). They are covered
  by FP's s_K = 438 (best over their recurrence search) and Bernstein's 456. This is a residual caveat, and its scope
  is limited to unpublished recombinations.
- Bar = 438. Claim 433 < 438 strictly, a margin of 5. Not a tie.

Non-subsumption: the object keeps FP's top layer and its 162 products and re-synthesises the bottom XOR layer
(204 -> 199). No deletion, relabelling or recount of a published file yields 433; the seed itself counts 438. The
claim names its seed, as the criterion requires. Whether such a polish counts as "new" is NOVELTY's question; for the
criterion, the circuit is a valid explicit SLP with a strictly smaller count.

## 4. Paywalled-source clause
Clause: "If a paywalled source cannot be read, the claim is PENDING TABLE CHECK until a human has read it."
- TABLE_RECORD.md "Human table check": the repo owner read Table 2 of the ePrint 2018/091 PDF by hand and confirmed
  first-hand (2026-11-29 14:51 Europe/Zurich): smallest n listed = 24, no value for n = 18. The owner's message
  passed to this review says the same ("Oui N= 24 / Aucune valeur pour n=18"). Read literally, the condition "until a
  human has read it" is now met, so PENDING TABLE CHECK is lifted for this source.
- This review also read the source: one honest fetch of the author manuscript on the university repository
  (air.unimi.it/bitstream/2434/640967/2/26_AV_PolynomialProduct.pdf, HTTP 200, 2026-11-29 14:55:09 Europe/Zurich,
  sha256 c99f686c...). Its Table 2 ("Improvements of M(1) - M(128)") lists n = 24, 32, 40, 47, 48, 63, 64, 72, 79, 80,
  95, 96, 120, 127, 128. Smallest n = 24, no n = 18 row. The appendix circuit is not for n = 18. This version
  differs from the ePrint (for example n=64: 3640 here vs 3636 in the ePrint; "best case bounds" wording), so it is a
  revised, post-review text. Both independent versions agree that there is no n = 18 value. The ePrint was not
  re-fetched (an earlier agent fetch got 403 and the kit forbids retries).
- Residual caveat: nobody has confirmed reading the publisher's version of record (JCEN 10 (2020) 197-210,
  DOI 10.1007/s13389-019-00210-w). Both the preprint and the revised manuscript start Table 2 at n = 24, and the
  paper's methods are 3-, 4- and 5-level recursions aimed at larger n, so an n = 18 value below 433 in the version of
  record is implausible but not excluded first-hand. The human check also has a provenance quirk: the first pasted
  message had its math stripped, and the later explicit confirmation resolves it.

## 5. Null model
Not needed: an explicit object checked by a deterministic exact checker. The negative control shows that the
independent checker detects a one-wire change.

## Verdict
The full success criterion is met for n = 18 under a literal reading: a valid AND/XOR-only SLP, exact symbolic
correctness, 433 < 438 = minimum over the listed sources, the later literature checked here and the recomputed
compositions. The human table check meets the paywalled clause. Caveats: the version of record was not read
first-hand, and 3-/9-way recombinations were not enumerated independently.
pass: true
