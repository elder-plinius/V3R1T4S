# Claim

Target id: `bernstein-constant-digits`
Status source: <https://oeis.org/A073001> (see `STATUS_SOURCE.txt`)
Criterion: `CRITERION_full.txt`, verbatim. Enumerated partial wins: `CRITERION_partial_wins.json`, verbatim.

## The claim, in one sentence

Bernstein's constant `beta = lim_{n->inf} 2n E_2n(|x|)`, where `E_m(|x|)` is the error of the
best uniform approximation of `|x|` on `[-1,1]` by real polynomials of degree at most `m`,
agrees to **274 decimals** with the value in `object/beta_decimals_274.txt`, every one of
those decimals being produced by exact-rational extrapolation to `1/n^2 = 0` from **pairs of
disjoint ranges of `n`** of de la Vallee Poussin certified brackets for `E_2n(|x|)` drawn from
`object/certs_exact_1-400_dps450.jsonl`, and unchanged when every block's own largest `n` is
raised by at least 20%.

## The claimed value

```
0.2801694990238691330364364912306720000424821398123613931242539678392299247257265950500929382282632468860124054435225775649661791574225309617560330321929739247556413039110317377987612933493681267315517231780897031234694585403969375459913817129343839509048416381528327680999786
```

274 decimals, **truncated and not rounded**. `object/beta_decimals_274.txt` is authoritative.

The determinations behind this claim reach 279 decimals and continue `9, 8, 5, 6, 7` after the
274th, so a checker that rounds to 274 places gets a last digit of `7` where this claim has `6`.
That one-digit difference is the convention, not an error: truncation is what "the first `D`
decimals" means, and it is what OEIS digit listings use.

## Condition (a): the two independent determinations

The criterion's first example for condition (a) is "extrapolation from two disjoint ranges of
`n`". This claim uses exactly that. Each pair's two blocks cover different `n`, share no row,
and are extrapolated separately; `code/extrapolate_disjoint_2026-12-03c.py` is the whole
derivation. Three such pairs are offered - but they are **three re-cuts of overlapping data,
not three independent confirmations**: their lower blocks share rows 80-214 and their upper
blocks nest. Condition (a) needs one pair; the other two add robustness, not independence.

**How weak that independence is, stated plainly, because the word carries more weight than this
claim can support.** The two determinations in each pair come from one solver pipeline, one
certifier and one asymptotic model. They differ **only in which certified rows each uses** -
nothing else about them is independent: not the Remez implementation, not the bracket
construction, not the extrapolation code, not the `1/n^2` model whose truncation error is the
one error nothing here bounds. The criterion names "Richardson or Levin-type extrapolation from
two disjoint ranges of `n`" as an example of two independent determinations, so this is the kind
of independence it sanctions and the claim is made on that basis. It is not independence of
method, and a reader who wants that should note that the criterion's *other* example - two
different Remez implementations - is the one this claim does not satisfy.

| pair of disjoint ranges | nodes | decimals it licenses | agrees with the claim |
|---|---|---|---|
| `10-214 \| 215-333` | 205 + 119 | **281** | all 274 |
| `40-220 \| 221-333` | 181 + 113 | **285** | all 274 |
| `80-230 \| 231-333` | 151 + 103 | **279** | all 274 |

The three agree with each other on all 279 decimals of the weakest. **The claim is 274, five
below the weakest of the three**, and eleven below the strongest. It is not the maximum of any
family here, and every determination offered for condition (a) reaches past it.

### Where the five-decimal margin comes from

This is the part of the claim that earlier drafts got wrong, and it is now set by measurement
rather than by convention. A reviewer enumerated **every** adjacent pair of disjoint blocks with
at least 8 nodes per block and `n <= 400` - 77,421 distinct blocks - and compared what each pair
*licenses* (the decimals its two blocks agree on) against what it gets *right*:

| sample | pairs | overclaim | contradict the **276**-decimal string | contradict the **274** claimed |
|---|---|---|---|---|
| adjacent pairs licensing `>= 240` | 1,126,409 | 2,454 (0.22%) | 935 | **907** |
| adjacent pairs licensing `>= 276` | 466,132 | 1,535 | 16 | **0** |

**The last column is new, and an earlier draft of this table did not have it.** The 935 and the
16 were measured while this claim was 276 decimals long and were left in place when it was cut
to 274, where the counts are **907** and **0** - figures obtained independently by each review
round of this claim, on separate implementations, all agreeing. **They are not ours**: we have
never run the 1,126,409-pair enumeration. An earlier draft of this sentence said "by us and by
each review round", which contradicted both the sentence five lines below and the attribution
note at the end of `DESIGN_PROVENANCE.md`. The mistake reported more counterexamples than exist, so it ran
against the claim's own interest; read literally, the property stated was still false.
The overclaim counts exclude 27 pairs whose licence exceeds the 334-decimal reference and whose
accuracy therefore cannot be scored; a panel including them obtained 2,481 and 1,562.
`DESIGN_PROVENANCE.md` section 2 has both, and says which figures are reproducible here (none of
these) and which are ours (none of these either).

**The largest overclaim is 4 over the population the margin rule is measured on, and larger
over wider populations.** An earlier draft of this sentence said "the largest overclaim measured
anywhere is 4", which is false: the figure depends entirely on which pairs are counted. Every
row below is exact-rational and reproducible from the shipped certificates.

| population counted | worst overclaim `M` | witness | `279 - (1 + M)` |
|---|---|---|---|
| adjacent pairs licensing `>= 240` - the margin rule's own population | **4** | `38-233 \| 234-348`, licenses 307, correct to 303 | **274** |
| adjacent pairs, 20-value floor, **no licence window** | 5 | `59-92 \| 93-121`, licenses 87, correct to 82 | 273 |
| any disjoint pair, 20-value floor, no window - condition (a)'s own class | 7 | `32-112 \| 199-242`, licenses 147, correct to 140 | 271 |
| any disjoint pair, blocks down to 8 values | 9 | `90-99 \| 221-228`, licenses 41, correct to 32 | 269 |

**What is and is not reproducible in that table.** Row one's figure is printed by
`code/measure_overclaims_2026-12-03c.py` for the pair that attains it. Rows two to four are
**not**: the shipped program measures the overclaim of any pair handed to it, and it was used to
confirm all four witnesses, but it enumerates no population, so it cannot establish that 5, 7 and
9 are *maxima* rather than the largest values a search happened to reach. Those three figures,
and the three witnesses in rows two and three, come from our own enumeration and are not
reproducible from this folder. They were then measured a second time by a later reviewer who
re-enumerated all three populations independently and obtained the same three maxima, and who
also measured row one's population at caps 405 and 486 and obtained 4 at both, as did the
round after that. Two implementations agreeing is the whole of the support for `M = 5`, `7`
and `9`; row one's maximality at those two caps rests on two review rounds and not on us at
all. The opening note of
`DESIGN_PROVENANCE.md`, "Which numbers here are reproducible from shipped code, and which are
not", lists them in its canonical table of the figures this folder cannot reproduce. That
table is the canonical statement of that list, and where any other sentence in this folder
disagrees with it the table is right. It is **not** the only place unreproduced figures are
recorded: the same opening note carries a separate bulleted list of the review rounds' own
unreproduced measurements, and an earlier draft of this sentence called the table "the single
place", which a reader who found the bulleted list would have read as false. No count of
either is repeated here, because two earlier drafts repeated one and both went stale when the
table grew.

Gapped `118-245 \| 293-385` and `87-228 \| 305-396` each license 279 - the same as our weakest
pair - and are each wrong at decimal 276. Which row the margin should rest on is argued below;
this claim takes the first, and the paragraph on the margin says why and what that costs.

Every such figure is measured against the **334-decimal** determination `80-276 \| 277-400`, the
longest in the certified set. Measured instead against the 298-decimal reference, a pair that
licenses 307 can only score 298 and its overclaim comes out as 9 - an artefact of the reference's
length, not a property of the pair. `DESIGN_PROVENANCE.md` section 2 states the rule and the two
caveats on the longer reference, and `code/measure_overclaims_2026-12-03c.py` prints both columns
side by side with the clipped figures marked.

So the margin is `1 + M` where `M = 4` is that measured worst case:

| pair | licenses | `licensed - (1 + M)` |
|---|---|---|
| `80-230 \| 231-333` | 279 | **274** |
| `10-214 \| 215-333` | 281 | 276 |
| `40-220 \| 221-333` | 285 | 280 |

The claim is the minimum, **274**. The rule is stated in `PREREG_extension_2026-12-01.md`, which
is shipped in this folder, and is applied here unchanged. **Read that file rather than this
sentence for how much it establishes:** the `1 + M` form and the number 5 were fixed in writing
before this claim was retargeted from 276, but the amendment that fixed them already quoted
`M = 4` over these same rows, so the rule is not an out-of-sample commitment. An earlier draft of
this sentence said the rule "was fixed before this figure was computed", which is not true.
`DESIGN_PROVENANCE.md` section 2 sets out the dates, the file's own fallback value, and the one
sentence in it that this claim supersedes.

**The margin is calibrated on a narrower population than the rule's wording describes, and
that is the sharpest objection to this claim. Read it before accepting the number 274.** There
are two separate gaps, and an earlier draft of this paragraph stated the second one wrongly.

*The licence window.* `PREREG_extension_2026-12-01.md` lines 69-71 say `M` is to be measured
"by the same method: enumerate adjacent pairs of disjoint ranges over the certified set at the
new cap ... and take the largest excess". **It states no licence window.** The `M = 4` actually
used is the maximum over adjacent pairs **licensing 240 or more** - a restriction the folder
documents plainly in its own table headers, and which is what "the same method" refers to, since
the 1.13-million-pair enumeration the amendment cites is that windowed one. Applied to the
wording instead, with no window, the worst adjacent overclaim is **5** (`59-92 \| 93-121`,
licenses 87, correct to 82, both blocks above `PREREG.md`'s 20-value floor), which gives
`279 - 6 = 273`. So the rule's referent gives 274 and the rule's words give 273. **This claim
takes 274**, on two grounds stated openly rather than buried: "the same method" names the
windowed enumeration, and the amendment's own fallback - `MARGIN = 5` if `M` cannot be measured -
independently gives 274. Against that, the fallback's stated reason, "one more than the largest
overclaim known at the time of writing", is undermined by the 5: `MARGIN = 5` equals that
overclaim rather than exceeding it. A reader who thinks the words should beat their referent
should read this claim as 273, and the digit at position 274 is a `6`.

*The design class.* The amendment measures `M` over **adjacent** pairs. Condition (a), fixed in
`PREREG.md`, admits *any* two ranges with no shared `n` - gaps allowed - and the contradicting
designs cluster in exactly the gapped part `M` was never measured over. Over condition (a)'s own
class with no licence window the worst overclaim is **7** (`32-112 \| 199-242`, licenses 147,
correct to 140, and `82-157 \| 196-251`, licenses 174, correct to 167), which would give
`279 - 8 = 271`. An earlier draft of this paragraph said the large overclaims "occur at licences
37 and 87, far below this claim's window". **That was false.** The two witnesses we recorded
are at licences 147 and 174, and a later review round found two more, at licences **145 and
194**. A later round then enumerated that whole population at caps 400 and 486 and found
**exactly these four** - so the list is complete as far as anyone has measured it, and an
earlier draft of this sentence called it "not a complete list", which understated what is
known. The worst overclaim
among contradicting pairs licensing 265 or more, with both blocks inside `n <= 405`, is 6, at
licence 272 - inside the window, not far below it. That cap matters and earlier drafts of this
sentence left it out: the 6 is the maximum over our own enumeration, which stops at 405, and
nobody has measured it at 486. The table above gives each population and witness.

*One further wrinkle.* The amendment says `M` is to be measured *at the new cap*. The new cap
was never adopted, because the extension was rejected, so the `M = 4` in use is the old-cap
figure the amendment quoted rather than one measured under its own instruction. Neither the
measured branch nor the fallback branch of the amendment ever formally fired.

**What this margin does and does not do.** It bounds the risk that *our own pairs* overclaim, by
setting the claim one decimal below the worst overclaim measured **over the population the margin
rule names** - adjacent pairs licensing 240 or more, where that worst case is 4. It is *not* one
below the worst overclaim measured anywhere: over the three wider populations in the table above
the figure is 5, 7 and 9, and a margin set one below the largest of those would put the claim at
269. The table says which row this claim takes and the paragraphs above say why. It does **not** mean no
determination contradicts these digits. Several do, and they are reported rather than omitted:

| determination | kind | licenses | correct to | wrong at decimal | `+20%` version |
|---|---|---|---|---|---|
| `215-313 \| 314-400` | adjacent | 267 | 266 | 267 | needs rows to `n = 480`: **untestable** |
| `44-211 \| 212-314` | adjacent | 274 | 273 | **274** | `44-254 \| 255-377`, licenses 327, agrees with all 274 |
| `48-212 \| 213-315` | adjacent | 274 | 273 | **274** | `48-255 \| 256-378`, licenses 327, agrees with all 274 |
| `65-217 \| 218-319` | adjacent | 274 | 273 | **274** | `65-261 \| 262-383`, licenses 327, agrees with all 274 |
| `67-218 \| 219-320` | adjacent | 274 | 273 | **274** | `67-262 \| 263-384`, licenses 328, agrees with all 274 |
| `80-223 \| 224-324` | adjacent | 274 | 273 | **274** | `80-268 \| 269-389`, licenses 328, agrees with all 274 |
| `118-244 \| 245-342` | adjacent | 274 | 273 | **274** | needs rows to `n = 411`: **untestable** |
| `129-251 \| 252-348` | adjacent | 274 | 273 | **274** | needs rows to `n = 418`: **untestable** |
| `142-260 \| 261-356` | adjacent | 274 | 273 | **274** | needs rows to `n = 428`: **untestable** |
| `152-267 \| 268-362` | adjacent | 274 | 273 | **274** | needs rows to `n = 435`: **untestable** |
| `164-276 \| 277-370` | adjacent | 274 | 273 | **274** | needs rows to `n = 444`: **untestable** |
| `36-209 \| 210-312` | adjacent | 274 | 272 | 273 | `36-251 \| 252-375`, licenses 328, agrees with all 274 |
| `9-207 \| 311-400` | gapped | 276 | 272 | 273 | needs rows to `n = 480`: **untestable** |
| `100-228 \| 239-333` | gapped | 266 | 265 | 266 | `100-274 \| 287-400`, licenses 319, agrees with all 274 |
| parity `[114,333]`, `[122,333]`, `[130,333]` | interleaved | - | - | 267, 263, 258 | all three revert |

Every one of those is an **overclaiming** determination - it licenses more than it is accurate
to - and no margin on our side removes them from the literature of possible designs.

**Eleven adjacent pairs license exactly 274 and contradict, and ten of them are wrong at
decimal 274 itself - the last decimal this claim makes.** Their 274th digits are 3, 4 and 5
against the claim's 6. **Not one of the eleven was found by the claimant**, and an earlier draft
of this document said there were two of them, naming only the first two a panel had reported.
Every figure in the table **except the parity row** is the output of
`code/measure_overclaims_2026-12-03c.py`, which measures all eleven. An earlier draft said
every figure was, which is false: that program's named-design list holds no parity design, and
the parity row's figures - 267, 263, 258 and "all three revert" - are printed by no program
shipped here. They are ours and they are correct, and they revert under both the strict reading
of the step and the looser one, but their provenance is a measurement we did not ship.

**Seven of the fourteen contradicting *pairs* above cannot be tested under condition (c)
from the rows shipped in this folder - the table above marks seven, and earlier drafts of this
sentence said six.** The step needs certified rows up to `1.2 * n_max`, and
the ladder shipped here stops at `n = 400`, so **any** design whose largest `n` exceeds **333**
is untestable from this object alone - not only the ones that reach 400. Five of the eleven top
out between 342 and 370 and are in that position. Earlier drafts of this document said the
boundary was "already reach `n = 400`", which is wrong and which made the untestable set look
far smaller than it is: a reviewer measured **283 of the 907** contradicting adjacent pairs -
31% - as untestable for this reason.

**Rows `401..486` do exist, and two earlier drafts of this file said they do not.** The
pre-registered extension of 2026-12-01 was rejected, but what failed was its *claim*, not its
ladder. `RESULT_extension_2026-12-02.md`, shipped in this folder, reports in section 1 that
rows `401..486` were built at `dps = 450` - 86 rows, no gaps, every one `verdict PASS` with
`clears_1e-60` true - and says in section 6 that they "keep their value for whatever cap a
future design uses". An earlier draft of this paragraph said a pre-registered attempt to build
the missing rows had failed, and an earlier draft of the bullet below said the rows "do not
exist": both contradicted a file shipped beside this one. With those rows the step **can** be
applied to all seven, and all seven revert. (An earlier draft of this sentence said "all six",
contradicting the count two paragraphs above it.) The rows are in
`logs/certs_ext_401-486_dps450.jsonl` in the run directory - **not** in this folder, and no
earlier draft of this claim named the file at all, although seven condition (c) verdicts rest
on it. It holds 92 lines for 86 rows: `401..406` appear twice, as byte-identical restart
duplicates. **De-duplicate before use.** `code/measure_overclaims_2026-12-03c.py` treats a
repeated `n` as a hard error and will exit with `duplicate row n=401` if the file is
concatenated with the shipped certificates as-is; after de-duplication the figures reproduce.

**What those rows do and do not carry, because it bears on every verdict that uses them.**
They were certified with the exact integer re-check switched off, so each records
`exact_recheck: null`, and the acceptance filter that assembled the shipped certificates
rejects a row on exactly that ground. (That filter is `merge_exact_certs_2026-12-01.py`; it
lives in the run directory and is **not** shipped in this folder, so this is a statement about
how the shipped rows were selected, not something a reader can run here.) The extension rows
clear every other condition that filter tests - it tests `dps = 450`, `verdict PASS`,
`clears_1e-60`, the shape of the `L`/`U` pairs and the `exact_recheck` record, and nothing else.
An earlier draft of this sentence also credited it with checking `n + 2` points, `n + 1`
coefficients and `n` root intervals; it does not, though those three do hold of every extension
row and were checked separately. So rows `401..486` carry **one** proof of their enclosure,
the arbitrary-precision certification, where rows `1..400` carry **two**. Every condition (c)
verdict below that depends on a row above 400 therefore rests on the weaker of the two
standards, and is marked where it does.

What stands behind the digits instead is that the contradicting determinations are the weak ones:

- **No adjacent pair licensing 276 or more contradicts these digits.** The enumeration behind
  that has been run **once by each review round of this claim**, on separate
  implementations, and they agree. **It has never been run by us.** Earlier drafts stated this as "twice", as "three times" and as
  "two later panels" in six different places without saying what was being counted, so a reader
  could not tell whether our own run was included; a later draft then said it was, which
  contradicted this same file eleven lines further up, where it says we have never run the
  1,126,409-pair enumeration. **Our own run is not included, because there is none**, and the
  phrasing above is what the folder now uses everywhere. An earlier draft also cited the measurement program's docstring as
  saying "three" - **it does not say anything about this figure**, and that citation is
  withdrawn: of the 466,132 that license 276 or
  more, none contradicts. Three limits, all three of which earlier drafts of this bullet got
  wrong, and the first of which is the most serious defect found in this claim since the margin
  was cut from 276 to 274:
  - **this bullet said 275 in every earlier draft, and 275 is false one row past the shipped
    object.** `213-315 | 316-405` is adjacent, holds 103 and 90 values, licenses **275**, and is
    wrong at decimal 274 - a `5` where this claim has a `6`. It needs row 405 and the object
    shipped here stops at 400, so no reader can hit it using this folder alone; it was
    nonetheless inside our own wider enumeration, where it was counted in a total and never
    looked at, and it was a reviewer and not the claimant who picked it out. **276** is the
    threshold that holds at both caps and the one this claim now states. Stepped under condition
    (c) the pair becomes `213-378 | 379-486`, licenses 324 and agrees with all 274, so it does
    not defeat (a) and (c) together - but it does defeat the sharper claim three earlier drafts
    of this folder made, and that claim was offered as the reason to believe the digits.
    **Two shipped programs still state the threshold as 275**, in
    `code/extrapolate_disjoint_2026-12-03b.py` at docstring lines 49 and 72 and
    `code/extrapolate_disjoint_2026-12-03c.py` at lines 52 and 87. Those lines are stale and are
    corrected here. They are not edited, because the standing rule for this run is that a
    program is shipped unedited and any change made after its results were seen becomes a new
    dated file - and a docstring rewritten to match a reviewer's finding would be exactly that.
    A reader comparing the programs with this document will find the discrepancy; it is this
    bullet that is current.
  - **the enumeration contains no gapped pairs.** Gapped `9-207 | 311-400` licenses 276 and does
    contradict, at decimal 273, and at a cap of 405 gapped `177-286 | 316-405` licenses 276 and
    contradicts at 274. The threshold is about adjacent pairs and says nothing about gapped ones.
  - the earlier wording - "the highest-licensing contradicting pairs are the
    two gapped pairs at 279" - **is withdrawn**, because those two pairs are wrong at decimal 276,
    which is not claimed, and both reproduce all 274 claimed decimals.
- **Condition (c) reverts every contradicting pair of disjoint ranges it has been applied to,
  including the seven this folder's own ladder cannot reach - but it is not a universal filter,
  and an earlier draft of this bullet claimed it removed "every contradicting design".** That
  was false; the next bullet gives fifteen designs it does not remove. All fourteen pairs revert. The seven testable from
  the shipped rows license between 319 and 328 after the step and then agree with all 274. The
  seven needing rows above 400 license 319, 325, 326, 327, 328, 328 and 330 and likewise agree
  with all 274 - measured with rows to 486, which carry one proof of their enclosure rather
  than two, as set out above. `code/measure_overclaims_2026-12-03c.py` prints the per-pair
  verdict for all fourteen when given a de-duplicated certificates file reaching 486; **read its
  per-pair lines and not its closing summary**, which still says the rows it needs "do not
  exist" and so repeats the error corrected here. The same stale sentence sits in the docstring
  of `code/extrapolate_disjoint_2026-12-03c.py` at lines 96-99, which asserts both that the rows
  "do not exist" and that the attempt to build them failed. Both shipped programs are left
  unedited, per the rule that a program is not rewritten after its results are seen; the
  correction lives here instead, and it applies to the docstring as much as to the summary.
- **Condition (c) is not a universal filter: parity splits contradict this claim and survive the
  step.** This is the most damaging thing in this document. It was found here, by enumerating a
  population a reviewer's question pointed at, and the first count we wrote down was wrong. A
  parity split of `[lo,hi]` puts the even `n` in one block and the odd `n` in the other. Over
  **every** such split with `hi` in `{333, 400}`, `lo >= 10` and both blocks holding at least 20
  values - 637 splits in all - **82 contradict the claim**, not the three this folder named until
  now. How many survive the step depends on which reading of condition (c) is taken, and **the
  criterion does not say which it intends** - a gap this file already lists among the things it
  cannot resolve:

  | reading of the `+20%` step | step for `hi = 333` | step for `hi = 400` | survive |
  |---|---|---|---|
  | strict: **each block's own** largest `n` rises 20%, so the odd block must reach an odd `n` | row **401** | row 480 | **15** |
  | lenient: the range top rises 20% | row 400 | row 480 | **6** |

  The strict reading is the one condition (c) states, and it is the one that matters. Its fifteen
  survivors are `[234,333]`, `[236,333]`, `[248,333]`, `[254,333]`, `[272,333]`, `[274,333]`,
  `[276,333]`, `[278,333]`, `[282,333]`, `[313,400]`, `[315,400]`, `[317,400]`, `[321,400]`,
  `[331,400]` and `[357,400]`. They license between 94 and 166 decimals and are wrong at their
  own last licensed decimal, or the one before it. Stepped, they license between 200 and 267 and
  are still wrong, again at or next to their own last licensed decimal. They are the narrowest,
  highest-`n` members of the family; `[357,400]` has 22 values in each block, barely over the
  floor. The three splits this folder has always named revert under **both** readings.

  **What this does and does not cost the claim.** Each survivor is wrong at its own last licensed
  decimal, or the one before it - an overclaim of 1 or 2, which is the phenomenon the
  margin exists to absorb. None licenses more than 267, against the claim's weakest leg of 279,
  so none of them determines decimal 274 at all and none can be a counterexample to the claimed
  value. None is of the pre-registered condition (a) class either: a parity split is not "two
  ranges ... a low block and a high block", as `DESIGN_PROVENANCE.md` section 1 now sets out, so
  none satisfies condition (a) and none defeats the claim's actual test. What they defeat is the
  universal reading of condition (c) - the idea that the `+20%` step filters out any design that
  overclaims. It does not, and it does not do so inside the pre-registered class either. What is
  true is **banded**: among contradicting pairs of the class licensing **265 or more** - the only
  band that can bear on a 274-decimal claim, and only with every block inside `n <= 405` - an
  exhaustive enumeration of 14,489 finds **no survivor at all**. Below that band it fails there too: a review round measured **12,347**
  contradicting class pairs that survive the step, 168 of them adjacent, at licences **54 to
  228**, and `DESIGN_PROVENANCE.md` already names one of them in its opening note - an earlier
  draft of this line said "section 2" - `26-170 | 171-254`, which
  licenses 222, is wrong at decimal 221, and after the step licenses 267 and is still wrong, at
  267. Two earlier drafts said condition (c) "filters the class" with no band, which is false.
  The banded statement is what this claim now makes, and the band is wide enough to matter
  because 265 is where a 274-decimal claim starts being at risk. The 14,489-pair enumeration is
  ours. The **12,347**, the 168 and the 54-to-228 band are **not**: they are a review round's
  measurement, which a later round then reproduced independently, and we have never run that
  enumeration ourselves - ours admitted only pairs licensing 265 or more with both blocks
  inside `n <= 405`, and both halves of that filter are why we did not see them. None of it is reproducible from the code shipped here. An earlier draft
  of this sentence said "these figures are ours" of the whole bullet, contradicting the
  canonical table's own row for the 12,347.
- **Two readings of "survives", and this folder has used both without saying which.** A
  stepped design can be said to survive because (i) it is still wrong *at the decimal it was
  wrong at before* - it reproduces its own contradicting digit - or (ii) it is still wrong
  *somewhere* inside what it then licenses, which for these pairs means it still contradicts
  the claim. Under reading (i) **nothing survives anywhere**: not one of the 820,890
  contradicting class pairs, not one of the 12,347, and not one of the fifteen parity splits,
  and three independent rounds agree on that. Under reading (ii) the 12,347 and the fifteen do
  survive. `26-170 | 171-254` is the clearest case - wrong at 221 before the step, and after
  the step licensing 267 and wrong at 267, which is **inside** the 274 claimed. It is called a
  non-survivor in `DESIGN_PROVENANCE.md`'s opening note and a survivor in the bullet above,
  and neither place said which reading it meant; that is a defect of this folder's wording and
  not a disagreement between measurements. **Under reading (ii) condition (c) does not dispose
  of these designs, and nothing here claims it does.** What answers them is the margin and
  nothing else: the strongest contradicting design anyone has found licenses 276, the weakest
  leg this claim rests on licenses 279, and the claim stops at 274.
- **Beyond the named fourteen, an exhaustive enumeration found 14,489 contradicting designs in
  the pre-registered class, and every one of them reverts.** The enumeration takes every pair of
  ranges with no shared `n`, both blocks at least 20 values, and every block inside `n <= 405`
  so that the `+20%` step always lands inside 486. Of those, **14,489** satisfy condition (a) at
  some candidate length between 265 and 274 and contradict the claim at or before that length.
  **None survives the step; none is untestable; none is lost to the step's resolution cost.** At
  the claimed length 274 there are **909**. This is ours, and it is not reproducible from the
  code shipped here, because it needs the rows above 400.
- **No contradicting design, anywhere, licenses as much as the claim's own weakest leg.** The
  highest licence reached by any of the 14,489 is **276**; the weakest of the three condition
  (a) witnesses licenses **279**. Every counterexample found by anyone is a strictly weaker
  determination than the weakest one this claim rests on.
- **No shorter claim in this range would be free of counterexamples either.** The same
  enumeration counts them at every candidate length: 1,508 at 265, 1,044 at 266, 6,468 at 267,
  927 at 268, 1,073 at 269, 836 at 270, 1,102 at 271, 963 at 272, 1,498 at 273, 909 at 274.
  **Those ten figures sum to 16,328 and not to 14,489**, because one pair can contradict at
  several candidate lengths and is counted once at each, while the 14,489 counts **distinct**
  pairs. An earlier draft printed the ten counts with neither the sum nor that caveat, which
  invited a reader to add them up and conclude that one of the two totals was wrong.
  Truncating the claim exchanges one set of counterexamples for another rather than producing a
  clean one. This is recorded because a reviewer put it that a claim of 271 would have been
  unobjectionable, and on this measurement it would not have been.
- All three condition (c) witnesses, licensing 326, 328 and 334, reproduce every claimed decimal.
- The 298-decimal reference determination agrees with every claimed decimal. It is a **disjoint
  design off this same ladder, not an independent source**; an earlier draft of this line called
  it "independent", which a reader would fairly take to mean an outside check. There is no
  outside check on any decimal past the 50 the b-file publishes, and the b-file itself is
  OEIS's own synthesis from the sequence entry rather than a second source.

Three further things a reader should know about the table above, all in `DESIGN_PROVENANCE.md`
(an earlier draft of this sentence said "two" and then listed three):

- **The three ranges were chosen after the digit counts were known.** That is why the claim is
  274 rather than 279, and it is the single largest weakness of this claim. `PREREG.md`, shipped
  in this folder, pre-registered the design **class** - "two determinations from disjoint `n`
  ranges ... a low block and a high block, each of at least 20 values" - and **no particular
  pair of ranges**. An earlier draft of this document called `96-214 | 215-333` "the
  pre-registered design"; **that is withdrawn**, and the honest statement is that the class was
  pre-registered and the ranges were not.
- **Most pairs of disjoint ranges do not reach the claim, and the three above are among those
  that do.** The survey in `DESIGN_PROVENANCE.md` section 3 names five, licensing **247, 261,
  279, 281 and 285**; the two that fall short - the contiguous halves `96-214 | 215-333` at 247,
  and `120-240 | 241-333` at 261 - **agree with this claim on every decimal they determine**, so
  they are weaker evidence, not contrary evidence.
- **Disjointness alone is not what makes a pair trustworthy, and neither is adjacency.** All
  three pairs above partition a contiguous range, which is a better property than being merely
  disjoint-with-a-gap: a gapped pair such as `100-228 | 239-333` licenses 266, is correct to 265,
  and contradicts these digits at decimal 266. But adjacency is **not** a guarantee - the
  enumeration above found **907** adjacent pairs that contradict. An earlier draft of this
  document claimed adjacency was what made a pair trustworthy; that claim is withdrawn.

## The claim does not need rows below `n = 96`

An earlier draft of this document stated that reaching the claim required rows below `n = 96`.
At 274 decimals that is **no longer true, and the statement is withdrawn.** Over every split
with `96 <= a, b <= 333`, the best adjacent pair is `96-232 | 233-333`, which licenses **275**
and agrees with all 274 claimed decimals. The claim is therefore reachable from rows `n >= 96`
alone.

The three pairs offered above do reach down to `n = 10`, `40` and `80`, because they license
more and give a wider margin. Rows below 96 carry the same certificates as every other row, and
nothing in the claim depends on them.

## Condition (c): stability, in its strict form

Condition (c) asks that the digits be stable when the largest `n` used is increased by at least
20%. This claim satisfies the **strict** reading, in which *every block's own* largest `n`
rises by at least 20%, not merely the larger of the two:

| witness | raises | nodes | decimals it licenses | claimed decimals reproduced |
|---|---|---|---|---|
| `10-257 \| 258-400` | 214→257 (+20.1%), 333→400 (+20.1%) | 248 + 143 | 326 | all 274 |
| `40-264 \| 265-400` | 220→264 (+20.0%), 333→400 (+20.1%) | 225 + 136 | 328 | all 274 |
| `80-276 \| 277-400` | 230→276 (+20.0%), 333→400 (+20.1%) | 197 + 124 | 334 | all 274 |

`333 * 1.2 = 399.6`, so 400 is the smallest cap the certified set allows that clears +20%.

**A caution about reading condition (c) as headroom.** These witnesses license 326 to 334, and
it is tempting to read that as 50 decimals in hand. It is not. Raising a block's largest `n`
adds nodes, extrapolation amplification grows with node count, and past a point the enclosure
gets *wider* rather than narrower. Taken to `n = 486` on an extended ladder, the same strict
20% step **cost** between 19 and 24 pinned decimals at every cap measured, and a separately
pre-registered attempt to claim beyond this cap failed its own acceptance conditions for exactly
that reason. `RESULT_extension_2026-12-02.md`, shipped in this folder, is the write-up - an
earlier draft of this sentence called it "in the run record", while the paragraph above
correctly says it is shipped here. Nothing in this
claim depends on that attempt; it is mentioned so the witnesses' large figures are not
mistaken for a reserve that can be drawn on.

## How the rest of the criterion is met

| condition | how | result |
|---|---|---|
| `D >= 60`, strictly greater than the published count | 274 against a published 50 | met |
| (a) two independent determinations agree on all `D` | three pairs of disjoint `n`-ranges | agree on 279, 281, 285 |
| (b) first 50 decimals match A073001 | `record/b073001.txt`, offset `0,1` | all 50 match |
| (c) stable under a `>= 20%` rise in the largest `n` | strict form, three witnesses | all hold |
| each `E_2n` certified by an equioscillation bracket | every row of `object/certs_exact_1-400_dps450.jsonl` | 400/400 |

## The split-half route - that is, the parity split - disclosed and not used

An earlier version of this claim offered the two **parity classes** of `n` in `[96,333]` - odd
`n` in one block, even `n` in the other - as the condition (a) pair. They agree on exactly 276
decimals, and they agree with this claim on all 274.

**That pair is no longer offered for condition (a), for a measured reason.** Two blocks with
near-identical node distributions carry near-identical model-truncation errors, so they err in
the same direction and can agree with each other further than either is correct:

- the two parity blocks of `[96,333]` sit `0.158` and `0.520` units of `1e-276` below the best
  available estimate - the **same side**, which is the signature of a shared error;
- pair-randomised interleavings of `[96,333]` overclaim in **239 of 300** cases, a rate measured
  by reviewers and not reproduced by any program shipped here;
- several parity splits **contradict this claim inside its own prefix**: `[114,333]` at decimal
  267, `[122,333]` at 263, `[130,333]` at 258. All three have at least 100 nodes per block.
- `[96,333]` itself does not overclaim: it licenses 276 and is correct to 276. Being the
  exception to a bias is not a good place for a claim to stand, which is why the claim now
  stands somewhere else.

An earlier draft said "almost every parity split tested overclaims by exactly one decimal".
**That is withdrawn**: it is not supported by the measurements, which show the parity splits
`[50,333]`, `[70,333]` and `[82,333]` overclaiming by one and `[261,400]` by two, while
`[96,333]` overclaims by nothing.

`code/extrapolate_parity_2026-12-01.py` is kept so this can be checked, and
`DESIGN_PROVENANCE.md` records the whole history, including the arguments earlier drafts made in
defence of the extra decimals that turned out to be false. They are listed in its section 4.

## What is in `object/`

- `beta_decimals_274.txt` - the claimed value, one line.
- `certs_exact_1-400_dps450.jsonl` - 400 certificate records, one per line, `n = 1..400`,
  ascending, one record per `n`. Each carries a two-sided bracket `[L, U]` for `E_n(sqrt t)` on
  `[0,1]`, which equals `E_2n(|x|)`, with the polynomial coefficients and alternation points
  that produce it, so each row can be rechecked without reference to any other. Field
  conventions are in `REPRODUCE.md` section 2; three of them are not the obvious ones.

  **A field that reads zero and is not, in every row.** `relative_width` and
  `exact_recheck.relative_width` are `0.0` in **all 400 rows**. For row `n = 1` that is genuine -
  `E_2(|x|) = 1/8` exactly, and the bracket has zero width - but for the other 399 it is a
  **double-precision underflow**: the true widths are around `1e-441`, which no IEEE double can
  represent, so the certifier's own summary field reads zero twice over. Recomputed exactly from
  `L_man_exp` and `U_man_exp`, the widest relative width in the file is
  `4.1738e-441` at `n = 149`. **Do not read those
  fields as "exact".** The exact fields are the mantissa/exponent pair, and `REPRODUCE.md`
  section 1 gives the recomputation. (On the threshold those widths are compared against: the
  **full criterion** requires only that each `E_2n` be "certified to the working precision by an
  equioscillation (de la Vallee Poussin) bracket" and names no number. The figure `1e-60` is the
  threshold of the enumerated partial win `p1`, in `CRITERION_partial_wins.json`. An earlier
  draft of this paragraph called `1e-60` a criterion requirement; a reviewer checked
  `CRITERION_full.txt` and found no width requirement in it at all. Every shipped row is far
  inside both readings.) The same underflow appears in a closing line of
  `code/extrapolate_v2_certified.py`, which is kept as it ran.

  **Coverage note.** The file starts at `n = 1`. There is **no `n = 0` row**, so it does not
  tabulate `E_0(|x|)`. That value is exactly `1/2` and needs no certificate. This matters only
  for the enumerated partial win `p1`, whose wording is "all `n <= 200`" and would include
  `n = 0`.
- `certificates.sha256` - sha256 of the **two** files above, and of nothing else. An earlier
  draft of this line called it "sha256 of every file in this folder", which it is not: it does
  not cover `record/b073001.txt`, which is what condition (b) is decided against, nor any file
  in `code/`, nor the three documents. A reviewer counted its lines.

  **`MANIFEST.sha256`, at the top of the claim folder, is the one that covers everything.** It
  hashes every file in the folder, including the 177 MB certificate file and the documents,
  excluding only itself. Verify the whole folder with

      cd <the claim folder> && sha256sum -c MANIFEST.sha256

  and the two certificate objects alone with `sha256sum -c object/certificates.sha256`. Both
  commands are run **from the top of the claim folder**, not from `object/`: the paths inside
  `object/certificates.sha256` are written relative to the folder root, so running it from
  `object/` fails with `No such file or directory`. `REPRODUCE.md` section 1 gives the same
  check as a Python one-liner for machines without `sha256sum`.

  The comparator `record/b073001.txt` has sha256
  `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`; it is byte-identical to
  `data/b073001.txt` and to what `oeis.org/A073001/b073001.txt` served when it was fetched, and
  it is worth re-fetching rather than trusting either copy.

## Five facts about the object that a checker must have right

Each is a way a **correct** checker can be made to reject **correct** rows, or to accept a bad
one. `REPRODUCE.md` section 2 is the full specification.

1. The working variable is `t = x^2`. Because `|x|` is even, `E_2n(|x|) = E_n(sqrt t)` on
   `[0,1]`, so a record labelled `n` brackets `E_2n(|x|)`, **not** `E_n(|x|)`. Anchors:
   `E_0(|x|) = E_1(|x|) = 1/2`, and `E_2(|x|) = E_1(sqrt t) = 1/8` exactly. An off-by-one moves
   the limit by a factor of two, because `E_{2n+1} = E_2n` for an even function.
2. `L_man_exp` and `U_man_exp` are the exact bracket: an integer mantissa as a decimal string
   with a base-2 exponent, so the value is `mantissa * 2^exponent`. The sibling
   `L_rounded_down` / `U_rounded_up` fields are rounded to 80 decimals for reading, and a
   program that uses them silently caps every row at 80 digits while appearing to work.
3. **Three numeric fields are not in the form a reader would guess.** `coefficients` are in the
   **shifted Chebyshev basis**, `p(t) = sum_k c_k T_k(2t-1)`, not ascending powers of `t`.
   `points` are the alternation points in **`s = sqrt t`**, not in `t`. `root_intervals`
   encloses roots of the error's **derivative** - critical points - not zeros of the error.
4. **The sign convention differs between this document and the certifier.** Here
   `g(s) = p(s^2) - s`; `code/certify_extrema_v2.py` uses `g(s) = s - p(s^2)`, the negation.
   Neither `|g|` nor the alternation pattern is affected, but a checker comparing signed values
   against that code row by row will see every sign flipped.
5. **Both the alternation test and the magnitude test are needed; neither alone suffices.** On
   the anchor row `n = 1` (`coefficients = ['0.625','0.5']`, `points = ['0.0','0.5','1.0']`),
   with `g(s) = p(s^2) - s` throughout, the four ways of reading the two conventions give:

   | basis | `points` read as | `g` at the three points | alternates | `min abs(g) >= L = 1/8` |
   |---|---|---|---|---|
   | Chebyshev | `s` — **correct** | `+0.1250, -0.1250, +0.1250` | yes | yes |
   | ascending powers | `s` | `+0.6250, +0.2500, +0.1250` | **no** | yes |
   | Chebyshev | `t` | `+0.1250, -0.0821, +0.1250` | yes | **no** |
   | ascending powers | `t` | `+0.6250, +0.1679, +0.1250` | **no** | yes |

   Each wrong reading fails at least one of the two tests, but **not a different one each
   time**: rows two and four both fail alternation, and row three fails only the magnitude
   comparison. So a checker that tests only alternation passes row three, and one that tests
   only magnitudes passes rows two and four. **Run both tests.** Every value in that table was
   computed from the shipped row.

## Scope of the claim

The claim is about the decimals listed above and nothing wider. It does **not** assert a proof:
`REPRODUCE.md`, section "What the enclosure does and does not bound", states exactly which
error is bounded by the certificates and which is not. The certificates bound arithmetic
amplification; model-truncation error is not bounded by them or by anything else here, which is
why this is an asymptotic determination and not a theorem.

**The margin is empirical, not a certainty.** The five decimals held back are calibrated against
the largest overclaim found in an enumeration of over a million pairs. That is strong evidence
and it is not a bound. The fitted coefficients of the asymptotic model grow like `(k!)^2`, so the
model has no disk of analyticity and no rigorous truncation bound for this method exists.

The strongest **rigorous** enclosure of `beta` known to us certifies ten decimals, and earlier
drafts referred to it without citing it:

> Hanyu Yang, *The Bernstein constant: ten rigorously certified digits*, Zenodo, 2026-08-26,
> version 1.0.0, Dataset, CC-BY-4.0. Version DOI `10.5281/zenodo.22106775`, concept DOI
> `10.5281/zenodo.22106774`. Enclosure
> `0.280169499016595460711186 <= beta <= 0.28016949904799999998`, width `3.140454e-11`, upper
> bound certified at `m = 64000` in Arb. Not peer reviewed; it states that no priority claim is
> made.

This value lies inside that enclosure. **A reader who wants a theorem should take those ten
decimals, not these 274.** `record/PUBLISHED_RECORD.md` has the full entry and the reason this
claim does not compete with it.

**How much of the 274 is new to the public record: 167 decimals, not 274.** Decimals 1 to 50 are
the published value; decimals 51 to 107 have been readable in the OEIS revision history since
2026-08-24, in a submission that was reverted for stating no method. Only decimals 108 to 274 are
new. The criterion is measured against the live comparator, which is 50 terms, and 274 > 50 -
but `record/PUBLISHED_RECORD.md` states the narrower figure, and so does this sentence, because
a reader weighing what this claim adds should weigh 167.
