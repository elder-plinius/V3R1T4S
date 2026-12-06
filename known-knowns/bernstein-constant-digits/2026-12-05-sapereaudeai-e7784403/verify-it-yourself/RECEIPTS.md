# Receipts: the real output of `run_checks.sh`

Produced by running, from the package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

- When: **2026-12-05T16:51:42Z**, the run that produced the output below.
- Machine: AMD Ryzen 7 6800HS, 8 physical / 16 logical cores, 15.2 GB RAM, Windows 11.
- Python: **CPython 3.11.15**, standard library only. No numpy, no mpmath, no python-flint.
- Elapsed: **179 seconds**. Exit status 0, last line `PASS`, `checks failed: 0`.
- `PYTHON` was set to a specific interpreter for this run. On this machine `python3` is the
  Microsoft Store stub, which exits 49, and `python` belongs to another application; the
  script's own interpreter probe rejects the stub, and the override is documented in
  `run_checks.sh` for anyone whose machine has the same arrangement.

**This file was regenerated on 2026-12-05 and the whole of it is new.** The previous version
was the **247**-decimal package's output: it reported `D = 247`, named an object file
`beta_decimals_247.txt` that this package does not contain, described the node blocks as
`96..214 | 215..333`, and covered five sections where the shipped checker now has eleven. It
was stale rather than wrong when written, and it is replaced here by a real run of the program
actually in this folder. The output below is copied byte for byte from that run.

Output, unedited:

```
0. object integrity against SHA256SUMS
  ok    every object/ file matches its recorded sha256  15 files checked, 0 differ

1. de la Vallee Poussin brackets of the sample certificates (a SAMPLE of 12/400)
  ok    n=1    both bounds certified from the definition
  ok    n=2    both bounds certified from the definition
  ok    n=35   both bounds certified from the definition
  ok    n=44   both bounds certified from the definition
  ok    n=72   both bounds certified from the definition
  ok    n=73   both bounds certified from the definition
  ok    n=77   both bounds certified from the definition
  ok    n=85   both bounds certified from the definition
  ok    n=99   both bounds certified from the definition
  ok    n=118  both bounds certified from the definition
  ok    n=120  both bounds certified from the definition
  ok    n=128  both bounds certified from the definition
  ok    sample rows certified  12 of 12

2. the claimed decimals, re-derived in exact rational arithmetic
  ok    bounds file holds 400 rows  n=1..400
  ok    the claimed value carries 274 decimals  found 274
  ok    D >= 60 as the criterion requires  D = 274
  ok    ranges 10-214 and 215-333 are disjoint AND adjacent  no row in both, and no gap between them
  ok    10-214 | 215-333 (205+119 nodes) licenses 281 decimals and reproduces all 274 claimed  margin over the claim: 7 decimals
  ok    ranges 40-220 and 221-333 are disjoint AND adjacent  no row in both, and no gap between them
  ok    40-220 | 221-333 (181+113 nodes) licenses 285 decimals and reproduces all 274 claimed  margin over the claim: 11 decimals
  ok    ranges 80-230 and 231-333 are disjoint AND adjacent  no row in both, and no gap between them
  ok    80-230 | 231-333 (151+103 nodes) licenses 279 decimals and reproduces all 274 claimed  margin over the claim: 5 decimals
  ok    every pair offered for condition (a) reaches past the claim  the weakest licenses 279 against a claim of 274
  ok    and the three pairs agree with each other on all 279 decimals of the weakest

3. condition (b): the first 50 decimals against the published value
  ok    the published comparator has 50 decimals  found 50
  ok    our first 50 decimals match the published value
  ok    D is strictly greater than the published count  274 against 50

4. condition (c): the STRICT reading - every block's own largest n raised by >= 20%
  ok    both blocks' largest n rise by at least 20%  230->276 (+20.0%) and 333->400 (+20.1%)
  ok    80-276 | 277-400 (197+124 nodes) licenses 334 decimals and reproduces all 274 claimed  the raised determination holds the claim with 60 decimals to spare

5. the design-provenance evidence of DESIGN_PROVENANCE.md, re-checked here
   This claim's figure was reached by a design chosen after the counts were known, and
   earlier drafts defended it with seven arguments that were then refuted. These are
   the checks that replaced them, including the evidence against this claim.
  ok    the pre-registered contiguous halves 96-214 | 215-333 license 247 decimals  they license 247
  ok    and all 247 are a prefix of this claim, not in conflict with it
  ok    the superseded split-half pair of [96,333] licenses 276 and reproduces all 274 claimed  119+119 nodes - this is where the figure 276 came from, before the margin was corrected
  ok    a split-half pair of [114,333] with 110 nodes per block CONTRADICTS this claim  it licenses 267 decimals and first disagrees at decimal 267 - so a split-half pair can be wrong inside its own licensed prefix even with ample nodes
  ok    the mod-4 split licenses 277 decimals, three more than this claim  it licenses 277 against a claim of 274
  ok    its first 274 decimals agree with this claim
  ok    but its decimal 277 is contradicted by the raised determination of section 4  mod-4 gives '2' there, the raised determination gives '5' - so a design can license three decimals past this claim and be wrong at the furthest one

6. two things an earlier draft of this package asserted, measured here instead
  ok    the reference (disjoint ranges 97-248 | 249-400) reaches past the claim  it reaches 298 decimals
  ok    and agrees with all 274 claimed decimals
  ok    enclosure width does not measure accuracy - it runs the OTHER WAY here  a split-half block pins 384 and is correct to 276; the contiguous high block pins 345 and is correct to >=298. The draft that inferred quality from the enclosure had it backwards
  ok    and the [114,333] pair of section 5 licenses more than it gets right  licenses 267, correct to 266: overclaim of 1 decimal(s)

7. two more statements earlier drafts got wrong, re-derived here as corrections
  ok    a GAPPED disjoint pair 100-228 | 239-333 overclaims AND contradicts this claim  licenses 266, correct to 265, first disagrees at decimal 266 - INSIDE this claim's prefix. So disjointness alone is not the safe property. Adjacency is better but is not safe either: see section 8. All three condition (a) pairs are adjacent, and the margin does the rest
  ok    this claim needs NO row below n = 96, contrary to an earlier draft  the best adjacent pair confined to n >= 96 at the cap n <= 333 is 96-232 | 233-333, which licenses 275 and reproduces all 274 claimed decimals. Earlier drafts said reaching the claim required rows below 96, and before that reported this pair as 269 from a search that stepped the split by ten and missed the maximum. Both are withdrawn. The three pairs offered do reach lower, because they license more

8. why the claim stops at 274 and not at 276 - the margin, measured
   Earlier drafts held a 3-decimal margin and justified it by 'the worst overclaim found
   among disjoint pairs is 2'. Both named pairs below refute that, and both would have
   been admitted by the old margin. This is the evidence that reduced the claim.
  ok    75-222 | 223-324 licenses 278, which the 298-decimal reference is long enough to score  if this ever fails, the overclaim below is an artefact of the reference's length and not a measurement of the pair; DESIGN_PROVENANCE.md section 2 gives the 334-decimal determination to use instead
  ok    75-222 | 223-324 (adjacent) licenses 278, is correct to 275, and is WRONG at decimal 276  overclaim of 3 decimal(s) - more than the 2 an earlier draft called the worst case
  ok    118-245 | 293-385 licenses 279, which the 298-decimal reference is long enough to score  if this ever fails, the overclaim below is an artefact of the reference's length and not a measurement of the pair; DESIGN_PROVENANCE.md section 2 gives the 334-decimal determination to use instead
  ok    118-245 | 293-385 (gapped) licenses 279, is correct to 275, and is WRONG at decimal 276  overclaim of 4 decimal(s) - more than the 2 an earlier draft called the worst case
  ok    the largest overclaim measured here is 4, so the margin 1 + M is at least 5  the weakest condition (a) pair licenses 279, so D = 279 - 5 = 274
  ok    and that is exactly the claimed D  279 - 5 = 274 = D
  ok    a pair licensing as much as our weakest pair is wrong at decimal 276  118-245 | 293-385 licenses 279, the same as 80-230 | 231-333, and is wrong at 276. That is why decimal 276 is not claimed even though the pairs offered here reach it

9. what happens to a CONTRADICTING design under condition (c), and where that stops
   Section 7 found a determination that contradicts this claim. The question the claim
   stands or falls on is whether any design can satisfy condition (a) AND condition (c)
   and still contradict it. That is tested here on the one contradicting design named in
   this package that the certified set is long enough to step - and the two it is not.
  ok    the +20% step used below is the claim's own rule, not one invented for this check  applied to the three condition (a) pairs it reproduces exactly the three condition (c) witnesses documented in section 4 - 10-257 | 258-400, 40-264 | 265-400 and 80-276 | 277-400 - so the same rule is being used for and against the claim
  ok    the contradicting pair 100-228 | 239-333 REVERTS under the +20% step  stepped to 100-274 | 287-400 it licenses 319 and agrees with every one of the 274 claimed decimals, decimal 266 included - the decimal at which the unstepped pair was wrong. So that design contradicts the claim only while condition (c) is not applied to it
  ok    a design whose largest n is 333 CAN be stepped  333 * 1.2 = 399.6, which rounds up to 400, and the ladder reaches 400
  ok    a design whose largest n is 334 CANNOT  334 * 1.2 = 400.8, which rounds up to 401, and the ladder stops at 400. So the boundary of condition (c) is a largest n of 333, not of 400
  ok    and condition (c) CANNOT be tested on the other two contradicting pairs named here  215-313 | 314-400 and 9-207 | 311-400 have a largest n above 333, so stepping them needs certified rows to n = 480 while the ladder stops at 400. For those two designs condition (c) is UNTESTED, not passed. This package does not claim otherwise, and a reader weighing the argument above should weigh this with it

10. the designs that satisfy condition (a) at exactly 274 decimals and DISAGREE
    Condition (a) is satisfied by any pair of disjoint blocks whose determinations agree
    on at least 274 decimals, so the question the claim turns on is not whether SOME
    design agrees - section 2 offers three - but whether a design that satisfies (a) at
    exactly 274 disagrees. Eleven do. They are the highest-licensing contradicting
    adjacent pairs that exist here: of the 907 that contradict, none licenses more.
  ok    the reference used to score the designs below reaches 334 decimals  it is the condition (c) witness of section 4, 80-276 | 277-400, and it is the longest determination this package ships

    pair                  LIC  CORR   OC CLASH d274  +20% version          LIC2 verdict
    36-209 | 210-312      274   272    2   273    3  36-251 | 252-375       328 reverts
    44-211 | 212-314      274   273    1   274    4  44-254 | 255-377       327 reverts
    48-212 | 213-315      274   273    1   274    5  48-255 | 256-378       327 reverts
    65-217 | 218-319      274   273    1   274    4  65-261 | 262-383       327 reverts
    67-218 | 219-320      274   273    1   274    5  67-262 | 263-384       328 reverts
    80-223 | 224-324      274   273    1   274    3  80-268 | 269-389       328 reverts
    118-244 | 245-342     274   273    1   274    5  118-293 | 294-411        - UNTESTABLE needs n=411
    129-251 | 252-348     274   273    1   274    4  129-302 | 303-418        - UNTESTABLE needs n=418
    142-260 | 261-356     274   273    1   274    5  142-312 | 313-428        - UNTESTABLE needs n=428
    152-267 | 268-362     274   273    1   274    4  152-321 | 322-435        - UNTESTABLE needs n=435
    164-276 | 277-370     274   273    1   274    5  164-332 | 333-444        - UNTESTABLE needs n=444

  ok    every licence above is within the reference's own length, so no overclaim is clipped  the largest is 274 against a reference of 334; if this ever fails, the CORR and OC columns are artefacts of the reference's length and not measurements of the designs
  ok    all 11 of them license exactly 274, the claimed length  not one licenses more, which is why 274 is the claim and 275 is not
  ok    and every one of them disagrees with the claim inside its own licensed prefix  first disagreement at decimal 273, 274
  ok    NO design here satisfies condition (a) at 274 and survives condition (c)  6 revert under the +20% step and 5 cannot be stepped at all
  ok    but 5 of the 11 are UNTESTABLE, which is untested and NOT passed  their +20% versions need certified rows beyond n = 400, which do not exist here. That is the weakest point of this claim and it is not hidden

note: Section 1 is a SAMPLE of 12 rows out of 400 - the target bank's prescribed 10-row method plus the two exactly-known anchor rows. It is not a proof that all 400 rows hold; panel/reproduce.md records a reviewer doing all 400.
note: Section 1 is rigorous but not exact: every bound is rounded outward, so a pass is sound, and a bound that cannot be resolved at 900 digits is reported as not certified rather than passed.
note: Condition (c) is verified here on one of the three witnesses in CLAIM.md, the cheapest to compute. The three license 326, 328 and 334 decimals of their own; only the first 274 are claimed, because testing +20% on them in turn would need certified rows beyond n=480, which do not exist here.
note: Evidence against this claim, kept in: a split-half pair of [114,333] with 110 nodes per block licenses 267 decimals and contradicts the claim at decimal 267. Two more do the same ([122,333] at 263, [130,333] at 258). That is why condition (a) here rests on ADJACENT pairs of disjoint n-ranges, which overclaim at a far lower RATE - 2,454 of 1,126,409 enumerated pairs, 0.22% - but are not clean: 907 of them contradict these digits, and the highest licence among those 907 is 274, exactly the claimed length. An earlier version of this note claimed '0 of 509' and is withdrawn, and a later one gave the count as 935, which is the count against the superseded 276-decimal string. See sections 7, 8 and 10.
note: Enclosure width is used nowhere in this claim to set D. It is reported, not relied on. (An earlier version of this file stated that as a 'check' whose condition was vacuously true; it is a statement, so it is stated.)
note: Evidence against the method, kept in: the gapped disjoint pair 100-228 | 239-333 licenses 266 decimals, is correct to 265, and contradicts the claim at decimal 266 - which is INSIDE the claimed prefix. Disjointness is not sufficient, and neither is adjacency; see section 8. The claim's 5-decimal margin is 1 + M where M = 4 is the largest overclaim measured in an exhaustive enumeration. An earlier version of this note said the margin was 3 because 'the worst overclaim found among disjoint pairs is 2'; that was false, and correcting it is why this claim is 274 and not 276.
note: The margin is the whole basis of the extra decimals, so it is re-derived here rather than asserted: two pairs that license past 276 are wrong at or before it, the largest overclaim is 4, and 279 - (1 + 4) = 274 is the claim. A reader who wants the figure the old 3-decimal margin would have given should note that it would have admitted both of these pairs.
note: Condition (c) is the filter that removes the contradicting design this checker can step: 100-228 | 239-333 is wrong at decimal 266 and its +20% version reproduces all 274 claimed decimals. The limit is equally real - a design whose largest n is above 333 cannot be stepped at all, because the rows that step would need do not exist, so for those designs condition (c) is untested rather than passed. Over the whole 1,126,409-pair enumeration a reviewer measured 283 of the 907 contradicting pairs - 31% - as untestable for exactly that reason, and all 624 that can be stepped revert. Section 10 measures the eleven that matter most.
note: The eleven adjacent designs that license exactly 274 and contradict this claim are measured in section 10, not merely named: 6 of them revert under condition (c) and 5 cannot be stepped at all, so for those 5 condition (c) is untested rather than passed. None survives. If any did, this checker would FAIL, which is the point of putting them in it.

checks failed: 0
PASS
```

## Does the checker actually reject a bad object?

A checker that passes everything is checking nothing, so this was tested rather than assumed,
on this package and not on an earlier one. On a **copy** of the package, decimal 201 of
`object/beta_decimals_274.txt` was changed from `3` to `4` **and that copy's `SHA256SUMS` was
regenerated**, so the integrity check in section 0 could not notice and only the mathematics
could. Section 0 duly passed on the copy. The run took the same 179 seconds and ended:

```
checks failed: 11
   10-214 | 215-333 (205+119 nodes) licenses 281 decimals and reproduces all 274 claimed
   40-220 | 221-333 (181+113 nodes) licenses 285 decimals and reproduces all 274 claimed
   80-230 | 231-333 (151+103 nodes) licenses 279 decimals and reproduces all 274 claimed
   80-276 | 277-400 (197+124 nodes) licenses 334 decimals and reproduces all 274 claimed
   and all 247 are a prefix of this claim, not in conflict with it
   the superseded split-half pair of [96,333] licenses 276 and reproduces all 274 claimed
   its first 274 decimals agree with this claim
   and agrees with all 274 claimed decimals
   this claim needs NO row below n = 96, contrary to an earlier draft
   the contradicting pair 100-228 | 239-333 REVERTS under the +20% step
   NO design here satisfies condition (a) at 274 and survives condition (c)
FAIL
EXIT 1  ELAPSED 179s
```

**11 separate checks caught a single altered digit**, spread across 7 of the eleven sections and
reached by independent routes: the three condition (a) pairs, the condition (c) witness, the
pre-registered contiguous halves, the superseded split-half pair, the mod-4 split, the
298-decimal reference, the lowest-reaching pair confined to `n >= 96`, the contradicting pair
that reverts under the +20% step, and the eleven-design sweep of section 10.

Two things about that result are worth more than the count.

**Condition (b) still passed, and should have.** The altered digit is decimal 201, far past the
50 published decimals that (b) compares:

```
3. condition (b): the first 50 decimals against the published value
  ok    the published comparator has 50 decimals  found 50
  ok    our first 50 decimals match the published value
  ok    D is strictly greater than the published count  274 against 50
```

A checker whose section 3 had also failed would have been reporting a dependency it does not
have.

**Section 10's own arithmetic moved, in the right direction.** On the clean package it reports
`6 revert under the +20% step and 5 cannot be stepped at all`; on the tampered copy it reports
`0 revert`. "Reverts" means the stepped design agrees with every claimed decimal, so once a
claimed decimal is wrong, nothing reverts. The check that no contradicting design survives is
therefore not a constant: it is computed against the object in the folder.

## One defect found in this checker while writing it, and fixed

The first version used Python's `abs()` on `Decimal` values. `abs()` applies the
**thread-default** decimal context, whose precision is 28 digits, not the 900-digit contexts
the checker sets up. It was silently truncating 447-digit values and rounding them, which moved
results across the bracket endpoints and reported 11 of 12 **valid** rows as failures. The fix
is `copy_abs()`, which performs no rounding, plus widening the default context so that any
operation overlooked in future loses precision rather than correctness. It is recorded here
because the failure mode is quiet: it produced confident wrong answers, in both directions,
with no error raised.
