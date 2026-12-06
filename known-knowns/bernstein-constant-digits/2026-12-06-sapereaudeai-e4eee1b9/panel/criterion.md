# CRITERION skeptic: claim 334 (Bernstein's constant, 334 decimals)

context: subagent
date: 2026-12-06
role: CRITERION. Decide literally whether the result meets the full success criterion or the
enumerated partial win p1. Fresh context; no other panelist's file was read.

Reading used for "independent" in condition (a): **the criterion's own**, i.e. the text together
with its parenthetical example ("Richardson or Levin-type extrapolation from two disjoint ranges of
n"). The ordinary-meaning reading is reported separately under (a) and gives the opposite answer.

## What I ran or recomputed

| check | result |
|---|---|
| `claim/code/extrapolate_precision_2026-12-06.py` on `claim/object/certs_bounds_1-486_dps600.jsonl` and `claim/record/b073001.txt` | `ACCEPTED`, D = 334, output identical to the value file; about 5 s |
| My own re-derivation (freshly written, integer form of the Lagrange weights at x = 0, exact rationals; not the authors' kernel) | the same agreements: A 342, B 351, C 339, A' 411, B' 423, C' 408; **all 12 blocks** (both blocks of all six designs) reproduce all 334 claimed decimals |
| Block-to-block gaps, from my re-derivation | A 1e-343.05, B 1e-351.42, C 1e-340.24, A' 1e-411.98, B' 1e-423.65, C' 1e-408.69; C differs from each witness by about 1e-340.5 |
| Live re-fetch of OEIS A073001, 2026-12-06T17:58:18Z | b-file HTTP 200, 291 bytes, sha256 `3743af34...7db7` (byte-identical to the record), 50 terms; text record revision #41, keyword `cons,nonn,more`, offset `0,1` |
| `claim/code/measure_overclaims_2026-12-06b.py` (re-run in full, 966 s) | 2066 of 2067 adjacent cap-486 pairs examined, **0** contradict the reference B', 10 license past it (424-427, unscorable); "M IS NOT ESTABLISHED", margin falls back to 5 |
| `claim/code/test_rivals_c_334_2026-12-06.py`, plus my own recomputation of the six rivals | each of the six gapped rival designs licenses k and is contradicted by the claimed digits at decimal k (k-1 for one); all six revert when stepped by 20% |
| My own certificate checker (freshly written: exact-rational de la Vallee Poussin lower bound at the stated points; for the upper bound, all complex roots of g' isolated with FLINT and \|g\| bounded in ball arithmetic over every root ball meeting [0,1] plus both endpoints) | **PASS on both bounds** for n = 35, 44, 72, 73, 77, 85, 99, 118, 120, 128 (the ten seeded rows) and n = 260, plus n = 1, 2; each used row has exactly n critical points in [0,1], as the certificate lists |
| Seeded draw `random.Random(20261201).sample(range(1,401),10)` | reproduces [35, 44, 72, 73, 77, 85, 99, 118, 120, 128] exactly |
| Null-model probe: Lagrange-weight response of each block to terms outside the model (1/n, 1/n^3, n^-2.5, log n/n^2, (-1)^n/n^2, exp(-n/10)) | the two blocks of A, C and C' respond differently: the bias each block takes on differs by 30% to 100% of its own size, so a single out-of-model term large enough to move decimal 334 would show up as a block disagreement rather than as a shared bias |

Not re-run: `find_rivals_334_2026-12-06.py` (about 55 min budget; its six findings were recomputed
directly instead), the full certificate archive (not downloaded; only its public release metadata
was read: 16 parts totalling 158,961,631 bytes, matching the stated gzip size, published
2026-12-06T17:24:37Z), and the authors' `verify.py` (written for the package layout).

## Clause by clause

### Clause D: "D >= 60 and STRICTLY GREATER than the digit count of OEIS A073001 re-fetched live and of any published value found by a literature search re-run immediately before claiming"

- D = 334 >= 60. **Met.**
- A073001 has 50 decimals in my own live fetch, made about 2.5 h after the claimant's. 334 > 50. **Met.**
- "Immediately before claiming": the claimant fetched at 2026-12-06T15:30:55Z. The ladder finished
  at 15:30:17Z, so the fetch came before the derivation ran. My fetch at 17:58:18Z shows no
  change. The fetch should be repeated at actual submission time, because that is when the claim
  is made.
- Literature search: the claim folder records searches for earlier claims (2026-12-01). It does
  **not** record a search re-run for this claim. My own brief web search today found nothing
  above 50 published decimals. The only longer values I know of are this lineage's own 274-decimal
  draft filing, the reverted OEIS revision with 107 terms, and a 10-decimal rigorous enclosure
  cited in the package. 334 exceeds all of them. A full re-run of the search belongs to the novelty
  review. **Met as far as I can see, but the claim folder does not evidence it.**

### Condition (a): "two independent determinations agree on all D decimals"

- **Literal / criterion-defined reading: met.** Pair C (the weakest) has blocks `80-280` and
  `281-405`, which share no row. Their extrapolations to n = infinity agree on 339 >= 334 decimals.
  A and B agree on 342 and 351. Each block's interval is a rigorous enclosure of that block's
  interpolant at x = 0, pinned to 475-500 decimals, so the agreement is not an artefact of wide
  intervals. The construction is exactly the criterion's first example: polynomial interpolation in
  1/n^2 evaluated at 0 is Richardson (Neville) extrapolation, applied over two disjoint ranges.
- **Ordinary meaning of "independent": not met.** Both determinations use one Remez solver chain,
  one certifier (`certify_extrema_v2`), one extrapolation kernel and one asymptotic model. The only
  difference is which certified rows each one reads. The criterion's other example, two different
  Remez implementations, is not attempted. A reviewer using the ordinary meaning should read (a)
  as an **internal consistency check of one method on two disjoint data subsets**. It is not an
  independent confirmation. It guards against truncation error that differs between ranges, and
  my null-model probe shows it has real power there. It cannot catch a fault shared by all rows,
  such as a certifier bug that biases every row alike, or a model error that biases every range
  alike.
- **The agreement test overclaims on this very data.** Six gapped disjoint-range designs agree on
  k decimals yet are contradicted by the claimed digits at decimal k (k-1 for one): an overclaim of
  1 to 2. These are measured against the claim itself, not against beta. So "two disjoint ranges
  agree on k decimals" does not mean "k decimals are correct" here. What absorbs the gap is the
  claim's 5-decimal margin together with condition (c), not condition (a).

### Condition (b): "the first 50 decimals match A073001"

**Met.** The claimed decimals 1-50 equal the 50 b-file terms exactly. The b-file is byte-identical
to my live fetch. Decimal 51 is 1, so a rounding convention could not have changed decimal 50.
No A073001 digit is an input to the fit.

### Condition (c): "the digits are stable when the largest n used is increased by at least 20%"

**Met on both readings.**
- Literal reading, "the largest n used": 405 -> 486 is exactly +20.0%.
- Strict reading used by the claim, where every block's own largest n rises by at least 20%:
  260 -> 312 (+20.0%), 268 -> 322 (+20.1%), 280 -> 336 (+20.0%), and 405 -> 486 (+20.0%) for all
  three high blocks.
- The witnesses A', B', C' license 411, 423 and 408. Each one reproduces all 334 decimals. Their
  values coincide with C's to about 340.5 decimals, so this is a real stability test and not just
  a count comparison.
- The digits come from the cap-405 pairs. The cap-486 witnesses only test them, so (c) does not
  demand rows beyond 486.

### Certification: "Each E_2n used must be certified to the working precision by an equioscillation (de la Vallee Poussin) bracket"

- Rows used: n = 10..486 (477 rows). Every one is flagged `PASS` and `clears_1e-60` in the bounds
  file. Exact relative widths run from 10^-593.9 (n = 2) to 10^-590.7 (n = 28). The nominal working
  precision is dps 600 (Arb precision 2064-3034 bits). The brackets are therefore certified to
  about 591 digits, against blocks that need at most about 500. I count this as **met in
  substance**. Read strictly, the brackets are about 9 digits short of the nominal dps.
- The upper bound uses a Descartes root count on g' plus a Taylor bound at the enclosed critical
  points. The lower bound is de la Vallee Poussin. Together they form the standard equioscillation
  bracket.
- **What can be verified from the package:** full certificates for 19 rows. Of these, 17 are rows
  the claim uses. I re-verified 11 of those 17 from the definition with my own code, all PASS.
  - The other **460 used rows** are asserted by flags and bounds only. Their full certificates are
    said to be in an external archive, which exists by its metadata but which I did not download.
  - Rows 345-486 cannot be checked from the package at all.
  - `exact_recheck` is null on all rows.
  - The ten seeded "random" rows all lie in 35-128. They reproduce from the stated seed, but none
    of them reaches the high blocks.
- **Mitigation:** because the two blocks of each pair share no row, a row error big enough to move
  one of the 334 decimals would shift one block and not the other, and would show up as a
  disagreement unless several errors cancelled by design. The design checks the row *values* to
  the precision that matters. It does not make the unshipped certificates rigorous.
- Verdict: **met as asserted, and confirmed on a sample.** It is not confirmed row by row by this
  review.

### Hidden quantifier: the margin

The prose says "D = min - (1 + M)". **No M was measured.** The 2066-pair re-run I did found zero
contradictions. A bounded search that finds nothing gives no upper bound, so the margin is the
pre-registered fallback of 5. That fallback is one more than an overclaim of 4 measured by
reviewers at dps 450, where the agreement was precision-limited. Today's data is
truncation-limited, so that 4 does not transfer to it.

The consequence:
- The 5-decimal margin is a **convention fixed in advance, not an error bound**.
- The search measured only adjacent pairs at cap 486, never at the claim's cap of 405, and only
  against the method's own furthest determination. It is structurally unable to detect a bias
  common to all determinations.
- What actually supports the 334 decimals is the model-internal evidence:
  - C (cap 405) sits about 1e-340.5 from every cap-486 witness;
  - the witnesses agree among themselves to 408-412 decimals;
  - the worst overclaim exhibited on this data is 2.
- The criterion itself requires no margin. On (a) and (c) alone it would license up to 339. So
  the fallback weakens the *confidence argument*, not the *criterion check*.

### Theorem or determination?

**An asymptotic determination, not a theorem.**
- The per-row brackets are rigorous. Of these, 11 rows plus n = 1, 2 were independently confirmed
  here.
- The step from brackets to beta assumes that 2n E_2n has the expansion beta + sum c_k n^-2k. The
  package neither proves nor bounds the truncation remainder.
- Each block's "interval" encloses that block's interpolant at 0, **not beta**. In pair A the two
  block intervals are about 1e-501 and 1e-475 wide but about 1e-343 apart, so at least one of them
  does not contain beta.
- How to read the status line: the criterion explicitly accepts an extrapolation-based
  determination, so a pass means "meets the bank's operational standard for digits". It does not
  mean "334 decimals proved".

### Enumerated partial win p1, read literally

p1 asks for all n <= 200, each with a certified two-sided bracket of relative width below 1e-60,
"posted with the alternation points and coefficients so that every row can be rechecked
independently".
- **Brackets:** the bounds file gives brackets for n = 1..200, all far below 1e-60. Pedantically,
  "all n <= 200" would also include n = 0, where E_0 = 1/2 trivially, and that row is not
  tabulated.
- **Alternation points and coefficients:** in the package these are shipped for only **12 of the
  200 rows** (1, 2, 35, 44, 72, 73, 77, 85, 99, 118, 120, 128). "Every row can be rechecked" is
  therefore **not met by the package**. It is met only if the external archive counts as "posted"
  and holds what it says. I confirmed the archive exists and its sizes are consistent. I did not
  confirm its contents.
- **Conclusion:** p1 is not established from the package alone. Since the full criterion passes on
  the literal reading, p1 is subsumed and is not the operative win.

### Full criterion, or only p1?

**Full criterion, on the criterion's own reading of "independent".** Every clause is met:
- D, with the literature-search caveat above;
- (a), on the disjoint-ranges reading;
- (b);
- (c), on both readings;
- certification, as asserted and sample-confirmed.

The win is not subsumed:
- 334 exceeds every published count I know of: 50, the reverted 107, this lineage's 274, and a
  10-decimal rigorous enclosure.
- 334 cannot be obtained from the reverted 107 digits.

## confirmed_scope

confirmed_scope: The 334 truncated decimals in claim/object/beta_decimals_334.txt are reproduced exactly, by the authors' program and by an independent re-derivation, as the common value of three pre-registered Richardson-type extrapolations in 1/n^2 over pairs of disjoint ranges of n with largest n = 405 (block agreement 342, 351 and 339 decimals) and of three witnesses with every block's largest n raised by 20% to 486 (agreement 411, 423 and 408), computed from the bracketed E_2n(|x|) values in claim/object/certs_bounds_1-486_dps600.jsonl, with the first 50 decimals equal to OEIS A073001 (50 decimals when re-fetched live on 2026-12-06); this is an asymptotic numerical determination that assumes the 1/n^2 model and bounds no truncation error, not a theorem, its two determinations are independent only in the criterion's disjoint-ranges sense (one solver, one certifier, one model), its 5-decimal margin is a pre-registered fallback rather than a measured bound, and only 17 of the 477 rows it uses carry a full certificate in the package (11 of them re-verified here from the definition), the other 460 resting on the authors' certifier and an external archive this review did not download.

## Statements in the submission prose that are false, overstated or wider than the evidence

These were read only after the verdict above was fixed. None of them changes the verdict.

1. **"Every row here has (U-L)/L <= 1e-591"** (HOW_WE_FOUND_IT.md), and **"every row
   (U-L)/L <= 1e-591"** (claim/object/CERTIFICATES.md): **false for n = 28**, whose width is about
   2.1e-591. The other 485 rows satisfy it. Say "<= 2.1e-591" or "about 1e-591".
2. **README "It checks ... 1. the de la Vallee Poussin bracket of each shipped full
   certificate"**: overstated. The checker verifies 13 of the 19 shipped certificates, as the same
   README says two paragraphs later.
3. **README "the model-truncation error is common to all six"**: inaccurate. The truncation
   *errors* differ between blocks, which is exactly why the blocks part at decimals 340-352. What
   is common is the model *assumption*, and any bias that affects every range alike.
4. **README "All six designs, and the margin rule, were fixed in writing before any of this data
   existed"**: true of the dps-600 rows above n = 60, but incomplete in two ways.
   - The three base designs were originally chosen **post hoc** at cap 333 on the dps-450 rows of
     the same quantity. claim/PREREG_extension_2026-12-01.md says so itself.
   - A 59-row dps-600 cost probe (n <= 60) existed beforehand. It is disclosed in the
     pre-registration.

   The README should state the post-hoc origin of the designs.
5. **README "Six designs of the pre-registered class contradict these digits"**: the
   pre-registered enumeration class was adjacent pairs at cap 486. The six are gapped designs at
   caps 360-400, a family the authors added in a later program.
6. **README "Richardson-type extrapolation, which never has one [a truncation bound]"**:
   overstated. Richardson extrapolation can carry a rigorous remainder bound when the expansion's
   remainder is controlled. It is this problem that lacks one.
7. **HOW_WE_FOUND_IT.md "with no floating-point step anywhere in the chain"**: not literally true.
   The certifier works in Arb ball arithmetic, which is rigorous but uses floating-point midpoints;
   the README credits Arb for this. "Every comparison is exact or a certain ball comparison" would
   be accurate.
8. **claim/object/CERTIFICATES.md "That range [n = 345..486] contains the whole upper block of
   every claim pair and of every witness"**: false as written. The upper blocks start at 261-337,
   so rows 261-344 of them are shippable and partly shipped. The range contains each upper
   block's top end, not the whole block.
9. **The archive's public release notes say the package carries "fifteen complete
   certificates"**. The package ships 19.
10. **README "The pre-registration's own prediction failed ... 334 is at the very bottom of that
    band"**: the stated band 333-445 *contained* 334. Only the central estimate (about 445) failed.
    HOW_WE_FOUND_IT.md states this correctly.
11. **README comparator row, "That fetch was made immediately before claiming"**: the fetch
    preceded the derivation, which is acceptable, but it is hours before submission. Re-fetch at
    submission and update the row. My fetch at 2026-12-06T17:58:18Z shows no change.
12. I did not verify the 10-decimal Zenodo enclosure the README credits, or its "strongest proved
    result" framing. My brief search did not surface it. That belongs to the novelty review.

pass: true
