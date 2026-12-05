# Honesty gate (kit/RUN.md step 7)

status: CONFIRMED_SOLUTION
confirmed_scope: From the 400 de la Vallee Poussin certified rows of `object/certs_exact_1-400_dps450.jsonl`, an independent exact-rational re-derivation reproduces all 274 decimals of `object/beta_decimals_274.txt` as the agreed prefix of each of three pairs of disjoint n-ranges (agreeing on 279, 281 and 285 decimals) and of three strict +20% witnesses (326, 328 and 334), with the first 50 decimals matching, blind, the 50-term A073001 copy in `record/b073001.txt`, so D = 274 satisfies every enumerated clause of the full criterion against the comparator as last recorded on 2026-12-03 - but nothing in this folder establishes that decimals 273 and 274 are correct digits of beta, because the gapped pair `9-207 | 311-400` is of the pre-registered condition (a) class, licenses 276, disagrees at decimal 273, and the row needed to apply condition (c) to it is not shipped here.

That sentence is the CRITERION panelist's own, verbatim, per kit/RUN.md step 7. It is
deliberately narrower than the claim's headline, and the clause after the dash is the panelist's
and not a hedge added here. Two notes on reading it:

- It names paths **relative to the claim folder** the panel read, as the kit requires. In this
  package `object/certs_exact_1-400_dps450.jsonl` is not shipped - it is 177 MB - and appears as
  the 0.55 MB bounds extract `object/certs_bounds_1-400_dps450.jsonl` plus 12 full certificate
  records; `record/b073001.txt` appears as the extracted cell in `the-record-we-beat/RECORD.md`.
  See `object/CERTIFICATES.md` and the downgrade list below.
- The comparator was re-fetched **live after** that sentence was written, and had not moved. See
  the next section.

## The panel

Three fresh contexts read `claim_r16` - the exact folder this package is built from - each given
only the claim folder and its own lens text from kit/RUN.md with nothing added. None could read
`panel/`, and none knew any earlier round existed.

| skeptic | verdict file | claim read | verdict |
|---|---|---|---|
| REPRODUCE | `reproduce.md` | `claim_r16` | **pass: true** |
| CRITERION | `criterion.md` | `claim_r16` | **pass: true** |
| NOVELTY | `novelty.md` | `claim_r16` | **pass: true** |

`claim_r16` verified 34/34 against its own `MANIFEST.sha256` before and after every round, and
all three panelists confirmed they left no file behind.

**The live comparator, fetched by the NOVELTY panelist.** `https://oeis.org/A073001` at
2026-12-05T15:09:10Z, HTTP 200, 17409 bytes: DATA field 50 single-digit terms, OFFSET `0,1`,
KEYWORD `cons,nonn,more`, STATUS `approved`. `https://oeis.org/b073001.txt` at
2026-12-05T15:09:26Z, HTTP 200, 291 bytes, sha256
`3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`. **Digit count read live: 50.**
The literature search was re-run the same day. This closes the two clauses CRITERION had to
record as open, since it and the REPRODUCE panelist both worked without network access.

Per kit/RUN.md step 7, if that fetch is more than 6 hours old when the claim is filed it must be
re-fetched before filing. kit/SUBMIT.md step 3 requires `check_run.py --package` to be re-run at
that moment in any case.

### A question one panelist raised and another settled

The CRITERION panelist found that `record/b073001.txt` begins
`# A073001 (b-file synthesized from sequence entry)` while `record/PUBLISHED_RECORD.md` reports
those same 291 bytes and that same digest as the body of an HTTP 200 fetch, and concluded that
"those two statements cannot both be literally true" - a defect in the file condition (b) is
decided against. The arithmetic it did is right: a 51-byte header plus ten 4-byte and forty
5-byte data lines is exactly 291.

Its inference is **wrong**, and the NOVELTY panelist's live fetch is what shows it: the b-file
fetched from OEIS at 2026-12-05T15:09:26Z is byte-identical to the shipped copy, header
included, with the same digest. The header is OEIS's own server-side wording for a b-file it
generates from the sequence entry, which is what the REPRODUCE panelist independently called it
("the standard OEIS auto-generated header"). `PUBLISHED_RECORD.md` is accurate and the shipped
comparator is the live artifact. Recorded here because one panelist's finding is being set aside,
and that should be visible rather than quietly dropped.

## Downgrades considered, one by one

kit/RUN.md step 7 lists eleven grounds for downgrading. Each was checked.

1. **A hedging panelist.** The nearest thing to one, and the hardest call in this gate. The
   CRITERION panelist passed condition (a) only because the criterion's own parenthesis nominates
   "extrapolation from two disjoint ranges of n" as an instance of "two independent
   determinations", and wrote that on the ordinary meaning of "independent" - one solver, one
   certifier, one extrapolator, one asymptotic model, differing only in which rows each reads -
   the clause fails, adding: "a reviewer who thinks 'independent' must carry its ordinary weight
   regardless of the examples should read this verdict as a fail." Judged **not** a hedge: the
   verdict itself is unconditional, the ambiguity is in the criterion's wording rather than in
   the panelist's confidence, and the criterion resolves it by naming this exact construction.
   **A reviewer who reads it the other way should treat this package as `PROMISING`, and the
   sentence above is quoted so that choice is available without reading the whole verdict.**
2. **A reproduction mismatch.** None. The REPRODUCE panelist verified all 400 rows exhaustively
   from a checker it wrote from the definition before opening `code/`, fed **its own** brackets
   rather than the certificates' asserted bounds into its own extrapolation, and reports not one
   mismatch across roughly 120 numeric assertions that depend only on rows `n <= 400`.
3. **A value not strictly better than the live table.** 274 > 50 read live today. On the harsher
   reading the NOVELTY panelist adopted unprompted - counting the 107 decimals publicly readable
   in A073001's withdrawn revision #37 - 274 > 107. Both strict.
4. **A stretched criterion or hidden quantifier.** Ten were hunted and documented by the
   CRITERION panelist. Two matter: the "independent" reading at item 1; and that **condition (a)
   is existentially quantified** - it asks that two determinations agree, not that no two others
   disagree. Meeting it is therefore a weaker fact than "274 correct decimals of beta", which is
   why the confirmed_scope says *reproduced* rather than *correct* and names the rival.
5. **A scope wider than what was reproduced.** The confirmed_scope is the panelist's own and is
   narrower than the claim's headline. But note a gap between the scope and **this package**: the
   sentence describes a re-derivation from 400 certified rows, and the package ships enough to
   re-derive the digits (the bounds extract) plus enough to verify 12 rows' brackets from the
   definition, not 400. The 400-row verification is a panelist's, done against the claim folder,
   not something a reader of this package alone can repeat.
6. **A sample presented as complete.** `verify-it-yourself/run_checks.sh` checks 12 of 400
   certificates and says so in its own output, in `README.md` and in `object/CERTIFICATES.md`.
   The 12 are the bank's prescribed draw - 10 from `random.Random(20261201).sample(range(1,401),
   10)` with the seed stated so the draw can be repeated, plus the two exactly-known anchors.
7. **A capped search used as an exclusion.** Present, disclosed, and it bears on the number 274
   rather than on any clause. The claimed length is `279 - (1 + M)` with `M = 4` the worst
   overclaim over adjacent pairs licensing 240 or more with `n <= 400`. The margin rule's own
   wording states no licence window; with no window `M = 5` (273), and over condition (a)'s own
   class with gaps allowed `M = 7` (271). That enumeration is **not shipped and was never run by
   us** - it is reviewers' - and its maximality is unverified by any panelist. The full criterion
   requires no margin at all, so 279, 274, 273 and 271 each satisfy every enumerated clause; this
   is the sharpest objection to the specific number 274 and `CLAIM.md` says so itself.
8. **A probable prime used as a proof.** Not applicable.
9. **A table value obtained by evasion.** No. The NOVELTY panelist hit two refusals - GitHub code
   search HTTP 401 and Semantic Scholar HTTP 429 - recorded both, retried neither, and attempted
   no mirror or alternate route. The primary status source answered 200 on one honest request.
   The residual gap is that worldwide source-file search was not possible; it is scoped in
   `novelty.md` section 5 rather than papered over.
10. **Several objects bundled as one claim.** One object, one table cell.
11. **An unresolved benchmark baseline.** Not applicable; this is not an empirical benchmark.

None of these requires a downgrade below `CONFIRMED_SOLUTION`. Items 1, 5, 6 and 7 are the ones a
reviewer should press, and item 1 is the one that could reasonably change the verdict.

## What is not claimed

Stated here because the status line alone would overstate it.

- **This is not a theorem.** The enclosures bound arithmetic amplification only. Nothing in this
  package, or known to us, bounds the error of truncating the `1/n^2` expansion; the fitted
  coefficients grow like `(k!)^2`, so no contour bound exists. The 274 decimals are an asymptotic
  determination supported by conditions (a) and (c). The strongest **proved** result on this
  constant is ten decimals (Zenodo `10.5281/zenodo.22106775`), and this claim does not compete
  with it or supersede it. The REPRODUCE panelist called this the load-bearing limitation and
  illustrated it: its own `10-60` block *pins* 422 decimals and is correct to about 72.
- **Decimals 273 and 274 are not established as correct** - see the confirmed_scope.
- **167 decimals, not 274, are new to the public record**, because decimals 51 to 107 were
  publicly readable in A073001's withdrawn revision #37 from 2026-08-24. The NOVELTY panelist
  verified those 107 are an exact prefix of our 274. Our pre-registration committed, before
  seeing them, that they would be used as neither target nor seed nor check.
- **The condition (a) ranges were chosen after their digit counts were known.** `PREREG.md`
  pre-registers the design *class*, not the ranges. That cannot be repaired by re-checking.
- **A defect no reviewer had reported before this round**, found by the REPRODUCE panelist:
  `how-we-built-it/remez3.py` and `remez4.py`, run as their own usage lines document, target their
  default output at the claim folder itself (`RUN = os.path.dirname(HERE)`, then
  `open(rowfile, "w")` unconditionally, with no `os.makedirs` anywhere). Today the write raises
  `FileNotFoundError` because no `result/` directory exists, which is why the attested folder is
  intact; with such a directory present it would write into it and invalidate the manifest. Pass
  `--out=` to redirect. The panelist declined to run either program for this reason.
- **No public archive URL exists for the full 177 MB certificate set.** Its name, row count,
  byte count and sha256 are recorded in `object/CERTIFICATES.md`, with two honest routes to it -
  rebuild (about 12 hours on 7 workers, measured) or ask. kit/SUBMIT.md asks that an oversized
  file be listed with a public archive URL its owner created; that URL does not yet exist, and
  this is the one requirement of section 1 this package does not meet.

## A standard-setting failure by the operator, disclosed

This bears on how the full panel record below should be read.

From `claim_r10` onward the operator's panel brief added a rule the review kit does not contain:
that a material defect in the documentation fails the claim even when no claimed number changes.
The kit's REPRODUCE lens says "Fail on any mismatch, missing object or non-determinism", and
kit/RUN.md adds "Default to false unless it can genuinely confirm" - neither of which settles
whether a false sentence that no number depends on is such a mismatch. The `claim_r12` panelist
quotes the added rule back directly: "Under the stated rule, which fails a claim for any false
statement, internal contradiction or overstatement of evidence, this is pass: false. None of the
defects changes a claimed digit."

Three rounds (`claim_r7`, `r8`, `r9`) judged the claim under the kit's own wording and returned
`pass: true`; six (`r10` to `r15`) judged it under the stricter wording supplied by the author of
the claim and returned `pass: false`, every one of them stating that the mathematics reproduces
and no claimed digit changes. The operator's workspace carries a standing rule of "fair, not
strictest - commit only to bank requirements, no self-invented stricter gates", and the added
rule broke it. The rounds behind the present status were briefed on the kit's lenses verbatim,
with nothing added.

**This does not excuse the six rounds' findings, which were real.** Several were false statements,
and some ran in the claim's own favour - "six" parity survivors where the strict reading gives
fifteen, and "condition (c) filters the class" where 12,347 class pairs still contradict after
the step. They needed correcting whatever gate was in force. The failure was in how the verdicts
were elicited, not in what the panelists found.

An earlier version of this gate also stated, in its `confirmed_scope` and again in a bolded
sentence, "No REPRODUCE panelist has returned `pass: true` on any claim in this family above 247
decimals." That was true when written and became false when the `claim_r7` round - which this
same file had asked for by name - returned `pass: true`. The file was never updated and went on
asserting the absence of verdicts stored beside it. Separately, that version shipped the
**247-decimal** claim's `reproduce.md`, `criterion.md` and `novelty.md` as this package's three
canonical panel files while describing two of them as verdicts on the 276-decimal claim, which is
why the mismatch went unnoticed. All three have been retired under explicit names and replaced by
the `claim_r16` rounds above.

## The full panel record

Every REPRODUCE verdict from this run ships here, passing and failing alike, so the sequence can
be read rather than summarised.

| verdict file | claim read | decimals | verdict |
|---|---|---|---|
| `reproduce.md` | `claim_r16` | **274** | **pass: true** |
| `criterion.md` | `claim_r16` | **274** | **pass: true** |
| `novelty.md` | `claim_r16` | **274** | **pass: true** |
| `criterion_r8_claim_r8.md` | `claim_r8` | 274 | pass: true |
| `novelty_r8_claim_r8.md` | `claim_r8` | 274 | pass: true |
| `reproduce_r9_claim_r9.md` | `claim_r9` | 274 | pass: true |
| `reproduce_r8_claim_r8.md` | `claim_r8` | 274 | pass: true |
| `reproduce_r7_claim_r7.md` | `claim_r7` | 274 | pass: true |
| `reproduce_r15_claim_r15.md` | `claim_r15` | 274 | pass: false |
| `reproduce_r14_claim_r14.md` | `claim_r14` | 274 | pass: false |
| `reproduce_r13_claim_r13.md` | `claim_r13` | 274 | pass: false |
| `reproduce_r12_claim_r12.md` | `claim_r12` | 274 | pass: false |
| `reproduce_r11_claim_r11.md` | `claim_r11` | 274 | pass: false |
| `reproduce_r10_claim_r10.md` | `claim_r10` | 274 | pass: false |
| `reproduce_r6_claim_r6.md` | `claim_r6` | 276 | pass: false |
| `criterion_claim_r2_247_superseded.md` | `claim_r2` | 247 | pass: true |
| `novelty_claim_r2_247_superseded.md` | `claim_r2` | 247 | pass: true |
| `reproduce_claim_r2_247_superseded.md` | `claim_r2` | 247 | pass: true |
| `reproduce_round1_superseded.md` | round 1, 247 claim | 247 | pass: false |

A verdict attests the bytes it read. Only the first three read the folder this package is built
from; the rest are history, and are shipped so that the path to it is inspectable.

`gate_claim247_inherited_superseded.md` is the gate document a previous package wrongly inherited
from the 247-decimal claim; `WITHDRAWN.md` in `outbox/2026-12-01-sapereaudeai-544d8501/` records
that package, which shipped a 276-decimal object under a 247-decimal attestation and was never
submitted. `REDACTIONS.md` records the one change made to the panel files after the gate: scratch
and workspace paths replaced by placeholders, because they contain the operator's account name.
