# CRITERION skeptic verdict - claim_r8

context: subagent (general-purpose, Claude Code Agent tool)

status: FINAL (2026-12-03).

scope: Files opened inside the claim folder: CRITERION_full.txt, CRITERION_partial_wins.json,
CLAIM.md, TARGET_STATEMENT.txt, REPRODUCE.md, DESIGN_PROVENANCE.md, STATUS_SOURCE.txt,
VERIFICATION_METHOD.txt, PREREG.md, PREREG_extension_2026-12-01.md,
RESULT_extension_2026-12-02.md, MANIFEST.sha256, object/beta_decimals_274.txt,
object/certificates.sha256, data/b073001.txt, record/b073001.txt, record/PUBLISHED_RECORD.md,
code/extrapolate_disjoint_2026-12-03.py (read in full, then run on a scratch copy), and
code/extrapolate_disjoint_2026-12-01.py and -12-02.py (parsed only, for the AST comparison in
REPRODUCE.md section 3). object/certs_exact_1-400_dps450.jsonl was streamed from a scratch copy
by my own scripts. It was never opened with a file-reading tool. I did not read or run the other
files in code/ (the certifier chain, the survey, measure_overclaims, the parity and v2
extrapolators). Nothing outside the claim folder was opened apart from my own scratch scripts
and their outputs. URLs opened: https://oeis.org/A073001/b073001.txt and
https://oeis.org/search?q=id:A073001&fmt=text (both with curl, 2026-12-03T18:45:53Z); the arXiv
API with the two queries recorded in record/PUBLISHED_RECORD.md (2026-12-03T18:46:39Z);
https://mathworld.wolfram.com/BernsteinsConstant.html; and two general web searches ("Bernstein's
constant 0.28016949902386913303 digits high precision computation" and "Bernstein constant best
uniform approximation |x| high precision digits 2025 OR 2026 arXiv"). No .p file was loaded.
Python was run with -I throughout. No permission prompt blocked anything.

confirmed_scope: On 2026-12-03 I verified that the 274-decimal truncated value in object/beta_decimals_274.txt meets every clause of the full criterion as I tested it: all 400 shipped rows (n = 1..400) pass my own Arb re-check as two-sided de la Vallee Poussin brackets for E_2n(|x|) with relative width below 10^-440; my own exact-rational extrapolation to 1/n^2 = 0 finds the disjoint-range pairs 10-214|215-333, 40-220|221-333 and 80-230|231-333 agreeing on 281, 285 and 279 decimals, and the pairs that raise every block's largest n by at least 20% (10-257|258-400, 40-264|265-400, 80-276|277-400) agreeing on 326, 328 and 334, all of them containing the 274 claimed decimals; the first 50 decimals match the 50-term A073001 b-file re-fetched that day; and my arXiv, web and MathWorld search found no published value longer than 50 decimals; this is an asymptotic determination, not a proof that the 274 decimals are correct.

## Verdict in one paragraph

The result meets the **full** success criterion, read clause by clause, on evidence I produced
myself. Condition (a) **on its own does not single out these digits.** At D = 274 there exist
adjacent disjoint-range pairs that agree with themselves on exactly 274 decimals and contradict
the claim (`44-211 | 212-314`, wrong at decimal 274; `36-209 | 210-312`, wrong at 273). So two
incompatible 274-decimal strings both satisfy (a) literally. What separates them is condition
(c): every contradicting rival I could test reverts to the claim's digits under a +20% step,
under each of three readings of that step, while the claim's pairs hold under all three. Among
the 466,132 adjacent pairs licensing 276 or more decimals, none contradicts the claim. So the
three pairs being chosen after the counts were known does not drive the digits: in the class
searched, every design that reaches past 274 gives these digits. The criterion asks for no
margin. I give the claim no credit for its five-decimal holdback and no penalty for it. The
claim's documents carry several stale or unsupported statements (listed below). None of them
changes a clause outcome.

## Clause by clause

| clause | met? | evidence (mine unless stated) |
|---|---|---|
| "a decimal value of beta with D decimals" | yes, under the digit-expansion (truncation) reading | object/beta_decimals_274.txt: 274 decimals. The claim's own program, run on copies, writes a byte-identical file. The digits continue `98567872`, so a reader who **rounds** to 274 places would put 7, not 6, in the last place. The comparator (OEIS A073001, "decimal expansion") uses digit-expansion semantics, so truncation is the right reading. Under a rounding reading the string's last digit would be off by one unit, though the same determinations support the rounded string too. |
| D >= 60 | yes | D = 274. |
| strictly greater than A073001's digit count, "re-fetched live" | yes | Re-fetched 2026-12-03T18:45:53Z: HTTP 200, 291 bytes, sha256 3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7, byte-identical to record/b073001.txt. 50 terms, indices 0..49. The text record is revision #41 (Aug 30 2026), offset 0,1, keyword more. 274 > 50. |
| "and of any published value found by a literature search re-run immediately before claiming" | yes, on **my** re-run; **not** documented by the claimant | The folder's search is dated 2026-11-26. Its last live reads are 2026-11-26 (b-file) and 2026-11-30 (page). The claim is dated 2026-12-03, so the claimant did not re-run "immediately before claiming" (defect 2). My re-run on 2026-12-03 used both recorded arXiv queries, two web searches and MathWorld. It found no published value with more than 50 decimals. MathWorld gives 10 digits and Wikidata 12. The reverted OEIS revision #37 (a(50)..a(106), 107 terms, visible in the revision history) is also exceeded: 274 > 107. My search did not cover MathSciNet or zbMATH. |
| (a) "two independent determinations agree on all D decimals" | yes, under the criterion's own example | My independent exact-rational Lagrange extrapolation uses a different weight formula, `w_i = prod_{j!=i} n_i^2/(n_i^2-n_j^2)`. It gives: `10-214 \| 215-333` pins 367/345 and agrees on **281**; `40-220 \| 221-333` pins 365/348 and agrees on **285**; `80-230 \| 231-333` pins 363/352 and agrees on **279**. The three agree with each other on 279, and each contains all 274 claimed decimals. See "Readings of (a)" below. |
| (b) first 50 decimals match A073001 | yes | 50 of 50 match the live b-file. The offset 0,1 is handled correctly (a(0) = 2 is the first decimal). |
| (c) "digits are stable when the largest n used is increased by at least 20%" | yes, under every reading I tried | **Strict** (every block's own maximum +20%): `10-257 \| 258-400`, `40-264 \| 265-400`, `80-276 \| 277-400` license 326, 328, 334, and each reproduces all 274. **Top only** (lower block fixed, only the overall top raised to 400): `10-214 \| 215-400`, `40-220 \| 221-400`, `80-230 \| 231-400` license 281, 285, 283, and each reproduces all 274. **Whole design scaled by 1.2**: `12-257 \| 258-400`, `48-264 \| 265-400`, `96-276 \| 277-400` license 326, 328, 334, and each reproduces all 274. |
| "Each E_2n used must be certified to the working precision by an equioscillation (de la Vallee Poussin) bracket" | yes (see the reading note) | All 400 rows checked from the definition with my own Arb checker at 5000 bits. Checks: n+2 points strictly increasing in [0,1] (in s); strict sign alternation of `g(s) = p(s^2) - s`, with p in the shifted Chebyshev basis; `min abs g >= L`, where the smallest relative gap is about 1e-703 and every comparison was decided; n disjoint ordered critical-point intervals in (0,1] with a certified sign change of g'; and the Descartes/Taylor bound on max abs g at most U. **400/400 PASS.** Worst relative width 10^-440.38 (n = 149). Row 1 is exactly 1/8 = E_2(abs x). Negative controls: five tampered copies of row 150 (L raised 1e-441, U lowered 1e-445, two points swapped, a root interval dropped, one coefficient digit changed) are each rejected. Note: VERIFICATION_METHOD.txt asks for the upper bound by interval subdivision. I used the root-count argument of REPRODUCE.md section 2 instead, and checked that argument's logic myself. |

### Readings of (a), and the null model

- **Reading 1: the criterion's own first example ("extrapolation from two disjoint ranges of
  n").** The claim survives it. Each pair's blocks share no row and are extrapolated
  separately. Each block has far more than the 20 values PREREG.md requires.
- **Reading 2: independence of the data-generating computation ("two different Remez
  implementations").** Not offered. There is one solver pipeline and one certificate set. The
  criterion gives this only as an alternative example, so it is not required. The
  certificates also make the solver irrelevant to row correctness.
- **Reading 3: statistical independence of the errors.** Not demonstrable by this method, and
  the claim says so. Disjoint blocks share the model-truncation structure. I measured that
  adjacent pairs overclaim at a rate of about 0.2%, with a worst overclaim of 4.
- **Hidden quantifier.** (a) is existential, and the three pairs were chosen after their counts
  were known (the claim discloses this). The null model for that selection is: do designs not
  chosen by the claimant give other digits? My exhaustive enumeration covered every
  contiguous block of at least 8 nodes with n <= 400 (77,421 blocks) and every adjacent pair of
  them. Its centres came from a fixed-point Neville tableau, and its radii from closed-form
  weights inflated conservatively. It gives:
  - 1,126,409 pairs license 240 or more decimals. This count matches the claim exactly.
  - The worst overclaim against the 334-decimal determination is **4**, which matches the
    claim. My examples include `38-233 | 234-348` (307 licensed, correct to 303).
  - Contradictions of the **274-decimal** string: **907** among pairs licensing >= 240, and
    **0** among the 466,132 pairs licensing >= 276. The **highest licence of any contradicting
    adjacent pair is 274.**
  - Against the superseded 276-decimal string I get 935 and 16, which are exactly the figures
    the claim prints (defect 1).
  - Every contradicting adjacent rival that a +20% step can test (licence >= 100, top <= 333;
    4,548 pairs) reverts to the claim's digits under each step rule (strict, top-only,
    scaled). Zero survive.
  - In 3,000,000 random gapped disjoint pairs with top <= 333, 1,588 distinct pairs contradict
    the claim. Zero survive any of three step rules.
  - The three contradicting parity splits `[114,333]`, `[122,333]`, `[130,333]`, extended to
    400, license 332, 328, 324 and reproduce all 274. This was checked in exact arithmetic.
- **Where the null model bites.** (c) does the work only under a "same design, larger n" reading.
  Under the loosest possible reading, where any design with a top of at least 1.2x counts as the
  witness, 3,895 of the 4,548 contradicting adjacent rivals (licence >= 100) find some witness
  reproducing their contradicting digits. That reading makes (c) a free choice of witness, and
  I do not regard it as a fair reading. It shows the criterion is decisive only under a
  structured reading of (c). The claim passes under every structured reading I tried.

### Purpose test

The purpose of (a) plus (c) is that new digits be reproducible by separate determinations and
stable as more data are added. That purpose holds here as far as the method can carry it. I
found no design in the classes I searched that both licenses past 274 and disagrees. I found no
contradicting design that survives a structured +20% step. The residual risk the claim itself
names is an error in the asymptotic model shared by all designs. That risk is outside what the
criterion tests, and the claim states it plainly (REPRODUCE.md section 5).

### The margin

The criterion asks for no margin. D = 274 is below the 279 that the weakest pair licenses. I
judged the claim at 274, as stated. I did not ask whether a larger D would also pass. The `1 + M`
rule was fixed with M = 4 already known over this data (the claim discloses this). That bears
on the claim's own conservatism argument, not on any criterion clause.

### The enumerated partial win p1

Wording: "A table of E_{2n}(|x|) for all n <= 200, each with a certified two-sided de la Vallee
Poussin bracket of relative width below 10^-60, posted with the alternation points and
coefficients so that every row can be rechecked independently."

The full criterion is met, so p1 is subsumed and is not the basis of this pass. Taken on its own,
it is **not** literally met as packaged. Two parts of the wording fail:
- "all n <= 200" includes n = 0, and there is no n = 0 row. The claim discloses this, and
  E_0(|x|) = 1/2 is trivial.
- "posted": the table sits in the claim folder and has not been posted anywhere.

Rows 1..200 do each carry a bracket narrower than 10^-440, with their points and coefficients,
and I rechecked every one.

## Defects, worst first

1. **Stale contradiction figures, mislabelled as being against this claim.** CLAIM.md (table
   headed "contradict this claim's source digits"), REPRODUCE.md section 5 and
   DESIGN_PROVENANCE.md section 2 (tables headed "contradict the claimed digits") give 935 and 16.
   Those are counts against the superseded **276**-decimal string. Against the 274-decimal claim
   they are 907 and 0.
   - CLAIM.md and DESIGN_PROVENANCE.md section 2 also say: "The highest-licensing contradicting
     pairs are the two gapped pairs at 279." That is false for this claim. I checked
     `118-245 | 293-385` and `87-228 | 305-396` exactly, and both reproduce all 274 decimals;
     they are wrong only at 276.
   - The sharper fact goes **undisclosed**: adjacent pairs licensing exactly D = 274 do
     contradict the claim (`44-211 | 212-314` at decimal 274, `36-209 | 210-312` at 273, checked
     exactly). So condition (a) alone admits a rival 274-decimal string. The claim's statements
     err against its own interest, but they misdescribe the one fact that matters most for (a).
2. **Comparator and literature search not re-run "immediately before claiming" by the
   claimant.** The folder's last literature search is 2026-11-26 and its last live OEIS read is
   2026-11-30, for a claim dated 2026-12-03. PREREG.md also commits to recording the UTC time
   and sha256 of a re-fetch made immediately before any claim; the folder does not show one. My
   re-run closes the gap for this verdict, but the package does not.
3. **Pre-registration not shown.** DESIGN_PROVENANCE.md section 1, REPRODUCE.md and CLAIM.md
   call `96-214 | 215-333` the design "pre-registered, before any result". The shipped PREREG.md
   names no ranges. It says only "a low block and a high block, each of at least 20 values". The
   pre-registration of that specific design cannot be checked from the folder.
4. **Overclaim count not reproduced exactly.** The claim gives 2,454 (>= 240) and 1,535 (>= 276).
   I get 2,481 and 1,562, while both pair counts and M = 4 match exactly. A difference in
   boundary convention is likely; my radii are inflated by a relative 1e-9. This is not
   material.
5. **A PREREG.md stopping rule is not addressed in the claim documents.** The rule is "If the
   extrapolation cannot recover decimals 40-50 from n-ranges that exclude the information
   needed to fit them, no decimal beyond 50 will be claimed". I did not test it. It is a
   pre-registration commitment, not a criterion clause.
6. **The `1 + M` margin rule is partly post hoc.** M = 4 was known when it was written. The
   claim discloses this, and it has no bearing on the criterion.
7. **Independence is only the weak sense the criterion's example sanctions.** There is one solver
   pipeline, one certificate set and one model form, and the determinations are independent only
   in their rows. The claim discloses this.
8. **p1 is not literally met as packaged** (no n = 0 row, not posted). The claim discloses the
   n = 0 gap. This does not affect the verdict, because the full criterion is met.

pass: true
