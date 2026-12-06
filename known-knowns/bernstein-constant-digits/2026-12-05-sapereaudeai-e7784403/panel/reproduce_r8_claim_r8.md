# REPRODUCE skeptic verdict - claim_r8

context: subagent (general-purpose, Claude Code Agent tool)

status: COMPLETE

scope: every file opened, all inside the claim folder, which I left unmodified (all
computation ran on a scratch copy whose bytes I checked against MANIFEST.sha256):
CLAIM.md, REPRODUCE.md, CRITERION_full.txt, CRITERION_partial_wins.json, TARGET_STATEMENT.txt,
STATUS_SOURCE.txt, VERIFICATION_METHOD.txt, MANIFEST.sha256, object/certificates.sha256,
object/beta_decimals_274.txt, record/b073001.txt, record/PUBLISHED_RECORD.md, PREREG.md,
PREREG_extension_2026-12-01.md, RESULT_extension_2026-12-02.md, DESIGN_PROVENANCE.md, and
code/extrapolate_disjoint_2026-12-03.py, which I read in full only after my own checkers had
run. object/certs_exact_1-400_dps450.jsonl and data/b073001.txt were only streamed or hashed
by scripts. I read none of the other code/ files. I executed them (extrapolate_disjoint
12-01/12-02/12-03 via the AST check and diff, measure_overclaims_2026-12-03.py,
design_survey_2026-12-01d.py, extrapolate_v2_certified.py, extrapolate_parity_2026-12-01.py,
and certify_ladder_v2.py with its imports), and I grepped the four analysis programs for
imports and file or network access. URLs read, one request each with a generic user agent:
https://oeis.org/b073001.txt and https://oeis.org/search?q=id:A073001&fmt=text. I opened
nothing under panel/ except this file, no other claim folder, and nothing in outbox/, logs/,
private/, RESUME.md, REPORT.md, LOG.md or any dossier. No .p file was loaded. No permission
prompt blocked anything.

interpreter substitution: the folder's commands say `python3`. On this machine `python3` is a
Windows Store stub and `python` is FreeCAD's, so every run used the project venv interpreter
(python-flint 0.9.0, mpmath 1.3.0), always with `-I`. The shipped certifier imports sibling
modules, which `-I` blocks, so I ran it through a two-line runpy wrapper that adds its own
directory to sys.path.

## Verdict

PASS. I did not use the author's code to establish anything below. I wrote my own checkers
from the definition and ran them over the whole object: all 400 certificate rows and the full
pair enumeration. The claimed 274-decimal value, all three condition (a) pairs, all three
strict condition (c) witnesses, condition (b) and the 400/400 certification all reproduce
exactly. Every run was deterministic. I found no mismatch in the claimed value or the claimed
properties, and nothing the claim rests on is missing. The defects listed below are in
supporting prose and metadata, and none of them changes a claimed digit.

Read this verdict with its limit in mind, which the claim also states: the 274 decimals are an
asymptotic determination. The certificates bound arithmetic amplification only. Nothing here
bounds the error from truncating the model, so "beta agrees to 274 decimals" is established
in the criterion's operational sense (conditions (a), (b), (c) and certified brackets), not as
a theorem.

## The definition I checked against (quoted from REPRODUCE.md section 0)

    E_m(|x|) = min over p of degree <= m  of  max over x in [-1,1] of | p(x) - |x| |
    Bernstein's constant is beta = lim_{n->inf} 2n E_2n(|x|).
    E_2n(|x|) = E_n(sqrt t) on [0,1]

I re-derived the reduction myself. The best approximation to an even function is unique and
therefore even, and it equals q(x^2) with deg q <= n.

## What I did, and the results

1. Integrity. `sha256sum -c MANIFEST.sha256` passed on all 30 files, and the folder holds
   exactly those files plus the manifest. `object/certificates.sha256` passed. I re-checked
   both manifests at the end (original folder and copy) and both still pass.

2. My own certificate checker, written before I opened any code, run on all 400 rows.
   - Lower bound (de la Vallee Poussin). There are n+2 points in s, strictly increasing,
     inside [0,1]. g(s) = p(s^2) - s with p(t) = sum c_k T_k(2t-1) has proven strict alternating
     signs at those points, and min |g(s_i)| >= L is proven.
   - Upper bound. I re-derived the argument instead of using subdivision.
     g'(s) = -1 + sum_{k>=1} 2k a_k s^(2k-1) has n+1 coefficients, so by Descartes' rule it has
     at most n positive roots. The n root intervals are confirmed to lie in (0,1], to be
     pairwise disjoint and ordered, and each has a proven strict sign change of g', so they
     exhaust the critical points. sup|g| is then max(|g(0)|, |g(1)|, |g(m_j)| + M2 r_j^2/2),
     where m_j is the midpoint and r_j the half-width. M2 = sum |c_k| (2k)^2((2k)^2-1)/3 bounds
     |g''| by V. A. Markov's inequality, since p(s^2) = sum c_k T_{2k}(s). The check confirms
     that this maximum is <= U.
   - Arithmetic. I used python-flint arb balls at 3200 bits. Each ball is converted to an
     exact dyadic interval and every decision is made in exact rationals; undecided cases
     would escalate precision and then fall back to exact evaluation.
   - Self-tests. I compared my Clenshaw evaluation of g and g', in exact and in arb form,
     against an independent exact monomial-form evaluation on rows 1, 2, 3, 5, 10 and 30, at
     the alternation points and the root-interval midpoints: 0 mismatches. I injected 20
     kinds of defect into each of rows 2, 37, 150 and 333, 80 mutated rows in all: L raised
     by 2^-200 and by 2^-1500 relative, U lowered likewise, a coefficient digit flipped at
     positions 300 and 440, a point digit flipped at position 200, points swapped, a root
     interval dropped, duplicated, shifted off its root, widened by 1e-100 or started at 0, n
     mislabelled, coefficients negated, L and U swapped, a point outside [0,1], points read as
     t, a point dropped, and scientific notation. My checker rejected all 80 and accepted
     none. The four-readings table for the n=1 anchor in CLAIM.md and REPRODUCE.md reproduces
     exactly.
   - Result. All 400 rows pass (n = 1..400 contiguous). Row 1 is exactly [1/8, 1/8]. The
     smallest margin of min|g| over L is about 1e-702.7 relative and of U over the bound about
     1e-702.1 relative, which matches REPRODUCE.md's "about 1e-703". The largest relative
     width is 1e-440.4, at row 149, and every row clears 1e-60. No exact fallback was needed
     and no row needed more than 3200 bits. The row fields `verdict`, `clears_1e-60`,
     `exact_recheck.ok`, `solver_converged` and the 80-decimal rounded fields all agree with my
     results.
   - Two full runs produced byte-identical output.

3. My own exact-rational extrapolation (Fraction), written from the model statement. The
   weights are w_i = prod n_i^2/(n_i^2 - n_j^2) and f(n_i) lies in [2 n_i L_i, 2 n_i U_i]. A
   block pins d decimals when floor(lo 10^d) = floor(hi 10^d), and a pair licenses the common
   prefix of its two blocks' pinned strings.
   - Condition (a): 10-214|215-333, 40-220|221-333 and 80-230|231-333 pin 367/345, 365/348 and
     363/352 and license 281, 285 and 279. The three licensed strings agree with each other
     on all 279 decimals. All six blocks reproduce all 274 claimed decimals, and 279 - 5 = 274.
     The continuation after decimal 274 is 98567 (98567872180 from the 285-decimal pair), so
     the claimed string is a truncation.
   - Condition (c), strict: 214->257, 220->264, 230->276 and 333->400 are all >= 6/5 in exact
     rationals. The witnesses license 326, 328 and 334, and every block reproduces all 274
     decimals.
   - Condition (b): the first 50 claimed decimals equal b-file terms a(0..49). The live
     re-fetch of the b-file (HTTP 200, 291 bytes) is byte-identical to record/b073001.txt and
     has 50 terms. The A073001 text entry is revision #41 of Aug 30 2026, has 50 terms and
     carries keyword `more`. D = 274 >= 60 and > 50. I did not re-run the literature-search
     part of the criterion, which is outside a reproduction.
   - Every named-design figure I recomputed matches CLAIM.md and DESIGN_PROVENANCE.md sections
     1 to 4: 247, 261, 275, the 298-decimal reference (it agrees with the 334-decimal one on
     all 298), 266/265, 279/277, 267 wrong at 267, 276 wrong at 273, the two gapped 279s that
     are correct to 275, 307/303, 303/299, 301/297, 278 wrong at 276, 277/275, 276/274, 319,
     parity [96,333] at 276/276 pinning 384/384, the parity splits [114,333], [122,333] and
     [130,333] wrong at 267, 263 and 258, [50,333] overclaiming by 1, and the single-block
     pins and accuracies 371/247, 345/305, 367/281, 363/283 and 352/279.
   - Two runs produced identical output.

4. My own exhaustive enumeration, which reproduces the claim's "1,126,409-pair" figures that no
   shipped program reproduces. I built a Neville triangle at x=0 in arb at 4000 bits for every
   contiguous block. The radius is |P_B(0)| for the data (-1)^i r_i, because the weights
   alternate in sign. Each ball is widened by its own radius before any digit decision. This
   fast path matched my exact-rational intervals on 21 named blocks with 0 mismatches.
   - There are 77,421 blocks with at least 8 nodes and 9,585,345 adjacent pairs.
   - Pairs licensing >= 240: 1,126,409. Pairs licensing >= 276: 466,132. Both are exact
     matches.
   - Overclaims, scored against the 334-decimal reference: 2,481 and 1,562. Of these, 27 are
     pairs that license more than 334 and are therefore clipped, which leaves 2,454 and 1,535
     unclipped, an exact match. The largest unclipped overclaim is 4, also a match. The
     histogram at >= 240 is {0: 1123928, 1: 2136, 2: 287, 3: 26, 4: 5}.
   - Contradictions: 935 and 16 match only when measured against the superseded 276-decimal
     string. Against the 274 claimed decimals they are 907 and 0 (see defect 1).
   - No adjacent pair licensing 275 or more contradicts the 274 claimed decimals; the
     highest-licensing contradicting pair licenses exactly 274. The best adjacent pair with
     a >= 96 and b <= 333 is 96-232|233-333 at 275, a match.
   - Two runs produced identical output.

5. My own version of the search in DESIGN_PROVENANCE.md section 6 item 7, which the claim says
   is not reproduced by anything shipped. I took every adjacent pair with b <= 333, 5,410,240
   pairs in all. I applied the strict step a-k|k+1-b -> a-ceil(1.2k)|ceil(1.2k)+1-ceil(1.2b),
   which reproduces the claim's own three witnesses. 5,403,668 pairs satisfy (a) for their own
   licensed D and have a witness that reproduces all D decimals. None of them contradicts the
   274 claimed decimals, and that holds at every threshold D >= 0, 100, 200, 240 and 274. Of
   the 6,358 pairs that do contradict the claim, none passes the step. Two runs produced
   identical output.

6. The post-results edit. My own textual diff of the source after each module docstring,
   comments included, shows that 12-01 and 12-02 are identical and that 12-03 differs from
   both in exactly one line, `CLAIM_D = 276` -> `CLAIM_D = 274`. The four-line AST check in
   REPRODUCE.md prints True four times. The 12-03 program, run twice without an output
   argument, gives byte-identical stdout. Two runs with an output argument differ only in the
   echoed output path, and the file they write is byte-identical to
   object/beta_decimals_274.txt. Every figure it prints equals mine.

7. Other shipped programs, each run twice: measure_overclaims, design_survey,
   extrapolate_v2_certified and extrapolate_parity each gave byte-identical stdout across the
   two runs. Their figures agree with mine, including 298 at m = 151 for the v2 program. The
   documented cold rebuild `certify_ladder_v2.py 1-4 120 0 - --solver=remez4` gave PASS on
   all four rows and E_1 = 1/8 exactly. My checker accepts the rebuilt rows, they contain the
   shipped brackets, and the two runs' numeric fields are identical.

## Defects, worst first (none changes my verdict)

1. A contradiction count is labelled with the wrong target. REPRODUCE.md sections 4 and 5,
   DESIGN_PROVENANCE.md sections 2, 3 (note 3) and 4 (item 4), and the docstring of
   code/extrapolate_disjoint_2026-12-03.py all say that 935 pairs (16 among those licensing
   >= 276) "contradict the claimed digits". Against the 274 claimed decimals the counts are
   907 and 0. The figures 935 and 16 reproduce exactly only against the superseded 276-decimal
   string. CLAIM.md's own table says "this claim's source digits", which is ambiguous. The
   error runs against the claim's own interest and does not touch the value. Read literally,
   though, it is a stated property that does not hold as written.
2. An exclusion is not stated. The overclaim counts 2,454 and 1,535 leave out 27 pairs that
   license more than the 334-decimal reference, so their overclaim cannot be measured, and
   "the largest overclaim measured anywhere is 4" holds only for measurable pairs. The
   documents give the clipping rule in general terms but never say that 27 pairs were
   dropped from these counts.
3. The certificate metadata is misleading. In all 400 rows `relative_width` and
   `exact_recheck.relative_width` are 0.0. That is a double-precision underflow: the true
   widths are 1e-440 to 1e-444, and only row 1 is genuinely exact. REPRODUCE.md documents this
   kind of underflow for an extrapolator's closing line but not for these certificate fields.
   The claim's arithmetic uses only the exact `_man_exp` fields, so nothing is affected.
4. Objects named by the pre-registration are not in the folder. PREREG.md names
   `code/dvp_check.py` as "the checker" and cites BRIEF.md, data/criterion_verbatim.txt and
   LOG.md. None of these ships. The certifier that does ship is a different program, and I
   found no account in the documents of how the two relate. The certificates check
   themselves, as my own checker shows, so reproduction is unaffected. It is a gap in
   provenance only.
5. Some quoted figures cannot be reproduced from the folder:
   - CLAIM.md's "19 to 24 pinned decimals" cost on a ladder to n = 486 needs rows 401-486,
     which do not ship. Only the cap-333 figure of -19 (215-333 pins 345, 258-400 pins 326) is
     checkable, and it matches.
   - RESULT_extension_2026-12-02.md cites code/extrapolate_extension_2026-12-02.py,
     code/diagnose_*.py and logs, none of which ships.
   - 239/300 and the 16,950-pair search are disclosed as not reproducible. My step 5 is an
     independent analogue of the second, and it supports it.
   - The "ten-decimal rigorous enclosure" has no citation in the folder.
   The claim says it depends on none of these.
6. The program has a fragile check and a manual comparison. Its condition (c) test compares
   float quotients `rA < 1.2` at the exact boundary values 264/220 and 276/230. The verdict
   is right (both equal 6/5 exactly, which I checked in rationals), but it rests on float
   rounding. The program also never compares its value with object/beta_decimals_274.txt;
   that comparison is left to the reader.
7. The pre-registration documents are inconsistent, and this is partly disclosed.
   PREREG_extension's amendment says the claim is being reduced "to 275", which
   DESIGN_PROVENANCE section 2 corrects. RESULT_extension computes D with MARGIN 3 after the
   13:55Z amendment had replaced it with 1 + M; its section 3 explains why that does not
   matter.
8. Design choice and margin were set after the digit counts were known. The claim discloses
   this as its largest weakness, and the margin rule's M = 4 was already known over these
   rows. My enumeration limits the damage: every adjacent pair licensing >= 275 gives the same
   274 decimals, and no (a)+(c) adjacent pair with b <= 333 contradicts them. Gapped pairs are
   less robust; 9-207|311-400 licenses 276 and is wrong at 273, as disclosed. One adjacent
   example the documents do not name, 36-209|210-312, licenses exactly 274 and is wrong at
   decimal 273. That is why a margin is needed at all.
9. The method differs from VERIFICATION_METHOD.txt. That file asks for the upper bound "by
   interval subdivision" on 10 random rows. I used a root-count and Taylor argument, which I
   re-derived and proved above and which is rigorous, and I covered all 400 rows rather than
   a sample.
10. Partial win p1 says "all n <= 200", but there is no n = 0 row. E_0 = 1/2 is trivial, and
    CLAIM.md discloses the gap. This has no bearing on the full claim.

pass: true
