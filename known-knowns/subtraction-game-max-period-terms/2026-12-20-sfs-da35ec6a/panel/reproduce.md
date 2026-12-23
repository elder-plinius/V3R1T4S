# REPRODUCE — A389690(29)

context: fresh ephemeral Codex CLI, isolated claim copy

**NUMERICAL — Reproduced.** The maximum least eventual Sprague-Grundy period is **18,090**, attained by exactly two of the 268,435,456 subtraction sets. The independently regenerated histogram agrees with every supplied count.

## Isolation and definition

My starting context contained the review instructions and general operating constraints, with no previous guidance about this result. I opened `CLAIM.md` first. I wrote, saved, compiled and completed my independent exhaustive checker before opening the author's code. I used only the frozen claim copy and local computational tools, offline.

**KNOWN — Definition quoted from `CLAIM.md`.**

> Starting at heap zero, g(i) is the least nonnegative integer absent among g(i−d) over the legal moves d. Compare complete windows (g(i), …, g(i+28)) in increasing i. If the first duplicate is the window at j repeating the one at i, the least eventual period is j−i. Each set contributes once.

## Independent method

**PROVED-HERE.** Enumerating integers \(0\le r<2^{28}\), with bit \(d-1\) selecting move \(d\) and move 29 compulsory, gives each admissible set exactly once.

My `scratch/independent.cpp` constructs 32 consecutive heaps at a time, processing nimber values in ascending order. At layer \(k\), every unassigned heap already has legal predecessors of every value below \(k\). Scan eligible heaps left to right, assigning \(k\) wherever no predecessor has that value and excluding its move-distance successors. This assigns precisely the heaps whose mex is \(k\). The exclusion carry from the preceding block suffices because every move is at most 29. The mex cannot exceed the number of moves.

A full window determines its successor. There are at most \(30^{29}\) windows, so the trajectory eventually cycles. My checker compares successively spaced checkpoints against every subsequent window within growing search intervals. Once a checkpoint lies on the cycle and its interval spans the cycle length, its first return gives exactly the least period. A preliminary SIMD filter can reject unequal candidates, while acceptance requires all 29 bytes to agree. Extending the matching pair backwards until the preceding values differ recovers the earliest onset.

## Exhaustive results

**NUMERICAL.** The independent run completed at 13:34:46 UTC on 2026-12-20, taking 209.532 seconds. The Python supervisor verified inherited nice 10, recorded the launched process locally and checked all 1,024 consecutive ranges of 262,144 masks. Exit status was zero.

| Lower mask | Maximising moves | First equal window starts | Period |
|---:|---|---|---:|
| 98649426 | {2,5,7,9,11,15,17,22,23,24,25,27,29} | 252, 18342 | 18090 |
| 99681618 | {2,5,7,9,11,17,21,22,23,24,25,27,29} | 230, 18320 | 18090 |

A separate literal sequential mex calculation with an exact window dictionary reproduced both complete witness sequences through their first duplicate. All 31 proper positive divisors of 18,090 failed the cyclic equality test for each witness.

The output of `scratch/check.py` and `scratch/finish.py` established the following.

- Population 268435456, positive bins 2388, weighted period sum 14384505709.
- Three largest occupied periods and frequencies `(13200, 1)`, `(14640, 1)`, `(18090, 2)`.
- `scratch/regenerated.txt` equals `object/A389690_29.txt` byte for byte, including both maximisers and all 19,599 bytes.
- Object SHA-256 `da35ec6ac14ca52d971c0eb5f6176756b867f2c60df46b1d0474b147a466b8fb`.

## Supplied methods and controls

**PROVED-HERE.** `window.cpp` represents predecessor nimbers by one-hot bits, with zero-filled unavailable predecessors. The least unset bit of their union implements mex. Its doubling checkpoints accept complete window equality. `replay.cpp` schedules reachable nimbers into 32 circular slots, sufficient for moves through 29. Each slot is cleared after consumption. Every equal full window necessarily shares its suffix, and the collision chain checks complete window equality before returning. `timetables.cpp` independently implements increasing value classes with 64-position bitmaps. Equality of the anchor's value classes covers every window position and excludes additional values.

**NUMERICAL.** I reran my checker with ordered label export and `replay.cpp` over the entire domain, serially. Every raw 32-bit period agreed byte for byte. This comparison completed in 667.140 seconds. I separately reran `timetables.cpp` across the entire domain in 199.964 seconds.

All three regenerated streams matched both saved collections of 512 interval records, including local frequencies, witnesses, endpoint-bound digests and summary digests. The complete ordered-label SHA-256 was `9ac68b5c3ac8ae1d38762d5bac60a59adcafb93cd6a5649b18d762e6d725d3b3`.

Additional checks passed:

- 8,223 independent direct-recurrence controls, all 1,024 interval endpoints and all 400 frozen controls. The frozen control maximum was 468.
- All three supplied programs on every frozen control, both winners and both domain endpoints. All rejected eight malformed inputs each.
- Forced single-bucket replay collisions and unfiltered scalar window comparisons on both winners.
- Rejection of omitted, duplicated, reversed and shifted intervals, swapped labels, duplicate histogram bins and a balanced change to nonmaximum counts.
- Earlier nimber records through width 27 and both complete binary searches at width 25. The earlier gaps reproduced 3,570 and 1,036 respectively.

Evidence is preserved in `scratch/all.out`, `scratch/check.out`, `scratch/ordered.tsv`, `scratch/extra.tsv`, `scratch/history.log`, `scratch/negative.log` and `scratch/finish.out`, with the checker and supervision sources alongside them.

## Scope and limitations

I checked `window.cpp` live on four whole width-29 intervals and the stated controls, and checked its complete saved records against the independently regenerated population. I did not execute its entire width-29 traversal again. The independent checker, `replay.cpp` and `timetables.cpp` each completed exhaustive traversals.

The frozen source receipts passed their local consistency checks. Live publication status, external source contents and historical authorship independence were outside this offline review. My vote concerns reproduction of the numerical claim. I found no missing numerical object, discrepancy or nondeterministic result.

pass: true