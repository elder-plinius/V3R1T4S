# Design provenance: what was chosen when, what was measured, and what was withdrawn

Condition (a) asks for two independent determinations agreeing on all `D` decimals. Any cut of
the certified rows into two disjoint blocks gives such a pair, and different cuts license
different numbers of decimals. The design is a real degree of freedom, so a claim that does not
account for how it was chosen is not checkable.

**This file deliberately contains no generalisations.** An earlier draft of this claim argued
its case with four of them - about enclosure width, about which designs can be wrong, about a
node-count floor, and about interleaving - and reviewers refuted all four against this same
data. Section 4 lists them. What is left here is the provenance timeline, the measured table,
and nothing inferred from either.

**Which numbers here are reproducible from shipped code, and which are not.** The table in
section 3 is the output of `code/design_survey_2026-12-01d.py`, which is also the only shipped
program that prints the figure **261**. The licensed counts and witnesses in sections 1 and 5
come from `code/extrapolate_disjoint_2026-12-03c.py` and `code/extrapolate_parity_2026-12-01.py`.
Every licensed count, accuracy and **overclaim** for a named pair in section 2 comes from
`code/measure_overclaims_2026-12-03c.py`, which also re-derives the margin arithmetic; an earlier
draft of this claim had no shipped program for those figures, and two of them were wrong.
**The exceptions are listed below, and this table is the canonical list.** Two earlier drafts
wrote shorter versions of it, each missing figures the same draft had itself introduced, and
other sections of this folder then contradicted it. Where any other sentence in this folder
disagrees with this table, **this table is right and the other sentence is a defect**. The
figures here come from no shipped program, are ours unless marked, are correct as far as we can
establish, and are **not** reproducible from this folder:

| figure | where | why no shipped program prints it |
|---|---|---|
| the section 2 parity licences and accuracies | section 2 | written before the measurement program existed |
| the `0.158` / `0.520` block offsets | section 2 | a descriptive statistic, never coded |
| `59-92 \| 93-121`, licence 87, correct to 82 | section 2 margin discussion, `CLAIM.md` margin table | added when the unwindowed adjacent maximum was measured; not in `NAMED` |
| `32-112 \| 199-242`, licence 147, correct to 140 | the same | as above |
| `82-157 \| 196-251`, licence 174, correct to 167 | the same | as above |
| `90-99 \| 221-228`, licence 41, correct to 32 - the `M = 9` witness | `CLAIM.md` margin table | as above |
| `56-215 \| 216-318` and `100-234 \| 235-334`, each licence 276, clash 275 | section 2, withdrawing the "at its last decimal" clause | found by a reviewer, reproduced by us, never added to `NAMED` |
| the overclaim maxima **M = 5, 7 and 9** over the three wider populations | `CLAIM.md` margin table, section 2 | the shipped program measures overclaims for pairs it is given, and enumerates no population |
| **`M = 4`'s maximality** over the 1,126,409-pair family - as distinct from its value on `38-233 \| 234-348`, which *is* printed | section 2, section 5, and the claimed length itself | the program scores pairs it is given and runs no search |
| the **14,489**-pair enumeration and all its sub-counts, including the **909** at length 274 | `CLAIM.md` | needs certificate rows above `n = 400`, which are not shipped |
| `213-315 \| 316-405`, licence 275, wrong at decimal 274, and the **eleven** contradicting pairs licensing 275 or more that need a row past 400 | section 2, `CLAIM.md` | needs row 405; not in `NAMED` |
| `177-286 \| 316-405`, gapped, licence 276, wrong at decimal 274 | section 2 | as above |
| `42-210 \| 333-420`, gapped, licence **277**, wrong at decimal 273 - the highest-licensing counterexample known | section 2 | found by a reviewer at cap 486; needs row 420 |
| the **82** contradicting parity splits over the 637 at caps 333 and 400, and the **15** that survive the strict `+20%` step (6 under the lenient reading) | `CLAIM.md`, section 2 | a post-hoc enumeration of ours; needs rows 401 and 480 for the step |
| the second `+20%` step on the three condition (c) witnesses, licensing **303, 305 and 311** | `REPRODUCE.md` | needs row 480 |
| the **12,347** contradicting class pairs that survive the step, 168 of them adjacent, at licences **54 to 228** | section 2, `CLAIM.md` | a review round's measurement, attributed and not adopted; needs rows to 486 |
| every figure in `RESULT_extension_2026-12-02.md` section 2 - pairs `A`, `B`, `C` at 350/325, 347/328, 344/332 and witnesses `A'`, `B'`, `C'` at 331/301, 328/305, 324/309 | that file | the extension derivation ran in the run directory; see that file's errata items 2 and 3 |
| every figure in that file's section 5(b) cap table - `333`, `350`, `370`, `385`, `405` against pins `345/326`, `340/321`, `335/313`, `330/308`, `325/301` - and the `dps` timings in 5(c) | that file | two post-hoc diagnostics that exist only in the run directory |
| the two further `M = 7` witnesses at licences **145** and **194**, and that the four known `M = 7` pairs are the **complete** list at caps 400 and 486 | `CLAIM.md` margin discussion | a review round's enumeration; the shipped program scores pairs handed to it and searches no population |
| the best adjacent counterexample **by cap** - licence 275 at a cap of 333, **276** at 400 and at 405 and maximal at both, **277** at 486 - and the closing gap of 4, 3, 3, 2 to the weakest leg's 279 | section 2, `CLAIM.md` | three of the four caps need rows past 400, and the maximality statements need a search no shipped program does |
| that `M = 4` is still 4 when row one's population is capped at 405 and at 486 | section 1, section 2, `CLAIM.md` margin table | two review rounds' measurement and not ours; needs rows to 486 |
| the pinned counts `10-120` pins **401**, `10-260` pins **350**, `10-486` pins **267** | `RESULT_extension_2026-12-02.md` section 5(c) | a post-hoc diagnostic in the run directory; needs rows to 486 |
| that **16,311** of the **30,800** contradicting class pairs licensing 265 or more at a cap of 486 cannot be stepped at all inside 486 rows, the licence-277 pair among them | section 2 | a review round's measurement; those pairs need rows past 486 even to test |
| the largest licence any single determination reaches from the rows shipped here - **354**, the parity split of `[15,400]`, agreeing with all 274, with 7 designs tied | section 5 support table | the shipped parity program runs five fixed `(lo, 400)` designs and takes no `lo` argument, so it cannot find this |
| that the ten per-candidate-length counts sum to **16,328** while the distinct total is **14,489** | `CLAIM.md` | arithmetic on the output of an enumeration that is not shipped |
| the step verdicts of the three parity splits in the contradiction table, under both readings of the `+20%` rule | section 2 | needs rows 401 and 480 |

Two shipped programs also contain **stale lines** that this folder corrects rather than edits,
under the rule that a program written before its results were seen is shipped unedited:
`code/extrapolate_disjoint_2026-12-03c.py` docstring lines 39-43 state "the largest overclaim is
4" without saying over which population, lines 52 and 87 give the adjacent threshold as 275
rather than 276, and lines 96-99 say rows above 400 "do not exist". Lines 107-110 say the two
boundary witnesses pass the float gate `rA < 1.2` "because 264/220 and 276/230 are exactly
representable ratios of small integers". **They are not.** `1.2` has no exact binary
representation - as a double it is `5404319552844595/4503599627370496`, not `6/5` - and the two
ratios pass because the division rounds to the *same* double as the literal, making the
comparison an equality rather than a less-than. The conclusion is right and the stated reason is
wrong, which matters only because a reader checking the gate would be looking for the wrong
property. The `12-03b` file carries the same 275 wording at lines 49 and 72. `code/measure_overclaims_2026-12-03c.py`'s closing summary likewise still says the
rows it needs do not exist. **In every case the documents in this folder are current and the
code comments are not.**

The `M = 4` row is the one to weigh. `measure_overclaims_2026-12-03c.py` reproduces the licence and
accuracy of **any** pair handed to it, and it was used to confirm every pair above; what it does
not do is *search* a population, so it cannot establish that 5, 7 and 9 are maxima rather than
merely the largest values we happened to find. Those three figures were measured twice, by us and
then independently by a later reviewer who re-enumerated all three populations and obtained the
same maxima, and who also measured the windowed adjacent maximum at caps 405 and 486 and
obtained 4 both times, as did the round after it. Counted honestly that is **two** measurements
by two implementations for `M = 5`, `7` and `9` - ours and one reviewer's - and **two** review
rounds, neither of them ours, for `M = 4`'s maximality at caps 405 and 486. That is the whole
of their support. An earlier draft of this sentence said "three measurements by three
implementations" of all four figures at once, which overstated the support for the first three
and misattributed the fourth.

`M = 4` is only a partial exception, and an earlier draft of this paragraph called it "the one
exception" without the qualification. What the shipped program prints is the overclaim **of the
pair `38-233 | 234-348`**, which is 4. That the whole 1,126,409-pair family contains nothing
worse is a different statement, it is the one the margin actually uses, and no shipped program
establishes it - which is why it has its own row in the table above.

**Two programs carry a `c` suffix, and that is a disclosure rather than a version number.** The
standing rule for this run is that any program written or changed after its results were seen
becomes a new dated file, with the earlier file shipped unedited. There have now been three such
steps on this claim, each prompted by a reviewer and each leaving every earlier file untouched:

| step | what prompted it | what changed |
|---|---|---|
| `12-03` | the margin's justification was refuted | one constant, `CLAIM_D` 276 -> 274 |
| `12-03b` | three docstring figures were against the superseded 276-string | prose only, and two new entries in the measurement program's list of named designs |
| `12-03c` | the `12-03b` prose was wrong twice, both times in the claim's favour | prose only, and nine more named designs - the nine further counterexamples a reviewer found |

`extrapolate_disjoint_2026-12-03c.py` is the claim program and changes **no code at all** from
the `12-03` file. `measure_overclaims_2026-12-03c.py` differs from the `12-03` file **only** by
eleven added entries in `NAMED`. `REPRODUCE.md` section 3 gives standard-library one-liners that
prove both statements by comparing parsed syntax trees, and they should be run rather than
believed.

**Not** reproduced by any program shipped here, and an earlier draft of this paragraph listed
only the first two:

- **239 of 300** randomised interleavings, and a second reviewer's **227 of 300**;
- the **0 of 509** and **37 of 509** disjoint-split counts - both now **withdrawn**, see
  section 2;
- the **3243** adjacent pairs said to be clean at caps 250-400 - also **withdrawn**;
- the **1,126,409**-pair exhaustive enumeration that replaces them, which was run by a reviewer
  with its own independent implementation. Its method is described in section 2 in enough detail
  to repeat.
- a second reviewer's search over **16,950** adjacent pairs with both block ends `<= 333`, which
  found **sixteen** that contradict the claimed digits and reported that **none** of the sixteen
  still contradicts after the condition (c) `+20%` step. That reviewer also recorded that every
  one of its sixteen contradicts at exactly the last decimal it licenses - an overclaim of
  precisely 1. **That is a property of its sample and not of the class:** `36-209 | 210-312`,
  named in section 2, licenses 274 and is wrong at 273, an overclaim of 2. The 16,950 figure is
  a grid over starts, splits and caps, not an exhaustive enumeration of the pairs with both ends
  `<= 333`, of which there are 5,410,240.
- two later panels' wider sweeps of the same question, all of them **attributed and
  unreproduced**: **5,410,240** adjacent pairs with both block ends `<= 333` - which one panel
  confirmed as the exact size of that family - of which **none** satisfies condition (a) and the
  strict `+20%` step and still contradicts the claimed digits; **4,548** adjacent pairs in that
  wider family that contradict and can be stepped inside the certified set, none of which
  survives (**not** "all of which revert", which an earlier draft said and which is false under
  this folder's own definition of revert: a later check found 4,548 to be the count licensing
  `>= 100` rather than the whole contradicting set of that family, which is 6,358, and found
  that 140 of the 4,548 still print `STILL CONTRADICTS` after the step - for example
  `26-170 | 171-254`, licensing 222 and clashing at 221, whose step `26-204 | 205-305` licenses
  267 and clashes at 267. None of those reproduces its own contradicting digit and none
  licenses anywhere near 274, so the claim is untouched, but "all revert" was the wrong word);
  **1,588** contradicting gapped pairs from about 3,000,000 random gapped designs, under three
  readings of the step rule, and a separate 4,000,000-draw gapped sample giving 354 contradicting
  and again no survivors. Within the `>= 240` enumeration the same question was answered
  exhaustively: of the **907** contradicting pairs, **283** cannot be stepped at all and the
  **624** that can all revert. Taken with the 16,950-pair grid these are the strongest evidence
  for these digits and **none of it is ours**: no program shipped here reproduces any of it, and
  section 6 item 7 asks the next reviewer to redo it rather than take it on trust. What is
  shipped is the same test applied to the pairs this file names.
- the fact that the enumeration's own figures have now been **reproduced independently three
  times**. The third reviewer re-derived the whole of it from the shipped certificates - 77,421
  blocks, 1,126,409 pairs, 2,454 overclaiming with 27 clipped, 935 against the 276-string and
  **907** against the claim, 466,132 pairs licensing `>= 276` with **0** contradicting, and
  `M = 4` - and every figure matched. That is the strongest confirmation these numbers have, and
  it is still not a figure this folder's own code produces.
  The panel that ran the largest of those sweeps attached a caveat which belongs here rather
  than in a verdict: the argument works only under a **"same design, larger n"** reading of
  condition (c). Under a reading that allows the stepped design to be any design with a larger
  largest `n`, the step is not a filter at all, and the criterion does not say which reading it
  intends.
- the **Spearman -0.81 to -0.83** correlation quoted in section 4. A reviewer recomputing it over
  the 32 blocks of the section 3 table obtained **-0.73**, and **-0.67** after excluding the
  reference-capped blocks. The block set the original figure used was never recorded, so **the
  -0.81 to -0.83 figure is not reproducible and should be read as -0.73 to -0.67.**

**The claim depends on one of them, and an earlier draft of this sentence said "nothing in the
claim depends on any of them".** That was false, and false in the claim's favour. The claimed
length is `274 = 279 - (1 + M)` with `M = 4`, and `M = 4` enters the arithmetic as a *worst case
over the 1,126,409-pair family* - a figure from the unreproduced enumeration, hard-coded at
`code/measure_overclaims_2026-12-03c.py` line 323. The shipped program prints the overclaim
of the pair that attains it; it does not and cannot establish that nothing in that family
overclaims by more. To its credit the program says so itself, at the line immediately after:
"M = 4 is the worst overclaim from the exhaustive 1,126,409-pair enumeration, not from this
program". So the dependency was disclosed in the code and **not** in this file, which is the
defect being corrected here. So the claimed length rests on an enumeration this folder does not ship.
What is true of the rest of them is the narrower statement: they explain *why* the condition (a)
witnesses are pairs of disjoint ranges, and that choice is separately established by those
pairs' own margins over the claim, which the shipped code does reproduce. `M = 4`'s
**maximality** over the 1,126,409-pair family has been obtained independently by every review
round this claim has had and **not by us** - which is what the opening note of this file says,
and what an earlier version of this sentence contradicted by writing "by us and by every
review round". The later rounds also measured it at caps 405 and 486 and got 4 at both. Those
agreeing measurements are the whole of its support. What *is* ours, and is printed by shipped
code, is the overclaim of the pair `38-233 | 234-348`, which is 4; the maximality is a
different statement and a reviewer's. It is not a proof, and if `M` were larger the claim would be shorter.

## 1. The timeline, including what was chosen after seeing results

| when | what | licensed |
|---|---|---|
| the design **class** was pre-registered, before any result | "two determinations from **disjoint** `n` ranges ... a low block and a high block, each of at least 20 values" | - |
| first design built inside that class, before the survey | contiguous halves `96-214 \| 215-333` | 247 |
| after a reviewer observed the count looked design-dependent | a survey of competing designs; the parity split of `[96,333]` was the best of it | 276 |
| after two reviewers measured a defect in parity splits | pairs of **disjoint ranges** of `n`, the criterion's own first example | 247, 261, 279, 281, 285 across the five tested |

**Only the first row was pre-registered, and it is a class, not a design.** Three documents in
earlier drafts - this file, `CLAIM.md` and `REPRODUCE.md` - called `96-214 | 215-333` "the
pre-registered design". **That is withdrawn.** `PREREG.md` is shipped in this folder and names
no pair of ranges at all: what it fixes before any result is the quoted condition (a) class,
disjointness defined as "two ranges with no shared `n`", and a floor of 20 values per block.
The designs in rows **two and four** are of that class, including the three the claim now uses,
each of whose blocks holds at least 93 values. **Row three is not, and an earlier draft of this
paragraph said rows two to four all were.** The survey in row three is where the parity, mod-`k`,
comb and shell designs were tried, and a parity split of `[96,333]` is not "two ranges ... a low
block and a high block": its two halves share no `n`, so they are disjoint in the loose sense,
but neither half is a range and neither is low or high relative to the other. Those designs fall
outside the pre-registered class on the plain words of `PREREG.md` lines 53-54, which are quoted
in full in that file and in the first row of the table above. The error ran in the claim's
favour: it made the design lineage look as though it had never left the pre-registered class,
when in fact the step that produced the 276-decimal figure - the figure this claim was later
retargeted down from - was taken outside it. Nothing the claim now rests on comes from row three;
the three condition (a) pairs are row four, and section 2 is the record of why row three was
abandoned. The honest statement is the narrow one:
**the class was pre-registered and the particular ranges were not.** The ranges were chosen after
their digit counts were known, which is this claim's largest weakness and is the reason the
margin exists; calling the first of them "pre-registered" overstated a commitment that was never
made, and it overstated it in the claim's favour.

The figure 276 originates in the third row and the
condition (a) witnesses now come from the fourth. No certified row changed at any point: all 400
were exact before the first row of that table, so every later row is a re-reading of a fixed
data set. Re-registering a design now and re-running would be empty, because the arithmetic is
deterministic and its answer already known.

The claim is held at **274**, which is five decimals below the weakest of the three pairs now
offered and eleven below the strongest. It is not the maximum of any family in the survey.

**The margin was 3 and is now 5**, because the reason given for 3 turned out to be false. See
section 2. The claim was reduced from 276 to 274 for that reason alone, and the 274-decimal
string is a strict prefix of the 276-decimal one that earlier rounds of review verified
byte-for-byte - no decimal was revised, two were withdrawn.

## 2. Why the parity split is no longer offered for condition (a)

Two blocks with near-identical node distributions carry near-identical model-truncation errors,
so they err in the same direction and can agree with each other further than either is correct.
Measured on this data:

- the two parity blocks of `[96,333]` sit **0.158** and **0.520** units of `1e-276` below the
  best available estimate - the same side of it, which is the signature of a shared error;
- **239 of 300** pair-randomised interleavings of `[96,333]` overclaim. That count was measured
  by a reviewer with its own randomisation, and **no program shipped here reproduces it**: the
  draws, seeds and families are not recorded. A second reviewer's own 300 interleavings
  overclaimed 227 times, so the effect replicates even though the exact count does not. Treat
  the ratio as indicative and the named designs in section 3 as the checkable evidence;
- parity splits that overclaim by exactly one decimal include `[50,333]` (142 nodes per block),
  `[70,333]`, `[82,333]`, `[114,333]` and `[122,333]`; `[130,333]` overclaims by one and
  `[261,400]` by two. **It is not true that almost every parity split overclaims.** An earlier
  draft said four rows of the section 3 table overclaim by nothing; in fact **three** parity rows
  do - `96-333`, `241-400` and `281-400` - and counting every interleaved design in that table
  gives six. The pattern is a tendency, not a rule;
- several of them **contradict this claim inside its own prefix**: `[114,333]` at decimal 267,
  `[122,333]` at 263, `[130,333]` at 258. Each has at least 100 nodes per block;
- `[96,333]` itself licenses 276 and is correct to 276, so it does not overclaim. It is on the
  benign side of a tendency that goes the other way often enough to matter, which is not a good
  place for a claim to stand.

### The margin, and the argument for it that had to be replaced

Adjacency - two blocks *partitioning one contiguous range* - is better than a mere gap. Blocks
with a **gap** between them do badly: `100-228 | 239-333` licenses 266 decimals, is correct to
265, and **contradicts this claim at decimal 266**; `10-211 | 232-333` licenses 279 - as many as
the weakest pair offered here - but is correct only to 277.

**But two earlier statements of this file are now withdrawn, and they were the whole
justification for the old margin:**

1. that adjacent pairs "were clean in 3243 adjacent pairs tested at caps 250-400"; and
2. that "the worst overclaim found among disjoint pairs is 2", which is why the claim kept a
   3-decimal margin.

A reviewer refuted both by enumerating, exhaustively rather than by sample, **every** consecutive
block of at least 8 nodes with `n <= 400` - 77,421 blocks - taking every adjacent pair of them,
and comparing what each pair *licenses* against what it gets *right* against the 334-decimal
cap-400 witness. The centres came from exact-integer Neville at `x = 0`; the half-widths from
closed-form weights; and every pair quoted below was recomputed in exact rationals. On 24 named
blocks the fast path matched the exact rational code with 0 mismatches.

| sample | pairs | overclaim | contradict the **276**-decimal string | contradict the **274** claimed |
|---|---|---|---|---|
| adjacent pairs licensing `>= 240` | 1,126,409 | 2,454 (0.22%) | 935 | **907** |
| adjacent pairs licensing `>= 276` | 466,132 | 1,535 | 16 | **0** |

**The last column is new, and the column before it is why.** Earlier drafts of this table, of
`CLAIM.md`, of `REPRODUCE.md` and of the `12-03` extrapolator's docstring printed 935 and 16 as
the number of pairs contradicting *the claimed digits*. They were measured while the claim was
276 decimals long, and were left standing when it was cut to 274. Against the 274 decimals
actually claimed the counts are **907** and **0**: the enumeration has been re-run
independently by each review round since, on separate implementations, all agreeing on both
figures. We have never run it ourselves - see the attribution note at the end of this file. The error ran in the claim's favour once corrected -
it reported more counterexamples than exist - but read literally the stated property was false,
and the statement that **no adjacent pair licensing 276 or more contradicts the claim** is a
materially different and stronger fact than the one the drafts were asserting.

**The two enumerations do not agree exactly, and the difference is disclosed rather than
averaged.** The overclaim counts above, 2,454 and 1,535, are the first reviewer's; a later panel
re-running the same enumeration obtained **2,481** and **1,562**, a difference of 27 in each.
The 27 are pairs whose licensed count exceeds the 334-decimal reference, so their accuracy cannot
be scored at all: the figures in the table exclude them and the panel's include them as
overclaiming. Earlier drafts of this file did not say that the counts exclude anything. The
contradiction counts - 907 and 0 - are unaffected, because contradicting the claimed string needs
no reference.

So adjacency makes overclaiming *rare* - 0.22% - but it is **not** clean, and the worst overclaim
is **4, not 2**:

- gapped `118-245 | 293-385` and `87-228 | 305-396` each license **279**, the same as the weakest
  pair offered here, and each is wrong at decimal **276** - an overclaim of 4;
- adjacent `75-222 | 223-324` licenses 278 and is wrong at 276 (overclaim 3);
- adjacent `93-231 | 232-332` licenses 277 and is wrong at 276;
- adjacent overclaims of 4 occur at high licensed counts too. Three pairs, each overclaiming by
  exactly 4:

  | adjacent pair | licenses | correct to | overclaim |
  |---|---|---|---|
  | `38-233 \| 234-348` | 307 | 303 | 4 |
  | `50-232 \| 233-345` | 303 | 299 | 4 |
  | `114-257 \| 258-365` | 301 | 297 | 4 |

  **An earlier draft of this line was false and a reviewer caught it.** It read "`38-233 |
  234-348` licenses 307 and is correct to 303, **as do** `50-232 | 233-345` and
  `114-257 | 258-365`" - true of the first pair, false of the other two, which license 303 and
  301, not 307. The point it was making survives: all three overclaim by 4. The reporting did
  not.

### Which reference "correct to" is measured against, because it changes the number

Every `correct to` and `overclaim` figure in this section is measured against the **334-decimal**
adjacent pair `80-276 | 277-400` - the longest determination in the certified set, and pair C's
own condition (c) witness. They are **not** measured against the 298-decimal reference
`97-248 | 249-400` that the section 3 table uses.

This is not a detail, and it caused a second error while this very line was being repaired.
A reference of length `R` cannot score more than `R` decimals of anything, so a pair licensing
more than `R` has its accuracy clipped at `R` and its overclaim inflated by the clipping. The
three pairs above, scored against the 298-decimal reference, come out as "correct to 298, 298 and
297" - overclaims of **9, 5 and 4**, none of which is a measurement of the pair. Scored against
the 334-decimal witness they are 4, 4 and 4. The first repair of this line used the short
reference, got `M = 9`, and would have reduced the claim to 269 on an artefact of the reference's
length.

**Rule, to save the next reader the same mistake: any `CORRECT` or `OVERCLAIM` figure for a
design licensing more than 298 must be read against the 334-decimal witness.** The section 3
table is safe because no design in it licenses past 285.

Two caveats on the longer reference, stated because neither is obvious:

- **It is not independent of this claim.** It is pair C's condition (c) witness, so the claim
  leans on it. What makes it usable is that the two references **agree with each other on all
  298 decimals of the shorter one** - so inside 298 the choice of reference changes nothing, and
  past 298 the shorter reference measures nothing at all. `code/measure_overclaims_2026-12-03c.py`
  checks that agreement and prints it before anything else.
- **Neither reference is a theorem.** Both are determinations of the same kind as the designs
  being scored. "Correct to" here means "agrees with the longest determination available to",
  not "provably correct to".

**Hence the margin is `1 + M` with `M = 4`, giving 5, and the claim is `279 - 5 = 274`.** The
`1 + M` form was fixed in writing, in `PREREG_extension_2026-12-01.md`, before this claim was
retargeted - **but not before `M` itself was known**, and the subsection "Why the margin is
`1 + M` and not a number chosen to fit" below sets out exactly how much that pre-registration
does and does not establish. That file is shipped in this folder so the dates can be read
rather than taken from here.

**The overclaim figure of every pair this program is given is reproducible from shipped code.**
An earlier draft of this sentence said "every overclaim figure in this section", in bold, and
that is false - it contradicts the table of exceptions in the opening note of this file, which
the same draft added. The exceptions are the figures no shipped program prints at all: the
`M = 5`, `7` and `9` maxima and their witnesses, the two pairs that withdrew the "at its last
decimal" clause, the parity figures, and `M = 4`'s **maximality** over the 1,126,409-pair family
as distinct from its value on the pair that attains it. The opening note is the canonical list;
where this section and that note disagree, the note is right. What is reproducible is this:

    python3 code/measure_overclaims_2026-12-03c.py \
        object/certs_exact_1-400_dps450.jsonl object/beta_decimals_274.txt

It prints `LICENSES`, accuracy against **both** references with the clipped figures marked as
clipped, the overclaim, and the first decimal at which each pair contradicts the claimed string -
for every pair named in this section, including the three condition (a) witnesses, which it shows
overclaiming by **0**. It then re-derives `279 - (1 + 4) = 274`. It is a new dated file written
after the results were seen, for the reason its docstring gives. What it does **not** do is
reproduce the 1,126,409-pair enumeration: `M = 4` as a worst case over that whole family remains
a reviewer's figure, and a list of named pairs cannot stand in for an exhaustive search. The
worst overclaim this program finds among the named pairs is also 4.

**What the margin does not do.** It bounds the risk that *these three pairs* overclaim. It does
not make the digits uncontradicted. Determinations contradict them **inside** the claimed 274:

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

Every one of them overclaims, and no margin on our side removes them.

**Eleven adjacent pairs license exactly 274 and contradict, and ten of them are wrong at
decimal 274 itself - the last decimal this claim makes.** Their 274th digits are 3, 4 and 5
against the claim's 6. **Not one of the eleven was found by the claimant**, and an earlier draft
of this document said there were two of them, naming only the first two a panel had reported.
Every figure in the table **except the parity row** is the output of
`code/measure_overclaims_2026-12-03c.py` - an earlier draft said every figure was, but that
program's named-design list holds no parity design, so the parity row is ours and unshipped -
which
measures all eleven.

**Seven of the fourteen contradicting *pairs* above cannot be tested under condition (c)
from the rows shipped in this folder** - the table marks seven, and earlier drafts of this
sentence said six. The step needs certified rows up to `1.2 * n_max`, and the ladder shipped
here stops at `n = 400`, so **any** design whose largest `n` exceeds **333** is untestable from
this object alone - not only the ones that reach 400. Five of the eleven top out between 342 and
370 and are in that position. Earlier drafts of this document said the boundary was "already
reach `n = 400`", which is wrong and which made the untestable set look far smaller than it is:
a reviewer measured **283 of the 907** contradicting adjacent pairs - 31% - as untestable for
this reason.

**Rows `401..486` do exist, and earlier drafts of this file and of `CLAIM.md` said they do not.**
`RESULT_extension_2026-12-02.md`, shipped here, reports in section 1 that they were built at
`dps = 450` - 86 rows, no gaps, every one `verdict PASS` with `clears_1e-60` true. What the
pre-registered extension failed at was its *claim*, not its ladder. An earlier version of this
paragraph said the attempt to build the rows had failed, which misdescribed a file shipped
beside it. With those rows all seven can be stepped and all seven revert. They carry one proof
of their enclosure rather than the two that rows `1..400` carry, because they were certified
with the exact integer re-check switched off; `CLAIM.md` sets out what that does and does not
establish, and the filter that selected the shipped rows would reject them on that ground. That
filter is `merge_exact_certs_2026-12-01.py`, which lives in the run directory and is not shipped
in this folder.

All fourteen are measured by `code/measure_overclaims_2026-12-03c.py`, and the `+20%` column is
its output rather than a recollection. The eleven at licence 274 are all in the enumeration's
own `>= 240` sample, so they are among the 907.

Two more are wrong just *outside* the claim, and are listed here rather than above because the
distinction is easy to lose: gapped `151-267 | 310-400` licenses 276 and is wrong at **275**, and
adjacent `75-222 | 223-324` licenses 278 and is wrong at **276**. Both agree with every decimal
this claim makes. They are evidence about the size of the margin, not evidence against the
digits, and an earlier draft listed them with the contradicting pairs.

**What supports the digits instead:**

- **No adjacent pair licensing 276 or more contradicts them**, measured over the whole
  1,126,409-pair enumeration independently by each review round of this claim, and not by us: of the 466,132 pairs licensing 276 or
  more, none contradicts, and the highest licence among all 907 contradicting pairs is **274**,
  reached by the eleven in the table above. Three limits of that sentence. The first was got
  wrong by every earlier draft of this folder, and in the claim's favour:
  - **the threshold is 276, and earlier drafts put it at 275.** At the `n <= 400` cap of the
    shipped enumeration 275 is also a true threshold, because the highest licence among the 907
    contradicting pairs is 274. It stops being true one row further out. `213-315 | 316-405` is
    adjacent, its blocks hold 103 and 90 values, it licenses **275**, and it is **wrong at
    decimal 274** - its digit there is a `5` where this claim has a `6`. It needs row 405, so it
    lies outside the object shipped here, which stops at 400; it lies inside the cap-405
    enumeration described in section 6 item 6. Exactly **eleven** contradicting pairs licensing
    275 or more need a row past 400, and this is **the only adjacent one** among them - the other
    ten are gapped. (Those eleven are a different set from the eleven pairs at licence 274 in the
    table above, which this section also calls "the eleven". The collision is unfortunate and the
    two sets share no member.) One of the ten gapped ones, `177-286 | 316-405`, licenses **276**
    and is wrong at decimal 274, which is the same phenomenon as gapped `9-207 | 311-400` in the
    next limit below and is not a new kind of failure: gapped pairs licensing 276 contradict at
    both caps, and that is why the threshold is stated for adjacent pairs. The honest pair of
    statements is
    therefore: *no adjacent pair licensing 276 or more contradicts the claim at either cap, and
    no adjacent pair licensing 275 or more contradicts it among designs confined to the 400 rows
    shipped here.* The 276 form survives both caps, and it is the one this claim now rests on.
    `213-315 | 316-405` does revert under condition (c) - stepped it becomes
    `213-378 | 379-486`, which licenses 324 and agrees with all 274 - so it does not defeat (a)
    and (c) together. What it defeats is the sharper 275 threshold that three earlier drafts of
    this folder offered as the reason the claim is credible. It was present in our own cap-405
    enumeration before any reviewer named it, counted there only inside a total of eleven, and we
    never looked at the eleven one by one. The data was ours and the finding was not.
  - **it is about adjacent pairs only.** The enumeration contains no gapped pairs, and gapped
    `9-207 | 311-400` licenses 276 and *does* contradict, at decimal 273. A reader who takes the
    enumeration as covering "pairs" will reach a conclusion the data does not support. The best
    gapped counterexample gets better as the cap rises, and that trend is the thing in this
    folder most worth watching: **275** at a cap of 333, **276** at 400, 276 again at 405, and
    **277** at 486, where
    `42-210 | 333-420` - 169 and 88 values, gapped across `211..332` - licenses 277 and is wrong
    at decimal 273. A reviewer found it; we confirmed it in exact rationals. It cannot be
    stepped, because its `+20%` version needs row 504. The claim's weakest leg licenses 279, so
    the gap between the best counterexample and the claim's own evidence is now **two decimals**,
    having been four at cap 333 and three at caps 400 and 405. An earlier draft of this sentence
    put the cap-400 figure at 274 and called the gap "down from five"; both were wrong, and the
    276 that refutes the first of them was already three lines above, in this same bullet. Nothing here crosses 279, and this claim does not rest on the assumption that
    nothing ever will: it rests on 274, five below 279. But a reader deciding how much to trust
    the margin should know the direction of travel, and that no cap beyond 486 has been examined.
  - **an earlier draft said "no pair licensing more than 279 contradicts them. The
    highest-licensing contradicting pairs are the two gapped pairs at 279." The second sentence
    is false and is withdrawn.** Gapped `118-245 | 293-385` and `87-228 | 305-396` license 279
    and are wrong at decimal **276**, which is not claimed; both reproduce all 274 claimed
    decimals and contradict nothing. They are evidence about the size of the margin - they are
    where `M = 4` comes from - not counterexamples to the digits.
- All three condition (c) witnesses - licensing 326, 328 and 334 - reproduce every claimed
  decimal.
- The 298-decimal reference determination agrees with every claimed decimal. It is a disjoint
  design off this same ladder, not an independent source; an earlier draft of this line called it
  "independent", which a reader would fairly read as an outside check.
- `96-232 | 233-333`, the best adjacent pair using no row below `n = 96`, licenses 275 and agrees
  with all 274.
- **Condition (c) removes every contradicting design of the class the claim uses *that licenses
  265 or more and whose blocks both lie inside `n <= 405`*. It is not a universal filter, it is
  not universal within the class, and inside its own band it is not unconditional either:**
  below licence 265 a review round measured 12,347 surviving class pairs, 168 adjacent, at
  licences 54 to 228; and at a cap of 486 the same round counted **30,800** contradicting
  class pairs licensing 265 or more, of which **16,311 cannot be stepped at all** inside 486
  rows - the licence-277 pair `42-210 | 333-420` among them - so for those the step is
  untested rather than passed. Two earlier drafts of this bullet made the wider
  claim. Of the **seventeen** contradicting determinations in the table above - fourteen pairs
  and three parity splits, which two earlier drafts of this sentence counted as "fourteen" - the
  seven pairs that can be stepped from the rows shipped here all revert, licensing between 319
  and 328 and then agreeing with every claimed decimal; with rows to 486 the other seven step too
  and also revert. The three parity splits revert as well, under both readings of the step. **All
  three step identically**, and an earlier draft of this bullet said row 400 for two of them and
  row 401 for the third, which is simply wrong: the strict step needs row **401** for every
  `[lo,333]` split, because the odd block's largest `n` is 333 and must rise to an odd `n` of at
  least 400; the lenient step needs row 400 for all three. So under the strict reading **none** of
  the three is testable from the rows shipped here, and under the lenient reading all three are.
  **And the parity family is where condition (c) fails.** An exhaustive enumeration of all 637
  parity splits at the two certified caps finds **82** that contradict the claim, not three, and
  **15** of those survive the strict step - the one that raises each block's own largest `n`, so
  that a parity split's odd block must reach an odd `n`. Under the lenient reading, which raises
  only the range top, 6 survive. `CLAIM.md` lists all fifteen and tabulates both readings; the
  first draft of that bullet gave only the lenient figure of six, which understated it. What it
  does and does not cost is set out there - in short, each survivor is wrong at its own last
  licensed decimal, none licenses more than 267 against the claim's weakest leg of 279, and none
  is of the pre-registered class - but the universal reading of condition (c) is dead, and it
  was this folder that was making it. Over the whole enumeration a reviewer measured all
  **624** of the 907 contradicting pairs that can be stepped as reverting, with **no**
  survivors. A reviewer's 16,950-pair grid reports the same of all sixteen contradictions it
  found, and a panel sweep of all **5,410,240** adjacent pairs with both ends `<= 333` - a wider
  population, since it is not restricted to pairs licensing `>= 240` - found **4,548**
  contradicting pairs that can be stepped and **none** that satisfies condition (a) and the
  strict step and still contradicts. None of those searches is reproduced by anything shipped
  here; see the attribution list at the top of this file.
- **Our own exhaustive enumeration over the pre-registered class, which is the one measurement
  here that leaves no design untested.** Every pair of ranges with no shared `n`, both blocks at
  least 20 values, every block inside `n <= 405` so that the `+20%` step always lands inside the
  486-row ladder: **14,489** pairs satisfy condition (a) at some candidate length between 265 and
  274 and contradict the claim at or before it, and **every one of the 14,489 reverts**. None
  survives; none is untestable; none is removed merely by the step's resolution cost, a
  distinction that matters because `RESULT_extension_2026-12-02.md` section 5(b) measures the
  step as always costing pinned decimals. At the claimed length there are **909**. The highest
  licence reached by any of the 14,489 is **276**, against the weakest condition (a) leg's
  **279**. Counts at each candidate length: 1,508 at 265, 1,044 at 266, 6,468 at 267, 927 at 268,
  1,073 at 269, 836 at 270, 1,102 at 271, 963 at 272, 1,498 at 273, 909 at 274 - so no shorter
  claim in that range would be counterexample-free either. The 267 figure is a property of the
  decimal expansion, not an anomaly: decimals 263 to 272 are `3276809997`, and a `0` before a
  run of three `9`s is a carry boundary where marginal determinations diverge together. **This
  enumeration is ours and is not reproducible from the code shipped here**, because it needs the
  rows above 400; it independently reproduced a reviewer's 82-pair set exactly - 78 at licence
  275 and 4 at 276, clashing at 272 for three, 273 for eighteen and 274 for sixty-one, all
  gapped, smallest block 90 values - and found 11 more that only the wider cap can see.
  **State the limits of this plainly, and there are two:**
  - a design cannot be stepped **from the rows shipped in this folder** once its largest `n`
    exceeds **333**, because the step needs certified rows to `1.2 * n_max` and the ladder
    shipped here stops at 400: 333 steps to exactly 400, and 334 steps to 401. For those designs
    condition (c) is untested from this object alone. It is **not** untestable in principle:
    rows `401..486` exist, section 1 of `RESULT_extension_2026-12-02.md` reports them, and with
    them all such designs step and revert - at the weaker of the two certification standards,
    as noted above.
    **Earlier drafts of this file said the boundary was reaching `n = 400`, which is wrong and
    made the untestable set look much smaller than it is** - item 7 of section 6 stated it
    correctly while section 2 stated it wrongly, so the file contradicted itself. A reviewer
    measured **283 of the 907** contradicting adjacent pairs - 31% - as untestable, and seven of
    the fourteen pairs in the table above, five of them topping out between 342 and 370
    rather than at 400. The three condition (c) witnesses the claim itself offers are in the same
    position: their own `+20%` versions would need rows to 480;
  - the whole argument assumes condition (c) means **"the same design, with its largest `n`
    raised"**. The criterion says only that "the digits are stable when the largest `n` used is
    increased by at least 20%". Under a reading that admits *any* design with a larger largest
    `n`, the step is not a filter at all and this bullet establishes nothing. The claim is made
    under the first reading, which is the one its three witnesses satisfy, and the ambiguity is
    the reviewer's to resolve rather than ours.

### Why the margin is `1 + M` and not a number chosen to fit

`PREREG_extension_2026-12-01.md` is shipped in this folder so that this can be checked rather
than asserted. What it shows, and what it does not:

- It fixes `MARGIN = 1 + M`, with `M` "to be measured, not chosen", in an amendment timestamped
  **2026-12-02T13:55Z**, and its fallback if `M` could not be measured in time is `MARGIN = 5`.
  So the margin was pinned to 5 either way by that file - though note that **neither branch
  formally fired**: `M` was never measured at the new cap, because the new cap was never adopted,
  and the fallback was never invoked either, so the `M = 4` in use is the figure the amendment
  quoted in passing. An earlier draft of this item stopped at "pinned to 5 either way" and so
  presented as settled a number that arrived by neither of the two routes the rule provides.
- **The rule's wording omits the licence window its own figure depends on, and this file used
  not to say so.** Lines 69-71 of the amendment say to "enumerate adjacent pairs of disjoint
  ranges over the certified set at the new cap ... and take the largest excess", with no licence
  window. The `M = 4` in use is the maximum over adjacent pairs **licensing 240 or more**. With
  no window the worst adjacent overclaim is **5** (`59-92 | 93-121`, licenses 87, correct to 82,
  both blocks over the 20-value floor), giving `279 - 6 = 273`; over condition (a)'s own class,
  gaps allowed, it is **7** (`32-112 | 199-242` at licence 147, `82-157 | 196-251` at 174),
  giving 271. `CLAIM.md` sets out both gaps and why the claim nonetheless takes 274. This file
  previously described the margin without either caveat.
- **But do not read this as an out-of-sample commitment for *this* claim, because it is not.**
  The amendment itself quotes the figure: it says the reviewer's enumeration over the existing
  `n <= 400` rows found that "overclaims reach **4**". (The same sentence adds that 16
  determinations licensing 276 or more contradict the claim it was written for, **at its last
  decimal**. That file is shipped unedited, and the count 16 is correct against the 276-decimal
  string it was about - against the 274 claimed here it is **0**, see the table in section 2 -
  but **the "at its last decimal" clause is false**: a reviewer found that `56-215 | 216-318`
  and `100-234 | 235-334` each license 276 and clash at decimal **275**, and we have reproduced
  both. An earlier draft of this parenthesis quoted the sentence while cutting it off just
  before that clause, which hid the error rather than reporting it.) So `M = 4` over
  this claim's own data was
  already known when the rule was written. What the file treats as unknown is `M` *at the new
  cap* of 405, which the extension never reached. The honest statement is therefore the narrow
  one: the margin's **form**, and the number 5, were fixed in writing before this claim was
  retargeted from 276 to 274, by a file written for a different claim - and not before the
  worst overclaim on this claim's data was known. The direction of the remaining risk is that
  the claim would be less conservative than advertised, while still standing five decimals
  below determinations that license 279, 281 and 285 - and the criterion asks for no margin at
  all.
- **It was written for a different claim.** That file pre-registers an *extension* of the ladder
  past `n = 400`, aiming at a cap of 405 and a figure near 340. That attempt **failed** - see
  `RESULT_extension_2026-12-02.md`, also shipped here, which reports the rejection rather than
  reporting a success at a cap chosen afterwards. The margin rule is the one piece of it that
  transfers to this claim, and applying it to this claim's pairs gives `279 - 5 = 274`.
- **One sentence in it is superseded, and says so only here.** Its amendment reads "the 276 claim
  is being reduced to 275 for the same reason". 275 was what dropping the single contradicted
  decimal 276 would give. Applying the file's own `1 + M` rule to the three pairs' weakest
  licence of 279 gives 274, which is one decimal more conservative, and that is the claim. The
  file is shipped unedited; this paragraph is the correction.
- **The two shipped pre-registration files are not internally consistent about the margin, and a
  reader comparing them will see it.** The amendment is timestamped 2026-12-02T13:55Z and
  replaces `MARGIN = 3` with `1 + M`; `RESULT_extension_2026-12-02.md`, written after it, still
  applies `MARGIN = 3` in its headline arithmetic - "`D = 325 - 3 = 322`" - and only then, in
  its section 3, works through what the amendment would have given. Nothing turns on it there,
  because that extension failed at every margin from 3 to 5 and would have needed 24, and the
  file says so. It is recorded here because a reviewer who reads the two files side by side
  should not have to guess whether the inconsistency hides a choice: the extension attempt is
  rejected either way, and **this** claim uses the amended rule, `1 + 4 = 5`.

Under the strict reading of condition (c) the parity route also fails on arithmetic: its odd
block tops out at `n = 399`, and `399/333 = 1.198`, short of the required 1.2. The disjoint
route clears it on every block.

## 3. The measured table

The rows below are from `code/design_survey_2026-12-01d.py`. **Three honest notes about that**,
because that program is kept byte-identical to the version that produced the table and its
output has since gone out of date in three places.

1. It prints a final block headed "the condition (c) witnesses of the claim" - parity splits
   ending at 400, licensing 339/338/333/313/278 - and still labels parity `96-333` as
   "<- THE CLAIM", a stale label from when the claim rested on that design. Those rows are
   **left out of the table below** because they describe the superseded parity route, and the
   witnesses this claim actually uses are the three listed in **section 5** and in `CLAIM.md`,
   at 326/328/334. (An earlier draft cross-referenced "section 1" for those witnesses; section 1
   does not contain them.)
2. Its condition (c) block is the superseded parity one, for the same reason.
3. **Its closing paragraph still prints "0 in 509 pairs of disjoint ranges."** That figure is
   withdrawn - see section 4 item 4 - and replaced by the exhaustive enumeration in section 2,
   which finds 2,454 adjacent pairs that overclaim and **907** that contradict this claim. A
   reviewer following section 6's instruction to re-run the survey reads that withdrawn figure
   presented as current, and an earlier draft of this paragraph listed only the first two notes,
   so the pointer was incomplete. **Ignore that closing paragraph.** The program is not edited,
   because its results were already seen and the standing rule is that a post-results change
   becomes a new dated file rather than a silent correction.

So the table is a selection from the program's output, not the whole of it, and three of the
program's own lines are out of date in ways the program itself does not know.

`LICENSES` is how many leading decimals the two blocks agree on - what condition (a) would
license from that pair. `CORRECT` is how many each block alone gets right against a reference it
did not produce: the adjacent pair `97-248 | 249-400`, which reaches 298 decimals. That
reference is cross-checked against the parity split of the same rows `97-400`, which is a design
class this file criticises - so the cross-check confirms arithmetic agreement, not independence
of geometry. `OVERCLAIM` is the difference, marked `n/a` where a design licenses more than the
reference determines, so accuracy cannot be measured that far.

| design | nodes | licenses | correct | overclaim | vs the claim |
|---|---|---|---|---|---|
| parity `96-333` (the origin of the figure 276) | 119+119 | 276 | 276 | 0 | reaches it, +2 |
| mod-4 `{0,3}\|{1,2}` `96-333` | 119+119 | 277 | 276 | **+1** | reaches it, +3, but wrong at 277 |
| mod-3 `{0}\|{1}` `96-333` | 80+79 | 209 | 209 | 0 | short by 65 |
| comb, runs of 7 | 119+119 | 274 | 274 | 0 | reaches it exactly |
| comb, runs of 20 | 120+118 | 273 | 273 | 0 | short by 1 |
| contiguous halves `96-214\|215-333` | 119+119 | 247 | 247 | 0 | short by 27 |
| shells `96-155+274-333\|156-273` | 120+118 | 274 | 274 | 0 | reaches it exactly |
| shells `96-170+290-333\|171-289` | 119+119 | 265 | 265 | 0 | short by 9 |
| **disjoint ranges `10-214\|215-333`** | 205+119 | **281** | 281 | 0 | reaches it, +7 |
| **disjoint ranges `40-220\|221-333`** | 181+113 | **285** | 285 | 0 | reaches it, +11 |
| **disjoint ranges `80-230\|231-333`** | 151+103 | **279** | 279 | 0 | reaches it, +5 |
| disjoint ranges `120-240\|241-333` | 121+93 | 261 | 261 | 0 | short by 13 |
| parity `217-400` | 92+92 | 265 | 264 | **+1** | **contradicts at 265** |
| parity `241-400` | 80+80 | 242 | 242 | 0 | short by 32 |
| parity `261-400` | 70+70 | 222 | 220 | **+2** | **contradicts at 221** |
| parity `281-400` | 60+60 | 199 | 199 | 0 | short by 75 |

The three rows in bold are the condition (a) witnesses. The two rows marked *contradicts* are
the reason the claim does not rest on a parity split.

**The last column was wrong in an earlier draft and is corrected here.** It is the comparison
against the **claim**, so it moved when the claim moved from 276 to 274, and the earlier draft
carried the 276-era numbers: every "short by" was two too large and every "+" two too small -
"short by 29" for the contiguous halves where it is 27, "+3" for `80-230 | 231-333` where it is
+5. Two rows change character rather than magnitude: `comb, runs of 7` and
`shells 96-155+274-333 | 156-273` were listed as falling "short by 2" and in fact **reach the
claim exactly**, licensing 274 and getting all 274 right. The column the program prints is
computed against whichever claimed-digits file it is given, so re-running it as section 6 item 2
shows reproduces this table including that column; the stale figures came from transcribing an
older run, which is the failure mode of a table kept by hand beside a program that prints it.

## 4. Seven arguments from earlier drafts, withdrawn, plus one milder

All seven were used to defend the extra decimals. All seven were refuted against this same data,
most of them by reviewers, and several after an earlier draft had already been "repaired" once -
item 1 is on its second correction. (An earlier draft of this paragraph said "all five" twice
while the list below held seven, because items 6 and 7 were added without the paragraph being
reread. A reviewer counted them.) They are listed rather than deleted, because a reader
comparing drafts would find them and reasonably wonder what else was removed quietly.

The pattern is worth stating once, plainly: **every general claim these drafts made about the
method turned out false, while every measured number held.** That is why this file now reports
measurements and names designs instead of arguing from properties.

1. **"The enclosure shows split-half blocks are individually better determined."** False, and
   the correction has itself been corrected once. What is measured is that **the number of
   decimals an enclosure pins anti-correlates with how many the block gets right**: Spearman
   about **`-0.73`**, and **`-0.67`** after excluding blocks whose accuracy is capped by the
   reference's own length. An earlier draft of this item wrote that "enclosure *width*
   anti-correlates with accuracy", which is the opposite in sign - a *wider* enclosure goes with
   *more* correct decimals, because pinning fewer decimals is what width means. **That draft also
   gave the coefficient as `-0.81` to `-0.83`, which is not reproducible**: the block set it used
   was never recorded, and a reviewer recomputing it over the 32 blocks of the section 3 table
   obtained the `-0.73` / `-0.67` pair above. Treat it as a direction, not a coefficient.
   Concretely, and now from shipped code rather than from a reviewer's figure - run
   `code/measure_overclaims_2026-12-03c.py` and read its "Single blocks" table:

   | block | decimals its enclosure pins | decimals it gets right |
   |---|---|---|
   | `96-214` | 371 | 247 |
   | `215-333` | 345 | **305** |
   | `10-214` | 367 | 281 |
   | `80-230` | 363 | 283 |
   | `231-333` | 352 | 279 |

   The block that pins the most is the least accurate of the five, but the ordering is **not**
   monotone across all five, and an earlier draft of this item said it was. The table's own
   figures break it: `80-230` pins 363 and is correct to 283, while `231-333` pins 352 and is
   correct to 279 - fewer pinned decimals *and* fewer correct ones, which the claimed
   anti-ordering forbids. What the five do support is the weaker and still sufficient statement
   that pinning far is no evidence of being accurate far.
   An earlier draft of this item could only say that `215-333` is
   "correct to **at least** 298", because the 298-decimal reference is not long enough to score
   it, and quoted **305** from a reviewer's own longer reference. Measured here against the
   334-decimal witness it is 305 - that reviewer's figure, reproduced from shipped code. The
   parity blocks of `[96,333]` pin 384 and are correct to 276; they are absent from the table
   only because they are not a contiguous range of `n` and that program measures ranges.
2. **"Designs differ in how many decimals they license, not which."** False. `parity [217,400]`
   and `parity [261,400]` are wrong inside their own licensed prefixes, and
   `parity [114,333]`, `[122,333]` and `[130,333]` contradict this claim.
3. **"Designs with at least 100 nodes per block do not overclaim."** False. `[50,333]` has 142
   nodes per block and overclaims by one; `[114,333]` has 110 and contradicts the claim.
4. **"Overclaiming is a property of too few nodes, not of interleaving as such."** False.
   Interleaving is a real and large effect: 239 of 300 randomised interleavings overclaim, and
   mod-4 overclaims at a full 119 nodes per block. An earlier draft contrasted that with "0 of
   509 adjacent disjoint splits"; **that comparator is withdrawn** - the exhaustive enumeration
   in section 2 finds 2,454 adjacent pairs that overclaim and **907** that contradict this claim.
   The effect is a difference in rate, not a clean/dirty dichotomy.
5. **"Pairs of disjoint ranges do not share a truncation error."** False as a property of the
   method, and it appears in the extrapolator's docstring as well as here. Disjoint blocks with
   a **gap** between them do share enough of it to overclaim: `100-228 | 239-333` licenses 266,
   is correct to 265, and contradicts this claim at decimal 266. Adjacency lowers the rate but
   does not eliminate it - see section 2.
6. **"Adjacent pairs were clean in 3243 adjacent pairs tested at caps 250-400."** False, and it
   was the basis of the old 3-decimal margin. The exhaustive enumeration replaces both the sample
   and the margin. Section 2 states what did and did not survive.
7. **"The worst overclaim found among disjoint pairs is 2."** False. This is the single most
   consequential error in the earlier drafts, because the margin was set from it, and it is why
   the claim is now 274 rather than 276. **The replacement figure depends on which pairs are
   counted, and an earlier draft of this item gave it as a bare "4", which is the figure for a
   narrower population than the words "disjoint pairs" describe.** Over adjacent pairs licensing
   240 or more - the population the margin rule's own wording points at - it is 4. Over the
   whole disjoint class with gaps allowed and a 20-value floor, which is what this withdrawn
   sentence actually said, it is **7**; with blocks down to 8 values, 9. `CLAIM.md` tabulates all
   four populations with their witnesses and states which row the claim rests on. The margin
   arithmetic in section 5 uses 4, and that choice, not the figure itself, is where the weight
   sits.

An eighth statement, milder, is also withdrawn: an earlier draft said the high-`n` block is "the
worst case for extrapolation to 0" because its `x = 1/n^2` values are small and bunched. It is
in fact the most accurate single block in the table above.

## 5. Where each decimal's support comes from

| decimals | supported by |
|---|---|
| 1 - 50 | the published value (condition b) |
| 1 - 247 | the contiguous-halves design `96-214 \| 215-333`, which is of the pre-registered **class** - the ranges themselves were not pre-registered, see section 1 |
| 1 - 274 | **the three condition (a) pairs, each of which reaches further**, plus all three strict condition (c) witnesses, which reach 326, 328 and 334, plus the independent 298-decimal reference. Two further pairs of disjoint ranges fall short (at 247 and 261) and agree with the claim on every decimal they do determine. `96-232 \| 233-333` reaches 275 using no row below `n = 96` and agrees with all 274 |
| 275 - 279 | determined by all three (a) pairs, and **not claimed** - this is the five-decimal margin, set at `1 + M` where `M = 4` is the worst overclaim measured in section 2. The margin is not decorative: of the 466,132 adjacent pairs that license 276 or more, **16 are wrong somewhere inside their first 276 decimals**, while **none** is wrong inside the 274 claimed. That enumeration caps `n` at 400. One row further out the adjacent pair `213-315 \| 316-405` licenses 275 and *is* wrong at decimal 274; no adjacent pair licensing 276 or more contradicts at either cap. See section 2 |
| beyond 279 | reached by individual determinations up to **354** - the parity split of `[15,400]`, which agrees with every one of the 274 decimals claimed, and 7 designs tie at that licence - and **not claimed**. An earlier draft of this row said 339, which is the largest of the five `(lo, 400)` parity designs the shipped program happens to run, not the largest over every `lo`; the figure understated the folder's own reach and is in the canonical table of the opening note |

## 6. What a reviewer should check

1. Re-derive the claim: `code/extrapolate_disjoint_2026-12-03c.py` against
   `object/certs_exact_1-400_dps450.jsonl` and `record/b073001.txt`. Then verify the three
   statements this folder makes about that file's lineage - that it is code-identical to the
   `12-03` file, that the `12-03` file differs from `12-02` by the one constant `CLAIM_D`, and
   that `12-02` is code-identical to the `12-01` file that actually ran - using the AST checks in
   `REPRODUCE.md` section 3.
2. Re-run the survey. It is the source of section 3; read the `OVERCLAIM` column first. **It
   takes two arguments and fails with `IndexError` without them** - an earlier draft of this
   item gave the bare program name, which does not run:

       python3 code/design_survey_2026-12-01d.py \
           object/certs_exact_1-400_dps450.jsonl object/beta_decimals_274.txt

   Then ignore its closing paragraph and its condition (c) block, for the three reasons given
   in section 3.
3. Re-measure the overclaims and the margin:

       python3 code/measure_overclaims_2026-12-03c.py \
           object/certs_exact_1-400_dps450.jsonl object/beta_decimals_274.txt

   This is the source of every overclaim figure in section 2. Check five things in its output
   in particular: that the two references agree with each other on all 298 decimals of the
   shorter one; that the three condition (a) witnesses overclaim by **0**; that the worst
   overclaim among the named pairs is **4**; that `44-211 | 212-314` licenses 274 and clashes at
   decimal **274**, the worst counterexample this claim has; and that its `+20%` self-check
   reproduces the claim's own three condition (c) witnesses, which is the evidence that the step
   rule it applies to the contradicting pairs is the claim's rule and not one invented for the
   purpose.

   **Two limits of that program, stated because a reviewer asked for them.** Its condition (c)
   self-check compares stepped ranges to the documented witnesses by integer equality, so it
   would not detect a step rule differing only below the rounding; and it never compares its own
   licensed digits with `object/beta_decimals_274.txt` as a file - it reads that file as the
   claimed string and reports clashes against it, which is not the same as reproducing the claim.
   Item 1 is the check that reproduces the claim.
4. Confirm the parity splits that contradict the claim really do - `[114,333]` at decimal 267,
   `[122,333]` at 263, `[130,333]` at 258. They are this claim's main piece of
   self-incriminating evidence and should not be taken on trust.
5. Confirm mod-4 licenses 277 and is wrong at decimal 277.
6. **Find pairs of disjoint ranges that contradict the claimed digits. They exist, and an earlier
   draft of this item wrongly said "none was found here".** Among the pairs section 2 names,
   fourteen contradict inside the claimed 274: adjacent `215-313 | 314-400` at decimal 267, adjacent
   `44-211 | 212-314` and **ten** more at 274 or 273, gapped `9-207 | 311-400` at
   273, gapped `100-228 | 239-333` at 266. (An earlier draft of this item said "nine more", which
   makes the list add to thirteen against its own total of fourteen; the table in section 2 has
   fourteen rows, eleven of them clashing at 274 or 273, so "fourteen" was right and "nine" was
   wrong. An earlier draft of this item also listed adjacent
   `75-222 | 223-324` "at decimal 276" among them. It is wrong at 276, but 276 is no longer
   claimed, so it agrees with every decimal this claim makes - it belongs in the margin evidence
   of section 2, not here. The same correction applies to gapped `151-267 | 310-400`, wrong at
   275.) The test that matters is not whether any contradicting pair exists - **907** adjacent
   ones do - but whether any **adjacent** pair licensing **276 or more** contradicts. None does,
   in either of the two enumerations, nor in a third that raises the cap to 405. Try to find one.
   Two cautions before you do, both of which cost this folder a false headline:

   - **The enumeration covers no gapped pairs.** Gapped `9-207 | 311-400` licenses 276 and does
     contradict, at decimal 273.
   - **The threshold was stated as 275 in three earlier drafts, and at a cap of 405 that is
     false.** `213-315 | 316-405` is adjacent, licenses 275, and is wrong at decimal 274. It is
     the only adjacent counterexample licensing 275 or more at any cap we have enumerated, it
     needs a row the shipped object does not contain, and it reverts under item 7's step. If you
     are looking for the weakest point in this folder's reasoning, start there rather than here:
     the pair is already known and already disclosed, so finding it again confirms the
     disclosure rather than breaking the claim. What would break the claim is item 7.
7. **Then try the harder version, which is the one the claim would fail.** Find a pair that
   satisfies condition (a) *and* condition (c) and still contradicts. For every contradicting
   pair named above, `measure_overclaims_2026-12-03c.py` applies the claim's own +20% step and
   reports the outcome per pair. Given the certificates shipped here it steps seven, which
   revert, licensing between 319 and 328 and then agreeing with every claimed decimal, and
   reports that the other seven need rows at `n = 411` to `480`. **Those rows exist** - section
   1 of `RESULT_extension_2026-12-02.md` reports `401..486` - and given a certificates file that
   reaches 486 the same program steps all fourteen and all fourteen revert, the seven licensing
   319, 325, 326, 327, 328, 328 and 330. An earlier draft of this item said the rows "do not
   exist", which was false and which conceded a limitation the folder did not have. **Read that
   program's per-pair lines and not its closing summary**, which says "already reaching n = 400"
   and so repeats the error this file corrects, and which also still asserts the needed rows do
   not exist; its own per-pair output prints 411, 418, 428, 435 and 444 for five pairs that never
   reach 400. What remains true is that those seven verdicts rest on rows carrying one proof of
   their enclosure rather than two, and that is not argued away here. Two reviewers have searched much wider: one
   over 16,950 adjacent pairs with both ends `<= 333` - the range in which the step stays inside
   the certified set - found sixteen that contradict and reported that none survived the step,
   three of them going on to reproduce all 274 decimals and thirteen no longer licensing that
   far; a later panel swept **all 5,410,240** adjacent pairs in that range, found **4,548**
   contradicting and steppable, and reported that **none** survives, together with 1,588
   contradicting gapped pairs from about 3,000,000 random gapped designs, none of which survives
   either. **Neither search is reproduced by anything shipped here**; both are listed among the
   unreproducible figures at the top of this file, and repeating them is the single most useful
   thing a reviewer can do with this claim. The second panel also recorded the reading of
   condition (c) its conclusion depends on; that caveat is in section 2 and is not repeated here.
8. Read `REPRODUCE.md` section 2 before touching a certificate: three field conventions are not
   the obvious ones, the sign convention of the certifier is the negation of the document's, and
   the root-interval test needs the positivity condition stated there.

## 7. Two notes on the review that produced this folder

Neither bears on the digits. Both are recorded because a reviewer who hears of them second-hand
should be able to find the first-hand account here.

**A reviewer reported that files were appearing and disappearing under `record/` while it
worked, and withdrew the report.** It is recorded because "the folder changed under me" is the
kind of claim that, left unexamined, would make every other finding in the same verdict
untrustworthy. It was checked rather than waved away: the five files the reviewer saw listed
under `record/` exist in `panel/` with modification times from 2026-12-01 and 2026-12-02 and
were not created during its run; `record/` holds exactly two files; and the folder manifest
verified every entry. Asked for the literal command, the reviewer had chained two `ls`
invocations - and because `ls` of a single directory prints no header, five `panel/` names landed
underneath the `record:` heading of the previous listing. The reviewer withdrew the finding. No
file content from `panel/` reached it, and nothing in the claim folder was edited during any
review round: repairs are made in a new folder, which is why this one exists.

**The figures from the panel enumerations are attributed, not adopted.** Where this file quotes
907, 0, 2,481, 1,562, 5,410,240, 4,548 or 1,588, those are reviewers' measurements with
implementations not shipped here, and the attribution list at the top of this file says so. They
are quoted because they correct or extend our own figures - in two cases against our own
interest - and not because we can reproduce them. What is shipped is the arithmetic for the
named designs, in `code/measure_overclaims_2026-12-03c.py`.
