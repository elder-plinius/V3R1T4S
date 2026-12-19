context: fresh subagent
confirmed_scope: For all 33,554,432 subtraction sets with largest move 26, the maximum least eventual Sprague–Grundy period is A389690(26) = 10,400, attained by exactly two sets, and every one of the 1,316 positive period counts agrees with object/A389690_26.txt.

## Which criterion applies

I assessed the full later-term alternative in CLAIM.md. The question concerns the values themselves. A sequence of win/loss outcomes can have a smaller period, so the A389689 record exclusions do not supply this A389690 term. The two sequence choices are alternatives. For the chosen sequence I required all preceding gaps through 25 to be filled. The published-term correction in p1 does not apply.

## Independent computation

I wrote a separate enumerator and a direct witness checker. I read the supplied programs as data. My enumerator traversed all 25 optional bits in binary reflected Gray order, a bijection because one can recover the input from the high bit down. Move 26 was mandatory. For each nimber I kept a bit for each of the previous 32 heap positions carrying it, indexed modulo 32. A rotating mask selected exactly the legal predecessors. Initially all positions were absent. The first nimber with no selected position gives the mex. Distance 32 cannot be a move.

For successive positive q I compared the full 26-symbol words starting at q and 2q. Their first equality gives a return of length q on the cycle. The minimal cycle length divides q. I removed prime factors one at a time only when the corresponding shorter displacement still returned to the same full word ending at index 2q+25. Both words stay on the cycle under this reduction. A complete word determines the future, so an irreducible return is the least eventual period. Any shorter eventual symbol period would also return the word. The storage limit would abort the search on exhaustion. No case reached the limit or was skipped.

The exhaustive runs completed at niceness 10 on 2026-12-19 UTC, each with a recorded checkpoint every 1,048,576 sets.

| Largest move | PID | Completed sets | Positive bins | Maximum | Multiplicity |
| --- | --- | ---: | ---: | ---: | ---: |
| 26 | 31371 | 33,554,432 | 1,316 | 10,400 | 2 |
| 23 | 31969 | 4,194,304 | 673 | 3,570 | 1 |
| 24 | 31991 | 8,388,608 | 850 | 3,680 | 1 |
| 25 | 32065 | 16,777,216 | 1,033 | 4,104 | 1 |

Every count and the least maximizing mask matched object/A389690_26.txt and, for 23, inputs/A389690_23.txt. The earlier maxima, multiplicities, bin totals and least-witness onsets matched how-we-built-it/CALIBRATION.txt. The comparison at 24 and 25 covers those summaries. The packet supplies no earlier full tables at those two indices. No extrapolation from a smaller maximum was used.

My direct checker formed the set of reachable nimbers from legal subtractions and recorded each complete window as a lossless base-32 integer. For the listed moves {2,5,7,8,9,11,13,15,17,20,21,24,26} the first repeated word began at 79 and 10,479. For {2,3,5,8,9,13,15,17,19,20,21,23,24,25,26} it began at 308 and 10,708. These are lower masks 10048978 and 31281558. Both cyclic strings failed every proper divisor test and had no equal shorter rotation. The preceding symbols disagreed in both cases. The two independent methods also agreed on all 400 preselected cases in inputs/window.tsv and inputs/replay.tsv and 32 extra boundary, witness and neighboring cases. Of these 432 cases, 127 had a transient longer than the period.

## Exhaustiveness and independence

I inspected how-we-built-it/window.cpp and how-we-built-it/replay.cpp. One reads one-hot predecessor values from a doubled ring, advances a checkpoint in doubling blocks and compares complete windows. Its first return to a checkpoint on the cycle gives the same length as the first repeated state. The other schedules forbidden values into future slots, retains the stream and checks earlier matching suffixes by exact full-window comparisons. Its 32 slots exceed every move and every suffix collision receives an equality test. These are independently implemented searches with different state updates and cycle detectors. Both iterate every lower mask in the requested range. The contiguous range and count checks in inputs/original/aggregate.py and verify-it-yourself/check_full.py require a complete histogram. I independently reproduced the shared table. I did not execute the supplied binaries or scripts. The packet contains one common final table, so my independent run and code review do not separately authenticate the original execution logs.

## Status and limits

I verified all seven digests in the-record-we-beat/RECORD.md. In the 2026-12-19 00:39–00:41 UTC captures, inputs/A389690.html and inputs/b389690.txt both end at index 22 with 4,464. The four history pages in inputs/ span revisions 36 down to 1 without gaps, with one DATA change containing the same 22 terms. I found no 26th term in those edits. The preceding results in REPRODUCE.md and the calibration data do not subsume the new row. My publication check is limited to the supplied records at capture time. I made no independent live search or claim of priority beyond them.

A statistical null model would test a different question. The deterministic finite recurrence, exact returns and complete traversal establish the count. The 432 individual checks serve only as diagnostics.

pass: true
