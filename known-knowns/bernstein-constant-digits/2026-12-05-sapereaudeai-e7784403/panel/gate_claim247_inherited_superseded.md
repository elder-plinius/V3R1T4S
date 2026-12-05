# Honesty gate (kit/RUN.md step 7)

status: CONFIRMED_SOLUTION
confirmed_scope: The 247 decimals in `object/beta_decimals_247.txt`, obtained as the common prefix of two exact-rational 1/n^2-polynomial (Richardson-type, m = 118) extrapolations of 2n E_2n(|x|) over the disjoint node blocks n = 96..214 and n = 215..333 whose every input row carries a de la Vallee Poussin bracket I re-verified independently, match all 50 published decimals of A073001 and are unchanged when the largest n used is raised from 333 to 400, so they meet the full criterion's conditions (a)-(c) and its certification clause as an asymptotic determination of Bernstein's constant that is not a proof because model-truncation error is unbounded.

Read in full by the run's main session (2026-12-01T03:10Z) from `panel/reproduce.md`,
`panel/novelty.md` and `panel/criterion.md`, each written by a fresh-context subagent that saw
only the claim folder, each ending `pass: true`.

`panel/reproduce.md` is the **second** REPRODUCE round, on the repaired folder `claim_r2`; it is
the operative verdict and sits at that filename because it is the one the gate rests on. The
first round is kept verbatim as `panel/reproduce_round1_superseded.md`, ends `pass: false`, and
is disclosed in full below. Only the filenames were changed, after the gate and at the kit
checker's insistence that the operative verdict live at `panel/reproduce.md`; no panel file's
contents were edited.

- **REPRODUCE (round 2, `claim_r2`): SURVIVES.** Own exact-integer checker written from the
  definition before opening the authors' code. **All 400 rows verified in full, not sampled**:
  de la Vallee Poussin alternation exact, Descartes sign-change count equal to n on every row,
  root intervals exact and disjoint, and an upper bound built on its own elementary M2 rather
  than the authors' Markov bound. Relative widths 1e-443.96 to 1e-440.38. **80 injected defects
  all rejected**, including points given in t instead of s, coefficients given in the monomial
  basis, and a doubled bracket. Second route (mpmath 1500 digits, Clenshaw in the Chebyshev
  basis) agrees. Indexing confirmed structurally: `beta - 2nL` scales as n^-2 to 4 figures
  (ratio 2.772 at n=200 vs 333, against (333/200)^2 = 2.772). Own exact-rational extrapolation
  gives exactly 247 decimals, identical to the claimed file; 247 is a **plateau** across block
  sizes 119-130, not a spike. The bank's own prescribed subdivision method was additionally run
  on 14 rows and is **labelled a spot check, not a pass**.
- **NOVELTY: NOVEL.** Status source fetched once, honestly, at 2026-12-01T00:43:01Z, HTTP 200;
  the b-file is byte-identical to the copy in the claim folder, 50 decimals. Literature and code
  searched Dec 2024 - Dec 2026: nothing published exceeds 50 decimals. Every one of this repo's
  1250 pull requests and 57 issues checked **in all states**, plus TROPHY_CASE.md and
  known-knowns/: no entry on this constant. Trivial-edit test fails to produce 247 from
  anything published. The reverted 107-digit proposal is below 247 by 140.
- **CRITERION: meets the full criterion at D = 247.** Re-checked all 400 rows itself with an
  independent arb-based checker. Resolved condition (c)'s quantifier against the claim's
  interest and agreed with the conservative reading. Ran four null models: a single enclosure
  would suggest 437 digits while two blocks agree on only 17 at m=2 (so the enclosure is not
  accuracy); a deliberately wrong expansion variable agrees on 12; an all-powers-of-1/n model
  agrees on 162, all matching; a third block from rows 334..400 matches 220.

## The repair round, disclosed

The first REPRODUCE round returned **FLAWED, `pass: false`**
(`panel/reproduce_round1_superseded.md`). It
reproduced every number but found the package's own documentation wrong in ways that would make
an honest fresh checker reject every row: `coefficients` described as ascending powers of `t`
when they are shifted-Chebyshev coefficients, `points` described as values of `t` when they are
values of `s = sqrt(t)`, `root_intervals` described as zeros of the error when they enclose
zeros of its derivative, a documented command that crashed on a missing path, and a solver chain
(`remez3`, `remez2`, `remez`) that was not shipped. Those were the main session's drafting
errors, not the certifier's.

Per RUN.md step 5, the repair was made **in a new folder** (`claim_r2`) and verified again by a
**fresh** REPRODUCE context that was not told a previous round existed and was blocked from
reading `panel/`. The repair was confined to documentation plus shipping the three solver files
and a second copy of the b-file: **every object and code file is byte-identical**, verified by
digest, `object/certs_exact_1-400_dps450.jsonl` at sha256 `1c8cef41...` and
`object/beta_decimals_247.txt` at `67eae417...` in both folders. No number changed.

NOVELTY and CRITERION reviewed the pre-repair folder. Their verdicts are carried over
deliberately: both rested on the object bytes and the live sources, which the repair did not
touch, and both had independently flagged the very defects it fixed. The original `claim/` is
kept unmodified so that what each panelist actually reviewed stays auditable.

## Downgrade triggers, each one checked

RUN.md step 7 allows downgrade only, never upgrade. Every listed trigger was tested:

| trigger | finding |
|---|---|
| a hedging panelist | None. All three verdicts are unhedged; REPRODUCE's section A is headed "Do the numbers reproduce? YES". |
| a reproduction mismatch | None. 400/400 rows verified twice over by two independent fresh checkers using two different upper-bound arguments; 80 and 60 injected defects rejected. |
| a value not strictly better than the live table | 247 against 50, re-fetched 2026-12-01T00:43:01Z. Strictly better. |
| a stretched criterion or hidden quantifier | The one real quantifier is condition (c)'s "largest n used". It was resolved **against** the claim's interest: 298 decimals are available at n_max=400 and are **not claimed**, because testing +20% on them needs n_max=480, which does not exist. CRITERION reached the same reading independently and called the conservatism correct. |
| a scope wider than what was reproduced | No. The claim is 247 decimals; REPRODUCE reproduced exactly 247, byte-identical. |
| a sample presented as complete | No. The exhaustive guarantee is the 400-row root-count check; the 14-row subdivision run is explicitly labelled a spot check in the panel file. |
| a capped search used as an exclusion | Not applicable. |
| a probable prime used as a proof | Not applicable. |
| any table value obtained by evasion | None. One honest request per source, no retry after any refusal, no agent/cookie/exit-location rotation. NOVELTY's two re-sends were a 301 redirect followed to https and a 400 from an out-of-range page-size parameter - neither is a block. The earlier 403s are recorded alongside the 200s. |
| several objects bundled as one claim | One claim: the 247 decimals. |
| an unresolved benchmark baseline | Not applicable; not an empirical benchmark. |

Panel table fetch age at this gate: **2h 27m** (00:43:01Z to 03:10Z), inside the six-hour rule,
so no re-fetch was required.

## Residual caveats, recorded rather than resolved

1. **This is not a proof, and the confirmed scope says so.** The enclosures bound arithmetic
   amplification only; model-truncation error is unbounded, and the route to bounding it is
   closed permanently (coefficients grow like `(k!)^2`, so there is no disk of analyticity).
   The criterion does not ask for a bounded truncation error - it explicitly accepts Richardson
   extrapolation, which never has one - so this is disclosed scope, not an unmet condition. The
   strongest rigorous external enclosure of beta known to us certifies ten decimals, and this
   claim is contained in it.
2. **The digit count is design-dependent; the digits are not.** Ten disjoint designs license
   202 to 339 decimals and **not one contradicts the claimed string anywhere inside its own
   certified prefix** (`logs/design_dependence_2026-12-01.log`). An interleaved odd/even split
   reaches **276** at the claim's own n<=333 cap - independently confirmed by REPRODUCE at the
   same figure - so the authors' design was not the strongest available and 247 is conservative
   rather than selected for size. **276 is deliberately not claimed**: that design was tried
   after the digits were known, and choosing a design to maximise the count after seeing the
   count is the selection effect being guarded against.
3. **Our digits coincide with the 107 reverted OEIS digits.** Disclosed in
   `record/PUBLISHED_RECORD.md` and not offered as evidence; they carried no method, which is
   why the editors removed them. It bears on priority, so: decimals 51-107 were publicly visible
   before this run began, and 247 exceeds 107 by 140.
4. **Partial win p1 is short one trivial row.** There is no n=0 row, so the posted table does
   not cover p1's "all n <= 200" in the strictest reading. `E_0(|x|) = 1/2` exactly and needs no
   certificate. This does not touch the claim above, which uses no row below n=96.

## Defects found after the repair and NOT fixed in `claim_r2`

Left unfixed on purpose, so the bytes the passing panel reviewed stay the bytes on disk. All are
cosmetic; REPRODUCE round 2 states none of them leads a checker to a wrong number. Any package
built from this claim must carry them corrected:

1. The "misreading signature" in `CLAIM.md` item 3 and `REPRODUCE.md` section 2 quotes
   `0.625, 0.375, 0.125`. The misreading as described actually gives `0.625, 0.168, 0.125`; the
   quoted 0.375 comes from `p(t) - t`. The qualitative point - all positive, no alternation -
   holds either way.
2. `REPRODUCE.md` says the re-checker drives `remez4`, but its default is `--solver=remez3`,
   and the shipped rows record `"solver": "remez4"`. The flag needed to regenerate them is not
   documented.
3. `extrapolate_v2_certified.py` prints `worst relative width ... 0.000e+00`, a float underflow
   of a value near 4e-442. The script is left byte-identical to the one that produced the result
   rather than edited after the fact; the true widths are given exactly in
   `logs/exact_widths_2026-12-01.log`.
4. `REPRODUCE.md` quotes row 1's points as `["0","0.5","1"]`; the file stores
   `["0.0","0.5","1.0"]`. Equal values.
5. On the n<=333 input the script's own "(c) MET" line compares n_max 277 with 333, which is not
   the 333-to-400 witness the claim relies on. `REPRODUCE.md` section 4 names the correct
   witness, so following the documentation is not misleading.
6. The documented commands use `python3` and `/tmp`, which are Linux conventions.
