# Honesty gate (kit/RUN.md step 7)

status: CONFIRMED_SOLUTION
confirmed_scope: The 334 truncated decimals in claim/object/beta_decimals_334.txt are reproduced exactly, by the authors' program and by an independent re-derivation, as the common value of three pre-registered Richardson-type extrapolations in 1/n^2 over pairs of disjoint ranges of n with largest n = 405 (block agreement 342, 351 and 339 decimals) and of three witnesses with every block's largest n raised by 20% to 486 (agreement 411, 423 and 408), computed from the bracketed E_2n(|x|) values in claim/object/certs_bounds_1-486_dps600.jsonl, with the first 50 decimals equal to OEIS A073001 (50 decimals when re-fetched live on 2026-12-06); this is an asymptotic numerical determination that assumes the 1/n^2 model and bounds no truncation error, not a theorem, its two determinations are independent only in the criterion's disjoint-ranges sense (one solver, one certifier, one model), its 5-decimal margin is a pre-registered fallback rather than a measured bound, and only 17 of the 477 rows it uses carry a full certificate in the package (11 of them re-verified here from the definition), the other 460 resting on the authors' certifier and an external archive this review did not download.

That sentence is the CRITERION panelist's own, verbatim and on one line, per kit/RUN.md step 7.
It is deliberately narrower than the claim's headline. Three notes on reading it:

- It names paths **relative to the claim folder** the panel read. In this package
  `claim/object/...` is `object/...`.
- **"17 of the 477 rows" is right, and sharper than the figure used elsewhere in this package.**
  The claim's lowest block starts at `n = 10`, so it uses rows 10 to 486 - 477 rows. Nineteen full
  certificates ship, but two of them (`n = 1`, `n = 2`) are below that range, so only 17 of the
  rows the claim actually uses carry one, and only 11 of those are re-verified by the package's own
  checker. The package's own "19 shipped, 13 checked" counts the two low anchors; both pairs of
  numbers are correct and they count different sets.
- **"an external archive this review did not download" is true of CRITERION and not of the
  panel.** The REPRODUCE panelist did download the published full set and checked **all 486 rows**,
  by an upper-bound method of its own that uses neither a root count nor a Markov constant. That
  does not change the scope sentence, which is quoted as written, but a reader should know the gap
  it names was closed by another panelist.

## The panel

Three fresh subagent contexts, each given only `claim_334/` and its own lens text from
kit/RUN.md with nothing added, none able to read `panel/`, none told that any earlier round
existed. No lens was role-played: all three are separate contexts, as kit/RUN.md requires.

| skeptic | verdict file | bytes | verdict |
|---|---|---|---|
| REPRODUCE | `reproduce.md` | 20,623 | **pass: true** |
| NOVELTY | `novelty.md` | 21,142 | **pass: true** |
| CRITERION | `criterion.md` | 17,649 | **pass: true** |

Each was permitted to read the package's prose **only after its own conclusions were fixed**, so
that false prose could still be caught without anchoring the verdict on the authors' framing. It
worked: 17 prose defects were found across the three, and six of them were statements this
package was asserting as fact. They are listed under "Post-panel changes" below.

**The live comparator, fetched independently by two panelists and a third time by REPRODUCE.**
`https://oeis.org/A073001` at 2026-12-06T17:56:22Z, HTTP 200, page sha256 `6909fb7c...a8675`: 50
DATA terms, OFFSET `0,1`, KEYWORD `cons,nonn,more`, STATUS `approved`, revision #41 live with no
pending draft. `https://oeis.org/A073001/b073001.txt` at 17:56:45Z, HTTP 200, 291 bytes, sha256
`3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`. The CRITERION panelist
repeated both at 17:58Z and REPRODUCE re-fetched the b-file at 18:22:48Z; all agree.
**Digit count read live: 50.** 334 > 50.

Per kit/RUN.md step 7, if that fetch is more than 6 hours old when the claim is filed it must be
re-fetched once more before filing, and kit/SUBMIT.md step 3 requires `check_run.py --package`
to be re-run at that moment in any case.

## Downgrades considered, one by one

kit/RUN.md step 7 lists eleven grounds. Each was checked against all three verdicts.

1. **A hedging panelist.** Present in the same form as on the previous claim for this target, and
   again the hardest call here. CRITERION passed condition (a) only because the criterion's own
   parenthesis nominates "extrapolation from two disjoint ranges of n" as an instance of "two
   independent determinations", and recorded that on the ordinary meaning of "independent" - one
   solver, one certifier, one extrapolator, one asymptotic model, differing only in which rows each
   reads - the clause fails. Its scope sentence carries that limitation in its own words
   ("independent only in the criterion's disjoint-ranges sense"). Judged **not** a hedge: the
   verdict is unconditional, and the ambiguity is in the criterion's wording rather than in the
   panelist's confidence. **A reviewer who reads "independent" as carrying its ordinary weight
   regardless of the criterion's examples should treat this package as `PROMISING`**, and that
   reading is quoted here so the choice is available without reading the whole verdict.
2. **A reproduction mismatch.** None, and the check was unusually strong. REPRODUCE wrote its own
   checker from the definition, recorded its programs' hashes **before** opening `code/`, verified
   all 486 rows of the published archive (not a sample), and derived the upper bound by a different
   method from ours - an adaptive cover with degree-24 Taylor models and a rigorous Cauchy tail
   bound, instead of our Descartes count plus Markov bound. Every row's bracket holds; no piece of
   its cover failed and no row needed bisection. Its independently proven supremum sits only
   5.2e-911 to 6.5e-622 below our `U`, so our upper bounds are tight rather than loose. Its own
   exact-rational extrapolation reproduced all six agreements exactly (342, 351, 339, 411, 423,
   408) and the claimed string as the common prefix of all 24 interval ends.
3. **A value not strictly better than the live table.** 334 > 50, read live three times today. On
   the harsher reading NOVELTY adopted unprompted - counting the 107 decimals publicly readable in
   A073001's withdrawn revision #37 - 334 > 107. It also exceeds our own previous filing, 274.
   All strict.
4. **A stretched criterion or hidden quantifier.** Hunted by CRITERION and documented. The
   load-bearing one is that **condition (a) is existentially quantified**: it asks that two
   determinations agree, not that no two others disagree. Meeting it is therefore weaker than "334
   correct decimals of beta", which is why the scope sentence says *reproduced* rather than
   *correct*. **One thing is materially better here than on the previous claim**: there, a rival
   of the pre-registered class licensed 276 decimals and disagreed at decimal 273 - inside the
   claimed range. Here no contradicting design found by us or by REPRODUCE licenses 334 or more,
   and every design that licenses `>= 334` agrees with every claimed decimal. The worst overclaim
   either search found is 2, against a margin of 5.
5. **A scope wider than what was reproduced.** The scope is the panelist's own and is narrower
   than the headline. The gap it names - that a reader of the package alone verifies 11 of the 477
   rows it uses, not all of them - is real, is stated in the scope sentence itself, and is the
   reason the full set was published rather than merely hashed. REPRODUCE closed it from the
   archive; a reader can repeat that.
6. **A sample presented as complete.** **This ground was genuinely present in the package the
   panel read**, and REPRODUCE found it: README item 1 said the checker verifies "the de la Vallee
   Poussin bracket of each shipped full certificate" while checking 13 of 19, and `verify.py`'s
   own docstring still said "fifteen" and named two skipped rows when it skips six. Those were
   stale figures from the previous package, not a claim about completeness, and the same README
   stated the 13-of-486 sample plainly a few lines later - but the wording was wrong and is now
   corrected throughout. **The correction postdates the panel**; see the next section.
7. **A capped search used as an exclusion.** Present and disclosed. Both enumerating programs stop
   on a wall-clock budget (3,300 s and 2,700 s), so the figure "12,070 designs" is a measurement
   of this machine, and REPRODUCE confirmed the count is machine-dependent. The margin of 5 is the
   pre-registered **fallback** that took effect because the searches established no overclaim at
   all; it is not a measured bound, and `M` is nowhere bounded above. The direction saves it: the
   rule is `max(5, 1 + worst found)`, so a shorter search can only make the claim shorter. This is
   the sharpest objection to the specific number 334, and the package says so itself.
8. **A probable prime used as a proof.** Not applicable.
9. **A table value obtained by evasion.** No. NOVELTY hit a JavaScript bot challenge on Google
   Scholar, did not retry it, attempted no alternate route or mirror, and recorded it as needing a
   human check. Two earlier A073001 fetches in this run returned 403 to a Python `urllib` default
   user agent; neither was retried, and no user agent, cookie or network exit was rotated. The
   primary status source answered 200 on honest single requests.
10. **Several objects bundled as one claim.** One object, one table cell. **But a related risk is
    live and is not this gate's to settle**: our previous submission for this same target
    (274 decimals) is still an open draft pull request. If both remain open, a reviewer could
    reasonably see two claims on one cell. The operator's decision is needed on whether the earlier
    one is closed as superseded before this is filed; NOVELTY noted that our own
    `PREREG_precision_2026-12-05.md` section 9 says it should be marked superseded.
11. **An unresolved benchmark baseline.** Not applicable; this is not an empirical benchmark.

None of the eleven requires a downgrade below `CONFIRMED_SOLUTION`. Items 1, 5, 7 and 10 are the
ones a reviewer should press, and **item 1 is the one that could reasonably change the verdict.**

**No stricter gate was invented.** The workspace's standing rule is "fair, not strictest - commit
only to bank requirements". The claim is measured against the bank's enumerated clauses and
nothing else: `D = 334 >= 60`; strictly greater than the live comparator; (a) met on the
criterion's own named construction; (b) the first 50 decimals match; (c) all three witnesses pass
under the **strict** reading, where every block's largest `n` rises by at least 20%, not merely
the larger of the two; and every `E_2n` used carries a de la Vallee Poussin bracket. A previous
round on this target recorded that an operator-added rule - failing a claim for any false
sentence even when no number changes - broke that standing rule, and it was not reinstated here.

## Post-panel changes, recorded because a verdict attests the bytes it read

All three verdicts were returned against `claim_334/` and the package as it stood at
2026-12-06T21:16Z. Every change made afterwards is listed here. **Not one of them alters an
object, a digit, a bracket, or any figure the claim depends on**; all are corrections to prose,
plus two stale comments inside the checker.

Six were statements this package asserted that a panelist showed to be **false**:

| # | what was asserted | why it is false | where |
|---|---|---|---|
| 1 | every row has `(U-L)/L <= 1e-591` | worst row `n = 28` is `2.08e-591`, which is above `1e-591`; `< 1e-590` is the tightest round bound that holds | `HOW_WE_FOUND_IT.md`, `object/CERTIFICATES.md`, `README.md` |
| 2 | "no floating-point step anywhere in the chain" | Arb ball arithmetic carries floating-point midpoints; it is rigorous, which is a different claim from exact | `HOW_WE_FOUND_IT.md` |
| 3 | "all arithmetic is exact integer or exact rational" | the bracket check is rigorous **directed-rounding** interval arithmetic on `decimal`, and `verify.py`'s own docstring says it is not exact | `README.md` |
| 4 | the checker verifies "each shipped full certificate" | it verifies 13 of 19 | `README.md` |
| 5 | Phase 2 "would have extended the ladder further"; the ceiling is set by truncation, "which more rows cannot move" | Phase 2 is the optional exact-integer re-check, not a ladder extension; and more rows demonstrably **do** move the ceiling - our own witnesses reach 408-423 at cap 486 against 339-351 at cap 405 | `how-we-built-it/README.md` §7 |
| 6 | "none is untestable here", and every contradicting design is gapped | REPRODUCE's larger grid found 11 contradicting designs: three are **adjacent** pairs, and one (`150-276 \| 357-450`) cannot be put through condition (c) at all, needing rows to `n = 540` | `README.md`, `HOW_WE_FOUND_IT.md` |

Five more were overstatements, corrected the same way:

- "the pre-registration's own prediction failed" - the band 333-445 **held**, at its lower edge;
  the central estimate near 445 failed, and the hedging clause named the mechanism correctly.
- "Richardson extrapolation never has a truncation bound" - too strong as a general statement;
  the claim is about *this* expansion, whose coefficients grow like `(k!)^2`.
- "the model-truncation error is common to all six" - the model **assumption** is common; the
  errors are not identical, which is precisely why the blocks disagree at a definite decimal.
- "12,070 designs, all examined" - machine-dependent, because of the wall-clock budget.
- rows 345-486 are "the whole upper block" of every determination - they are 42-49% of the claim
  pairs' upper blocks and 82-95% of the witnesses'.

Two further disclosures were **added** rather than corrected:

- That only the *rescaling* of the node designs was pre-registered, not their shape: the lower
  bounds and split fractions come from the 276-decimal claim, where
  `PREREG_extension_2026-12-01.md` says in its own opening paragraph they were "chosen post hoc".
- That our six contradicting designs are **not** of the pre-registered class - the `M` clause
  fixes adjacent pairs at cap 486, and all six are gapped at caps 360 to 400. The broader
  enumeration was a strengthening we chose, not the pre-registered test.

Three defects in `the-record-we-beat/RECORD.md` were fixed **before** the third verdict returned,
and are listed for completeness: a stale "the three 2026-12-03 rows are the most recent"; a
missing set of this round's fetch rows; and a false attribution of the timestamp
`Sun 30 Aug 2026 20:09:54 GMT` to "the record page's own body" when it comes from the revision
history page. Each correction is stated in the file rather than silently applied.

**Two stale comments inside the checker** were corrected: `verify.py`'s docstring and
`run_checks.sh`'s header said "fifteen shipped certificates", "about 390 s" and "the two it
skips". They now say nineteen shipped, thirteen checked at a measured 297 s, and name all six
skipped rows, with the arithmetic showing all nineteen would cost about 900 s - the kit's entire
single-run allowance, which it spends twice. **That this was comment-only is proven, not
asserted**: `code/prove_comment_only_2026-12-06.py` parses both versions, deletes every docstring
node, and compares the resulting ASTs and the top-level bytecode (identical on both), and
compares the shell file with whole-line comments stripped (identical, with no `#` surviving in
either stripped text, so no quoted `#` could have been mishandled).

**One finding needed no action.** REPRODUCE reported that the public release page still said the
package carries "fifteen complete certificates". It did when the panelist read it; it had already
been corrected and re-published before the verdict returned, and the live page now says nineteen
and carries the corrected width bound. Verified against the live release, not the local file.

**One finding is recorded as a failure of this package's own figure checker.** `figcheck` had
confirmed the false `1e-591` bound, because it compared `floor(log10(x))` to `-591` instead of
testing the inequality - the same mistake as the prose it was checking, so it was structurally
incapable of catching it. It now asserts the bound as a bound, plus a tightness check so the
prose cannot understate either. A checker that shares the blind spot of the text it checks is
worth recording as a lesson, not just patching.

## What is not claimed

Stated here because the status line alone would overstate it.

- **This is not a theorem.** The enclosures bound arithmetic amplification only. Nothing here
  bounds the error of truncating the `1/n^2` expansion; the fitted coefficients grow like
  `(k!)^2`, so no contour bound exists. The strongest **proved** result on this constant is ten
  decimals (Zenodo `10.5281/zenodo.22106775`), this value lies inside that enclosure, and this
  claim neither competes with nor supersedes it. REPRODUCE, which verified every bracket, says the
  same in its own words: nothing it did establishes that the decimals are digits of beta, and
  nothing could by this method.
- **The margin is a fallback, not a bound**, and `M` is not bounded above anywhere.
- **227 decimals, not 334, are new to the public record**, because decimals 51 to 107 were
  publicly readable in A073001's withdrawn revision #37 from 2026-08-24. Our pre-registration
  committed, before seeing them, that they would be used as neither target nor seed nor check, and
  they were not; the agreement is disclosed as a fact about two strings and offered as evidence
  for nothing.
- **The truncation ceiling is a measurement about these node designs**, not a theorem about what
  any design could reach - and, per the correction at item 5 above, a longer ladder is a live
  route to more decimals rather than a dead end.
- **`exact_recheck` is `null` on all 486 rows.** No row was re-checked by the independent exact
  path; it was built for the `dps = 450` ladder and was not re-run.
- **`how-we-built-it/remez4.py` writes into the claim folder if you let it.** Its default output
  path is `result/...` relative to the working directory and the write is unconditional with no
  directory creation. Today it raises `FileNotFoundError`, which is why the attested folder is
  intact; create that directory and it will invalidate the manifest. Pass `--out=` to redirect.

## Provenance of this gate

Written by the run's main session after reading all three verdict files in full, as kit/RUN.md
step 7 requires. The `confirmed_scope` line was inserted programmatically from `criterion.md`
rather than retyped, and the kit's own line-based parser and squash comparison were applied to
confirm it survives word for word. The gate **downgraded nothing and upgraded nothing**: all
three lenses returned `pass: true`, and none of the eleven grounds required a downgrade.
