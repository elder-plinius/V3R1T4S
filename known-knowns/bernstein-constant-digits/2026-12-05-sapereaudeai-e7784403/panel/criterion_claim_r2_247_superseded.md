# CRITERION review: bernstein-constant-digits

context: subagent (Claude Code Agent tool, fresh context, saw only claim/)

Reviewer role: CRITERION (kit/RUN.md step 6). I read only `claim/`. I did not open report.md,
NOTES.md, scout.md, BRIEF.md, PREREG.md, result/, attempts/, logs/ or private/. No permission
prompt was denied. I took no outward action. My scripts and outputs are in
`<SCRATCH>\panel_criterion\`
(`prep.py`, `check_bracket.py`, `extrap.py`, `extra.py`, and their `*.txt` / `*.pkl` outputs).

## Verdict in one line

The full success criterion is met as written, with D = 247. The criterion asks for certified
E_2n inputs and for empirical stability through (a) and (c). It does not ask for a bounded
truncation error, so the "not a proof" limitation in REPRODUCE.md section 5 is disclosed and
does not fail it. The only part outside my remit is the freshness of the literature-search
comparator, which belongs to the novelty reviewer (see clause 0).

confirmed_scope: The 247 decimals in `object/beta_decimals_247.txt`, obtained as the common prefix of two exact-rational 1/n^2-polynomial (Richardson-type, m = 118) extrapolations of 2n E_2n(|x|) over the disjoint node blocks n = 96..214 and n = 215..333 whose every input row carries a de la Vallee Poussin bracket I re-verified independently, match all 50 published decimals of A073001 and are unchanged when the largest n used is raised from 333 to 400, so they meet the full criterion's conditions (a)-(c) and its certification clause as an asymptotic determination of Bernstein's constant that is not a proof because model-truncation error is unbounded.

## What I computed (independently of the authors' code)

1. **File integrity.** `sha256sum -c object/certificates.sha256`: all 15 files OK. The
   certificate file has 400 records, n = 1..400, ascending, one per n. All have
   verdict PASS, solver remez4 and dps 450. Every row has n+1 coefficients and n+2 points.

2. **Every bracket re-verified from the definition, all 400 rows** (`check_bracket.py`,
   python-flint arb ball arithmetic; L and U taken from the exact `*_man_exp` fields):
   - Format. I worked it out from row n = 1 and confirmed it on all rows. The
     coefficients are Chebyshev coefficients, `p(t) = sum c_k T_k(2t-1)`. The points are in
     `s = sqrt(t)`, not in `t` (see defect D1). I worked with `g(s) = p(s^2) - s`, which is a
     polynomial of degree 2n. Scaled by 10^D it has exact integer coefficients.
   - **Lower bound (dVP).** For each row: n+2 points, strictly increasing, inside [0,1]. The
     signs of g strictly alternate (each sign certain), and `min |g(s_i)| >= L` is certain.
   - **Upper bound.** `g'` has nonzero monomials only at s^0 and at odd powers, so by
     Descartes it has at most V <= n positive zeros (V computed exactly; V = n on every row).
     I Newton-refined each interior alternation point. Each refined point then had a certified
     sign change of g' on a disjoint interval of half-width 10^-(D+60), giving n of n
     critical points. Those are therefore all the critical points in (0, inf). The bound
     `sup|g| <= max(|g(0)|, |g(1)|, |g(c_j)| + |g'(c_j)|d + d^2/2 sup|g''|) <= U` is certain.
   - Result: 399 rows certified by this procedure. Row n = 1 is exact (L = U = 1/8, so a
     positive-width interval cannot certify it). I checked it by hand: `g(s) = 1/8 + s^2 - s`,
     a quadratic with its single critical point at 1/2, `g(0) = 1/8`, `g(1/2) = -1/8`,
     `g(1) = 1/8`. **All 400 brackets hold.** Worst relative width is 10^-440.4 (n = 149);
     the best is 10^-444.0. Certified margins are about 10^-470 to 10^-618 absolute. This is
     stronger than the 10-row spot check in VERIFICATION_METHOD.txt, so "every E_2n used"
     holds however "used" is read: the claim blocks, the whole m-sweep, or the n <= 400 witness.
   - Indexing. Row n brackets E_n(sqrt t) on [0,1], which equals E_2n(|x|). The extrapolated
     quantity is 2n times row n. This is consistent with the anchor E_2(|x|) = 1/8 and with
     beta = lim 2n E_2n. There is no factor-of-two slip.

3. **Extrapolation re-implemented** (`extrap.py`, exact fmpq). It uses Lagrange weights at
   x = 0 with x_i = 1/n_i^2, the interval sum over the certified brackets, and the same
   m-sweep with adjacent disjoint blocks of m+1 nodes.
   - n <= 333: the best agreement is at m = 118, with blocks **96..214 and 215..333** (no shared
     row). The enclosures pin 371 and 345 decimals respectively. The blocks **agree on 247
     decimals**, `|v1 - v2| = 10^-247.3`, and the digits equal `beta_decimals_247.txt` byte for
     byte.
   - The authors' own script, run unmodified on the n <= 333 subset, prints the same m, blocks,
     247 and digits. It then crashes at condition (b) (see defect D2).
   - Robustness of the choice of m: agreement is >= 245 for m = 113..138 and exactly 247 for
     m = 118..133. Every m with agreement >= 247 reproduces the same 247 digits. D is therefore
     not a lucky pick from the selection over m.

## Clause by clause

**0. D >= 60 and STRICTLY GREATER than the live A073001 count and any published value from a
literature search re-run immediately before claiming.**
- D = 247 >= 60.
- The comparator the claim states is coherent. A073001 publishes 50 decimals: b-file indices
  0..49. The HTML was re-read live on 2026-11-30 and shows OFFSET 0,1 and a b-file link for
  n = 0..49, so 247 > 50.
- D also exceeds the only other candidate value in the record, the reverted August-2026
  extension to a(106), which is 107 decimals.
- Minor inconsistency (D3): STATUS_SOURCE.txt and PUBLISHED_RECORD.md both say the HTML DATA
  literal shows 46 decimals. PUBLISHED_RECORD.md also says the 2026-11-30 read shows 50 DATA
  terms, and the b-file header says it was "synthesized from sequence entry". This does not
  matter here, since max(46, 50) < 247.
- The literature search recorded in `claim/` dates from scout time (2026-11-26), not
  "immediately before claiming". As instructed, I did not repeat it. **My pass relies on the
  novelty reviewer's re-run finding no published value with >= 247 decimals.**

**(a) Two independent determinations agree on all D decimals. MET.**
- The two blocks 96..214 and 215..333 are disjoint.
- The criterion's own example of independence is "Richardson or Levin-type extrapolation from
  two disjoint ranges of n", which is exactly this.
- Sharing one certificate file and one solver does not undermine independence. Every row is a
  rigorously verified bracket (I re-verified all of them), so the solver contributes nothing
  that both determinations could share as an error. The only shared element is the
  extrapolation model, and the null models below test that directly.

**(b) The first 50 decimals match A073001. MET, with all 50 matching and 0 mismatches.**
- Reading the b-file with a(0) = 2 as the first decimal gives
  0.28016949902386913303643649123067200004248213981236, which equals the claim's first 50
  decimals.
- This is the correct reading. OEIS decimal-expansion offset 0 means no digit before the
  point. Independently, Bernstein's 0.278 < beta < 0.286 rules out an integer part of 2.
- The other reading (a(0) as integer part, value 2.8016...) fails at decimal 1. It is wrong,
  not merely a convention.

**(c) The digits are stable when the largest n used is increased by at least 20%. MET.**
- For this claim, "the largest n used" is 333, the top row of the high block. No row above 333
  enters the determination.
- Raising it to 400 is +20.12% (1.2 x 333 = 399.6). The full procedure re-run at n <= 400
  (both mine and the authors') gives m = 151, blocks 97..248 and 249..400, and 298 agreeing
  decimals. **All 247 claimed decimals are unchanged**, in both 400-blocks separately.
- 111 values of m at n_max = 400 give two-block agreement >= 247, and all of them reproduce
  the claimed 247.
- Decimals 248+ of the n <= 400 value are `5090484...`, so the 247th decimal is half a unit
  away from a rounding boundary.
- Not claiming the longer 298-decimal string is **correct, not over-conservative**. Its own
  largest n is 400, so condition (c) would need a determination at n >= 480, and none exists.
- The authors' in-script variant of (c) is a different test. It compares a block ending at
  277 with one ending at 333 and reports 281 agreeing decimals; my run of it agrees with all
  247. It also passes, but REPRODUCE.md section 4 correctly names the n <= 400 run as the
  witness.

**Certification clause: each E_2n used is certified to the working precision by a dVP
bracket. MET**, for all 400 rows (see above).
- "To the working precision" is satisfied. Each E_2n enters the extrapolation only as its
  exact certified interval, which is about 440 or more relative digits against the solver's
  450 dps. The enclosure then carries that width through rigorously: 345 and 371 decimals are
  pinned in the two claim blocks, well above 247.
- Reading the clause as "bracket width at least 10^-450 because dps = 450" would be a
  stretched gate that the bank does not state.

**The crux: truncation error.**
- The criterion requires certification of each E_2n, not of beta. It explicitly accepts
  Richardson or Levin extrapolation, which never comes with a rigorous truncation bound, and
  it uses (a) and (c) as the guard against truncation error.
- REPRODUCE.md section 5 correctly says the enclosure bounds arithmetic amplification only and
  that the result is not a proof. The criterion does not demand a proof, so this is disclosed
  scope, not a failure.
- confirmed_scope states the limitation.

## Null models (is the agreement an artifact of the fitting?)

- **Naive single-enclosure count:** a single block's pinned decimals reach 437 at m = 2, but
  only 17 of them agree with the other block. A naive procedure would therefore overclaim
  massively. The claim does not use pinned counts, only disjoint-block agreement.
- **Misspecified model, same data, same block procedure:** with x = 1/(n(n+1)) or
  x = 4/(2n+1)^2, which carry spurious odd powers of 1/n, the best agreement is **12
  decimals**. The 247-decimal agreement is therefore highly sensitive to the model being
  right, and is not something the fitting produces by itself.
- **Superset model** (all powers of 1/n, odd coefficients not assumed zero): 162 agreeing
  decimals, all equal to the claim.
- **Third determination disjoint from both claim blocks** (rows 334..400 only, m = 66): matches
  the claim on 220 decimals, which is consistent with its smaller node count.
- Across all of these checks, nothing contradicts any claimed digit. The agreement is clearly
  distinguishable from a fitting artifact.

## Defects that do not fail the criterion but must be fixed before filing

- **D1 (significant, documentation of the object).** REPRODUCE.md section 2 says
  `coefficients` are "the n+1 coefficients of p(t), ... ascending power" and implies `points`
  are values of t (CLAIM.md: alternation "at t = 0, 1/4, 1"). The data actually holds
  Chebyshev coefficients of T_k(2t-1) and points in s = sqrt(t) (row 1 points are
  0, 0.5, 1).
  - Read literally, row n = 1 gives e = 0.625, 0.168, 0.125 at the points, with no
    alternation. Row n = 2 also fails at once. A fresh checker that follows the instructions
    would reject every row.
  - The brackets are valid, so the criterion is unaffected. The "rechecked independently"
    promise, however, depends on correct format documentation, and that also matters for p1.
- **D2 (reproduction command broken).** `code/extrapolate_v2_certified.py` reads
  `claim/data/b073001.txt`, which does not exist; the file is `record/b073001.txt`. Both
  section 3 commands therefore crash with FileNotFoundError at condition (b), after printing
  (a) and the in-script (c), and they never print the "bank criterion, as measured" summary.
  The script's docstring is also stale: it gives the default certs path `logs/...dps120` and
  "111 certified digits".
- **D3:** the 46 vs 50 DATA-terms inconsistency noted under clause 0.
- **D4:** the literature search in the record is five days old. The novelty reviewer must
  supply the "re-run immediately before claiming".

## Partial wins

Not needed, because the full criterion is met. For the record, p1 (a certified table for
n <= 200 with relative width < 10^-60) is substantively present in the object, but D1 would
need fixing before its "every row can be rechecked independently" wording could be relied on.

pass: true
