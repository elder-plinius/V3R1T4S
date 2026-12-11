# Receipts: the checker's own output, from two real runs

Both blocks below are the verbatim stdout of `sh verify-it-yourself/run_checks.sh`, copied from
the files those runs wrote. Nothing here is retyped, summarised or reconstructed.

| | clean run | tamper run |
|---|---|---|
| started (UTC) | 2026-12-06T20:38:00Z | 2026-12-06T20:46:36Z |
| wall clock | 458 s | 403 s |
| exit status | **0** | **1** |
| last line | **PASS** | **FAIL** |
| checks failed | 0 | 19 |
| sha256 of the output | `4fa651b02d1ed3666b595a35d3490caaa3a4df4a4e95dd384f7586b06a9f10a9` | `8cf50712986757a8927107783444322f1c91a6ce99601a3f64e592e86f8ba5d4` |

A third run, clean, started 2026-12-06T20:54:16Z and took 417 s. **Its output is byte-identical
to the first clean run** - the same sha256, `4fa651b02d1ed3666b595a35d3490caaa3a4df4a4e95dd384f7586b06a9f10a9` - which is why the time is quoted as a
range of 403 to 458 s rather than a single number. The spread is machine load; the checker is
deterministic.

Environment: Python 3.11.15 (MSC v.1944, 64-bit) on Windows 10.0.26300, standard library only.
The checker needs no package installed. On this machine `python3` is the Microsoft Store stub, so
the interpreter was passed explicitly with `PYTHON=...`, exactly as `README.md` documents.

## 1. The clean run: PASS

This is the run against the package as shipped. Section 0 verifies 22 `object/` files against
`SHA256SUMS`; sections 2 to 5 re-derive the 334 decimals in exact rational arithmetic over all
six determinations; sections 6 to 9 measure the regime, the margin, the contradicting designs and
the claim's own limits.

```
0. object integrity against SHA256SUMS
  ok    every object/ file matches its recorded sha256  22 files checked, 0 differ

1. de la Vallee Poussin brackets of the sample certificates, from the definition
   shipped: 19 rows, n = 1, 2, 35, 44, 72, 73, 77, 85, 99, 118, 120, 128, 260, 268, 280, 312, 322, 336, 344
   checked here: 13 (every n <= 128, plus the largest shipped row n = 344)
   NOT checked here, for the time budget stated in the docstring: n = 260, 268, 280, 312, 322, 336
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
  ok    n=344  both bounds certified from the definition
  ok    checked sample rows certified  13 of 13

2. the claimed decimals, re-derived in exact rational arithmetic
  ok    bounds file holds 486 rows  n=1..486
  ok    the bounds file has no gaps
  ok    every row carries verdict PASS and clears_1e-60  486 rows
  ok    every row was solved at the same working precision  dps 600
  ok    the claimed value carries 334 decimals  found 334
  ok    D >= 60 as the criterion requires  D = 334
  ok    pair A's split point is the pre-registered rescaling of 214  round(214 * 405/333) = 260
  ok    pair B's split point is the pre-registered rescaling of 220  round(220 * 405/333) = 268
  ok    pair C's split point is the pre-registered rescaling of 230  round(230 * 405/333) = 280
  ok    witness A' is pair A with both blocks' largest n raised by 20%  260->312 and 405->486
  ok    witness B' is pair B with both blocks' largest n raised by 20%  268->322 and 405->486
  ok    witness C' is pair C with both blocks' largest n raised by 20%  280->336 and 405->486
  ok    A: ranges 10-260 and 261-405 are disjoint  no row in both
  ok    A   10-260 | 261-405 (251+145 nodes) pins 500/475, agrees on 342, reproduces all 334 claimed  margin over the claim: 8 decimals
  ok    B: ranges 40-268 and 269-405 are disjoint  no row in both
  ok    B   40-268 | 269-405 (229+137 nodes) pins 496/477, agrees on 351, reproduces all 334 claimed  margin over the claim: 17 decimals
  ok    C: ranges 80-280 and 281-405 are disjoint  no row in both
  ok    C   80-280 | 281-405 (201+125 nodes) pins 494/482, agrees on 339, reproduces all 334 claimed  margin over the claim: 5 decimals
  ok    A': ranges 10-312 and 313-486 are disjoint  no row in both
  ok    A'  10-312 | 313-486 (303+174 nodes) pins 482/451, agrees on 411, reproduces all 334 claimed  margin over the claim: 77 decimals
  ok    B': ranges 40-322 and 323-486 are disjoint  no row in both
  ok    B'  40-322 | 323-486 (283+164 nodes) pins 477/455, agrees on 423, reproduces all 334 claimed  margin over the claim: 89 decimals
  ok    C': ranges 80-336 and 337-486 are disjoint  no row in both
  ok    C'  80-336 | 337-486 (257+150 nodes) pins 474/460, agrees on 408, reproduces all 334 claimed  margin over the claim: 74 decimals
  ok    every one of the six determinations reaches past the claim  the weakest, C, agrees on 339 against a claim of 334
  ok    and no two of the six disagree anywhere inside the shorter of their licences

3. condition (b): the first 50 decimals against the published value
  ok    the published comparator has 50 decimals  found 50
  ok    our first 50 decimals match the published value
  ok    D is strictly greater than the published count  334 against 50

4. condition (c), strict: all THREE witnesses, not one
  ok    A' raises both blocks' largest n by at least 20%  260->312 (+20.0%) and 405->486 (+20.0%)
  ok    A' agrees on 411 decimals and reproduces all 334 claimed  77 decimals to spare
  ok    B' raises both blocks' largest n by at least 20%  268->322 (+20.1%) and 405->486 (+20.0%)
  ok    B' agrees on 423 decimals and reproduces all 334 claimed  89 decimals to spare
  ok    C' raises both blocks' largest n by at least 20%  280->336 (+20.0%) and 405->486 (+20.0%)
  ok    C' agrees on 408 decimals and reproduces all 334 claimed  74 decimals to spare
  ok    all three witnesses are testable with the certified rows in hand  1.2 x 405 = 486 and the ladder reaches 486

5. the pre-registered claim rule, re-applied to the six determinations
   D = min(agreement over A, B, C, A', B', C') - (1 + M)
     A   agrees on 342
     B   agrees on 351
     C   agrees on 339
     A'  agrees on 411
     B'  agrees on 423
     C'  agrees on 408
  ok    the minimum over all six is C at 339 decimals
  ok    the claim is that minimum less the margin of 5  339 - 5 = 334
  ok    the weakest witness alone reaches past the claim  the weakest witness agrees on 408 against a claim of 334
  ok    for the record: claim pairs' minimum 339, witnesses' minimum 408  the witnesses reach FURTHER than the claim pairs, which is the reverse of dps 450

6. which constraint actually binds, measured rather than assumed
  ok    A   pins 500/475 but agrees on only 342: the two blocks disagree at decimal 343  so this determination is limited by truncation, not precision
  ok    B   pins 496/477 but agrees on only 351: the two blocks disagree at decimal 352  so this determination is limited by truncation, not precision
  ok    C   pins 494/482 but agrees on only 339: the two blocks disagree at decimal 340  so this determination is limited by truncation, not precision
  ok    A'  pins 482/451 but agrees on only 411: the two blocks disagree at decimal 412  so this determination is limited by truncation, not precision
  ok    B'  pins 477/455 but agrees on only 423: the two blocks disagree at decimal 424  so this determination is limited by truncation, not precision
  ok    C'  pins 474/460 but agrees on only 408: the two blocks disagree at decimal 409  so this determination is limited by truncation, not precision
  ok    no determination is precision-limited any more  0 of 6 have agreement equal to min(pins)

7. the margin, re-derived against this claim's own interest
  ok    180-234 | 315-360 licenses 163 and contradicts the claim  first disagreement at decimal 163
  ok    190-270 | 291-360 licenses 221 and contradicts the claim  first disagreement at decimal 221
  ok    140-247 | 298-380 licenses 254 and contradicts the claim  first disagreement at decimal 254
  ok    170-280 | 311-400 licenses 274 and contradicts the claim  first disagreement at decimal 273
  ok    100-234 | 265-360 licenses 275 and contradicts the claim  first disagreement at decimal 275
  ok    60-228 | 279-380 licenses 291 and contradicts the claim  first disagreement at decimal 291
  ok    at least one measured overclaim exists, so the margin is not decoration  the largest among these is 2, at 170-280 | 311-400 (licenses 274, wrong at 273)
  ok    the margin exceeds every overclaim measured here  margin 5 against a worst measured overclaim of 2

8. the six designs that contradict this claim, each put through condition (c)
   A rival REVERTS if, with both blocks' largest n raised by 20%, it agrees with every
   claimed decimal it licenses. This checker FAILS if any rival survives.
  ok    180-234 | 315-360 stepped to 180-281 | 378-432 licenses 195 and agrees with every claimed decimal it licenses: REVERTS
  ok    190-270 | 291-360 stepped to 190-324 | 350-432 licenses 264 and agrees with every claimed decimal it licenses: REVERTS
  ok    140-247 | 298-380 stepped to 140-297 | 358-456 licenses 303 and agrees with every claimed decimal it licenses: REVERTS
  ok    170-280 | 311-400 stepped to 170-336 | 374-480 licenses 325 and agrees with every claimed decimal it licenses: REVERTS
  ok    100-234 | 265-360 stepped to 100-281 | 318-432 licenses 328 and agrees with every claimed decimal it licenses: REVERTS
  ok    60-228 | 279-380 stepped to 60-274 | 335-456 licenses 349 and agrees with every claimed decimal it licenses: REVERTS
  ok    no contradicting design survives condition (c)  6 revert, 0 survive, 0 untestable
  ok    and none of them is untestable for want of certified rows  the 274-decimal claim had five of eleven untestable; here it is 0 of 6

9. the limits of this claim, demonstrated rather than asserted
  ok    phase 2, the exact-integer re-check, was NOT run: exact_recheck is null on every row  0 of 486 rows carry a second independent re-proof
  ok    section 1 is a sample, not a proof over the ladder  13 rows interval-checked here out of 486
  ok    M is not bounded from above by anything in this package  every enumeration here is bounded, and a bounded search gives only a lower bound on M
  ok    the method has a ceiling that more precision cannot raise  the claim pairs disagree from about decimal 340, while their blocks pin up to 500

note: Section 1 is a SAMPLE: 13 rows interval-checked here out of 486 in the ladder. It is not a proof that all 486 rows hold. The certifier that produced all of them is in how-we-built-it/, and panel/reproduce.md records what a reviewer ran.
note: Section 1 is rigorous but not exact: every bound is rounded outward, so a pass is sound, and a bound that cannot be resolved at 900 digits is reported as not certified rather than passed. 900 digits is not a round number chosen for comfort - at 800 the largest sample row's lower bound cannot be certified.
note: Section 1 did not interval-check n = 260, 268, 280, 312, 322, 336. That is this checker's time budget (check_run.py allows 900 s and runs it twice; those rows cost about n^2 each), not a statement that they are less certain. They ship in full so they can be checked independently.
note: The model-truncation ceiling is measured here for the first time on this target. Before this run it was known only to lie above 332. The claim pairs' two blocks disagree at decimals 343, 352, 340, so the ceiling on f(n) = beta + sum_k c_k n^-2k with these blocks is about 339 decimals. Raising dps further will not move it; only more terms in the model would.
note: The margin of 5 is the fallback fixed in PREREG_precision_2026-12-05.md section 5 BEFORE any of this data existed, for the case where M is not established from above. It was not established: a bounded enumeration that finds no overclaim gives no upper bound on M. 2066 adjacent pairs at cap 486 produced no overclaim at all, and the worst overclaim anywhere in the 12,070-design search is 2. The margin is therefore 5 where 3 would have sufficed against everything measured, and it rests on a figure fixed in advance rather than on that measurement.
note: The test applied in section 8 is PERSISTENCE, the stronger of the two readings: a stepped design must agree with EVERY claimed decimal it licenses, not merely stop reproducing its own original contradicting digit. A design that stopped contradicting at decimal 291 but started at decimal 180 would be recorded as surviving. None does.
note: 142 of the 486 rows (n = 345..486) cannot ship a full certificate at all: at this precision each exceeds the kit's 1 MB per-file limit. That covers the whole upper block of every claim pair and every witness. Those rows ship as bounds only, and object/CERTIFICATES.md records the full set's name, size and sha256 together with a public archive URL.
note: Nothing in this package proves beta's digits. It shows that six determinations built from disjoint blocks of certified brackets agree on at least 339 decimals, that 6 designs found to contradict them all revert when their degrees are raised by 20%, and that the first 50 agree with the published value. A reader who wants to break the claim should look for a design that contradicts it and does NOT revert.

checks failed: 0
PASS
```

## 2. The tamper run: FAIL, on 19 independent checks

**What was changed.** One character of `object/beta_decimals_334.txt` - decimal 101 of the value,
`8` to `7`. A single digit, a hundred places into a 334-digit string: the kind of corruption no
reader would catch by eye and no round-number check would notice.

**What caught it.** Not one check but nineteen, in five independent places:

- **section 0**, the manifest: `22 files checked, 1 differ`;
- **section 2**, all six determinations: each reports that it no longer reproduces the claimed
  decimals;
- **section 4**, all three condition (c) witnesses, the same;
- **section 7**, the margin check, which now sees a worst overclaim of 191 instead of 2;
- **section 8**, the six contradicting designs: every one of them now **survives** condition (c),
  each `STILL CONTRADICTS at decimal 101` - the checker locating the altered digit exactly.

That last one is the result worth reading twice. The rival-design test was built to fail the
package if any contradicting design survives its +20% step. With the object corrupted, all six
survive and all six point at decimal 101. The test was not written to find tampering, and it
found it anyway, and said where.

The file was restored from a copy taken before the edit, and `object/beta_decimals_334.txt` was
confirmed back to sha256
`e4eee1b99d5168d12d91a92d77d6cc2f12a3640ae543ba6048e759146f130d82`, with all 55 files in
`SHA256SUMS` re-verified afterwards: 0 differ.

```
0. object integrity against SHA256SUMS
        differs: object/beta_decimals_334.txt
  FAIL  every object/ file matches its recorded sha256  22 files checked, 1 differ

1. de la Vallee Poussin brackets of the sample certificates, from the definition
   shipped: 19 rows, n = 1, 2, 35, 44, 72, 73, 77, 85, 99, 118, 120, 128, 260, 268, 280, 312, 322, 336, 344
   checked here: 13 (every n <= 128, plus the largest shipped row n = 344)
   NOT checked here, for the time budget stated in the docstring: n = 260, 268, 280, 312, 322, 336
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
  ok    n=344  both bounds certified from the definition
  ok    checked sample rows certified  13 of 13

2. the claimed decimals, re-derived in exact rational arithmetic
  ok    bounds file holds 486 rows  n=1..486
  ok    the bounds file has no gaps
  ok    every row carries verdict PASS and clears_1e-60  486 rows
  ok    every row was solved at the same working precision  dps 600
  ok    the claimed value carries 334 decimals  found 334
  ok    D >= 60 as the criterion requires  D = 334
  ok    pair A's split point is the pre-registered rescaling of 214  round(214 * 405/333) = 260
  ok    pair B's split point is the pre-registered rescaling of 220  round(220 * 405/333) = 268
  ok    pair C's split point is the pre-registered rescaling of 230  round(230 * 405/333) = 280
  ok    witness A' is pair A with both blocks' largest n raised by 20%  260->312 and 405->486
  ok    witness B' is pair B with both blocks' largest n raised by 20%  268->322 and 405->486
  ok    witness C' is pair C with both blocks' largest n raised by 20%  280->336 and 405->486
  ok    A: ranges 10-260 and 261-405 are disjoint  no row in both
  FAIL  A   10-260 | 261-405 (251+145 nodes) pins 500/475, agrees on 342, reproduces all 334 claimed  margin over the claim: 8 decimals
  ok    B: ranges 40-268 and 269-405 are disjoint  no row in both
  FAIL  B   40-268 | 269-405 (229+137 nodes) pins 496/477, agrees on 351, reproduces all 334 claimed  margin over the claim: 17 decimals
  ok    C: ranges 80-280 and 281-405 are disjoint  no row in both
  FAIL  C   80-280 | 281-405 (201+125 nodes) pins 494/482, agrees on 339, reproduces all 334 claimed  margin over the claim: 5 decimals
  ok    A': ranges 10-312 and 313-486 are disjoint  no row in both
  FAIL  A'  10-312 | 313-486 (303+174 nodes) pins 482/451, agrees on 411, reproduces all 334 claimed  margin over the claim: 77 decimals
  ok    B': ranges 40-322 and 323-486 are disjoint  no row in both
  FAIL  B'  40-322 | 323-486 (283+164 nodes) pins 477/455, agrees on 423, reproduces all 334 claimed  margin over the claim: 89 decimals
  ok    C': ranges 80-336 and 337-486 are disjoint  no row in both
  FAIL  C'  80-336 | 337-486 (257+150 nodes) pins 474/460, agrees on 408, reproduces all 334 claimed  margin over the claim: 74 decimals
  ok    every one of the six determinations reaches past the claim  the weakest, C, agrees on 339 against a claim of 334
  ok    and no two of the six disagree anywhere inside the shorter of their licences

3. condition (b): the first 50 decimals against the published value
  ok    the published comparator has 50 decimals  found 50
  ok    our first 50 decimals match the published value
  ok    D is strictly greater than the published count  334 against 50

4. condition (c), strict: all THREE witnesses, not one
  ok    A' raises both blocks' largest n by at least 20%  260->312 (+20.0%) and 405->486 (+20.0%)
  FAIL  A' agrees on 411 decimals and reproduces all 334 claimed  77 decimals to spare
  ok    B' raises both blocks' largest n by at least 20%  268->322 (+20.1%) and 405->486 (+20.0%)
  FAIL  B' agrees on 423 decimals and reproduces all 334 claimed  89 decimals to spare
  ok    C' raises both blocks' largest n by at least 20%  280->336 (+20.0%) and 405->486 (+20.0%)
  FAIL  C' agrees on 408 decimals and reproduces all 334 claimed  74 decimals to spare
  ok    all three witnesses are testable with the certified rows in hand  1.2 x 405 = 486 and the ladder reaches 486

5. the pre-registered claim rule, re-applied to the six determinations
   D = min(agreement over A, B, C, A', B', C') - (1 + M)
     A   agrees on 342
     B   agrees on 351
     C   agrees on 339
     A'  agrees on 411
     B'  agrees on 423
     C'  agrees on 408
  ok    the minimum over all six is C at 339 decimals
  ok    the claim is that minimum less the margin of 5  339 - 5 = 334
  ok    the weakest witness alone reaches past the claim  the weakest witness agrees on 408 against a claim of 334
  ok    for the record: claim pairs' minimum 339, witnesses' minimum 408  the witnesses reach FURTHER than the claim pairs, which is the reverse of dps 450

6. which constraint actually binds, measured rather than assumed
  ok    A   pins 500/475 but agrees on only 342: the two blocks disagree at decimal 343  so this determination is limited by truncation, not precision
  ok    B   pins 496/477 but agrees on only 351: the two blocks disagree at decimal 352  so this determination is limited by truncation, not precision
  ok    C   pins 494/482 but agrees on only 339: the two blocks disagree at decimal 340  so this determination is limited by truncation, not precision
  ok    A'  pins 482/451 but agrees on only 411: the two blocks disagree at decimal 412  so this determination is limited by truncation, not precision
  ok    B'  pins 477/455 but agrees on only 423: the two blocks disagree at decimal 424  so this determination is limited by truncation, not precision
  ok    C'  pins 474/460 but agrees on only 408: the two blocks disagree at decimal 409  so this determination is limited by truncation, not precision
  ok    no determination is precision-limited any more  0 of 6 have agreement equal to min(pins)

7. the margin, re-derived against this claim's own interest
  ok    180-234 | 315-360 licenses 163 and contradicts the claim  first disagreement at decimal 101
  ok    190-270 | 291-360 licenses 221 and contradicts the claim  first disagreement at decimal 101
  ok    140-247 | 298-380 licenses 254 and contradicts the claim  first disagreement at decimal 101
  ok    170-280 | 311-400 licenses 274 and contradicts the claim  first disagreement at decimal 101
  ok    100-234 | 265-360 licenses 275 and contradicts the claim  first disagreement at decimal 101
  ok    60-228 | 279-380 licenses 291 and contradicts the claim  first disagreement at decimal 101
  ok    at least one measured overclaim exists, so the margin is not decoration  the largest among these is 191, at 60-228 | 279-380 (licenses 291, wrong at 101)
  FAIL  the margin exceeds every overclaim measured here  margin 5 against a worst measured overclaim of 191

8. the six designs that contradict this claim, each put through condition (c)
   A rival REVERTS if, with both blocks' largest n raised by 20%, it agrees with every
   claimed decimal it licenses. This checker FAILS if any rival survives.
  FAIL  180-234 | 315-360 stepped to 180-281 | 378-432 licenses 195 and STILL CONTRADICTS at decimal 101: SURVIVES
  FAIL  190-270 | 291-360 stepped to 190-324 | 350-432 licenses 264 and STILL CONTRADICTS at decimal 101: SURVIVES
  FAIL  140-247 | 298-380 stepped to 140-297 | 358-456 licenses 303 and STILL CONTRADICTS at decimal 101: SURVIVES
  FAIL  170-280 | 311-400 stepped to 170-336 | 374-480 licenses 325 and STILL CONTRADICTS at decimal 101: SURVIVES
  FAIL  100-234 | 265-360 stepped to 100-281 | 318-432 licenses 328 and STILL CONTRADICTS at decimal 101: SURVIVES
  FAIL  60-228 | 279-380 stepped to 60-274 | 335-456 licenses 349 and STILL CONTRADICTS at decimal 101: SURVIVES
  FAIL  no contradicting design survives condition (c)  0 revert, 6 survive, 0 untestable
  ok    and none of them is untestable for want of certified rows  the 274-decimal claim had five of eleven untestable; here it is 0 of 6

9. the limits of this claim, demonstrated rather than asserted
  ok    phase 2, the exact-integer re-check, was NOT run: exact_recheck is null on every row  0 of 486 rows carry a second independent re-proof
  ok    section 1 is a sample, not a proof over the ladder  13 rows interval-checked here out of 486
  FAIL  M is not bounded from above by anything in this package  every enumeration here is bounded, and a bounded search gives only a lower bound on M
  ok    the method has a ceiling that more precision cannot raise  the claim pairs disagree from about decimal 340, while their blocks pin up to 500

note: Section 1 is a SAMPLE: 13 rows interval-checked here out of 486 in the ladder. It is not a proof that all 486 rows hold. The certifier that produced all of them is in how-we-built-it/, and panel/reproduce.md records what a reviewer ran.
note: Section 1 is rigorous but not exact: every bound is rounded outward, so a pass is sound, and a bound that cannot be resolved at 900 digits is reported as not certified rather than passed. 900 digits is not a round number chosen for comfort - at 800 the largest sample row's lower bound cannot be certified.
note: Section 1 did not interval-check n = 260, 268, 280, 312, 322, 336. That is this checker's time budget (check_run.py allows 900 s and runs it twice; those rows cost about n^2 each), not a statement that they are less certain. They ship in full so they can be checked independently.
note: The model-truncation ceiling is measured here for the first time on this target. Before this run it was known only to lie above 332. The claim pairs' two blocks disagree at decimals 343, 352, 340, so the ceiling on f(n) = beta + sum_k c_k n^-2k with these blocks is about 339 decimals. Raising dps further will not move it; only more terms in the model would.
note: The margin of 5 is the fallback fixed in PREREG_precision_2026-12-05.md section 5 BEFORE any of this data existed, for the case where M is not established from above. It was not established: a bounded enumeration that finds no overclaim gives no upper bound on M. 2066 adjacent pairs at cap 486 produced no overclaim at all, and the worst overclaim anywhere in the 12,070-design search is 191. The margin is therefore 5 where 192 would have sufficed against everything measured, and it rests on a figure fixed in advance rather than on that measurement.
note: The test applied in section 8 is PERSISTENCE, the stronger of the two readings: a stepped design must agree with EVERY claimed decimal it licenses, not merely stop reproducing its own original contradicting digit. A design that stopped contradicting at decimal 291 but started at decimal 180 would be recorded as surviving. None does.
note: 142 of the 486 rows (n = 345..486) cannot ship a full certificate at all: at this precision each exceeds the kit's 1 MB per-file limit. That covers the whole upper block of every claim pair and every witness. Those rows ship as bounds only, and object/CERTIFICATES.md records the full set's name, size and sha256 together with a public archive URL.
note: Nothing in this package proves beta's digits. It shows that six determinations built from disjoint blocks of certified brackets agree on at least 339 decimals, that 6 designs found to contradict them all revert when their degrees are raised by 20%, and that the first 50 agree with the published value. A reader who wants to break the claim should look for a design that contradicts it and does NOT revert.

checks failed: 19
   every object/ file matches its recorded sha256
   A   10-260 | 261-405 (251+145 nodes) pins 500/475, agrees on 342, reproduces all 334 claimed
   B   40-268 | 269-405 (229+137 nodes) pins 496/477, agrees on 351, reproduces all 334 claimed
   C   80-280 | 281-405 (201+125 nodes) pins 494/482, agrees on 339, reproduces all 334 claimed
   A'  10-312 | 313-486 (303+174 nodes) pins 482/451, agrees on 411, reproduces all 334 claimed
   B'  40-322 | 323-486 (283+164 nodes) pins 477/455, agrees on 423, reproduces all 334 claimed
   C'  80-336 | 337-486 (257+150 nodes) pins 474/460, agrees on 408, reproduces all 334 claimed
   A' agrees on 411 decimals and reproduces all 334 claimed
   B' agrees on 423 decimals and reproduces all 334 claimed
   C' agrees on 408 decimals and reproduces all 334 claimed
   the margin exceeds every overclaim measured here
   180-234 | 315-360 stepped to 180-281 | 378-432 licenses 195 and STILL CONTRADICTS at decimal 101: SURVIVES
   190-270 | 291-360 stepped to 190-324 | 350-432 licenses 264 and STILL CONTRADICTS at decimal 101: SURVIVES
   140-247 | 298-380 stepped to 140-297 | 358-456 licenses 303 and STILL CONTRADICTS at decimal 101: SURVIVES
   170-280 | 311-400 stepped to 170-336 | 374-480 licenses 325 and STILL CONTRADICTS at decimal 101: SURVIVES
   100-234 | 265-360 stepped to 100-281 | 318-432 licenses 328 and STILL CONTRADICTS at decimal 101: SURVIVES
   60-228 | 279-380 stepped to 60-274 | 335-456 licenses 349 and STILL CONTRADICTS at decimal 101: SURVIVES
   no contradicting design survives condition (c)
   M is not bounded from above by anything in this package
FAIL
```

## Why a tamper run is here at all

A checker that has only ever been seen to pass is not evidence. `PASS` tells a reader that the
program reached the end without a failing assertion; it does not tell them the assertions can
fail. The second block is the demonstration that they can - that the digits, the brackets and the
manifest are actually load-bearing in this checker, and not decoration around a `print("PASS")`.

One honest limit: this exercise corrupts the **object**. It does not demonstrate that the checker
would catch a corrupted *certificate*, a doctored `SHA256SUMS`, or a subtly wrong claim in the
prose. Section 1 does verify each sampled bracket from the definition, so a corrupted certificate
would be caught there, but that is an argument rather than a run, and it is labelled as one.
