# CRITERION

context: fresh ephemeral Codex CLI, isolated claim copy

KNOWN. My starting context contained the independent assignment and general operating instructions, with no prior guidance about this result. I began with `CLAIM.md` and used only the frozen claim files and my own local checks. No external reads were made.

confirmed_scope: Among all 268435456 subtraction sets with largest move exactly 29, the maximum least eventual Sprague–Grundy period is 18090, attained precisely by {2,5,7,9,11,15,17,22,23,24,25,27,29} and {2,5,7,9,11,17,21,22,23,24,25,27,29}, with the complete 2388-bin histogram in `object/A389690_29.txt`.

## Definition and exhaustive evidence

PROVED-HERE. The 28 optional moves correspond bijectively to masks in `[0,268435456)`. After the first 29 heaps, the complete window determines its successor because every subtraction is at most 29. The first repeated window closes a cycle of distinct states. Any smaller eventual period of the symbols would also repeat the complete windows at that smaller distance, contradicting distinctness. A checkpoint method that returns the first positive return to a checkpoint likewise obtains the least period.

NUMERICAL. My independently written literal mex recurrence found the following first repeated window starts. I also checked that each repeated word has no shorter cyclic period.

| Lower mask | First start | Repeated start | Least period | Win/loss period |
|---:|---:|---:|---:|---:|
| 98649426 | 252 | 18342 | 18090 | 134 |
| 99681618 | 230 | 18320 | 18090 | 134 |

KNOWN. `REPRODUCE.md:11` documents separate implementation histories. Source inspection supports substantive independence. `window.cpp` uses one-hot predecessor windows and doubling checkpoints. `replay.cpp` schedules reachable nimbers and checks candidate occurrences by comparing all 29 symbols. `timetables.cpp` constructs value classes in 64-heap blocks. The common mask convention and comparison driver do not determine the game values.

NUMERICAL. I confirmed inherited nice value 10, recorded calculation identifiers privately, imposed time limits and saved interval progress. My serial harness `scratch/check.py` recomputed every mask with both `replay.cpp` and `timetables.cpp`, comparing their raw labels directly. I additionally reran `window.cpp` on twelve complete intervals including both maximisers. Each of the 512 regenerated intervals matched both original searches' recorded summaries, ordered-label digests, frequencies and leaders. Direct play checked every interval endpoint and all 669 local leaders.

The full calculation exited zero in 652.961492 seconds. Its terminal results were:

```text
full comparisons equal 268435456 bins 2388 peak 18090 multiplicity 2 winners [98649426, 99681618]
object da35ec6ac14ca52d971c0eb5f6176756b867f2c60df46b1d0474b147a466b8fb
labels 9ac68b5c3ac8ae1d38762d5bac60a59adcafb93cd6a5649b18d762e6d725d3b3
```

`cmp scratch/progress.txt object/A389690_29.txt` succeeded.

## Controls and falsification

NUMERICAL. All 400 distinct prescribed controls reproduced their saved onsets and periods. The strongest was index 368, period 468. Exactly 1043517 census members exceed 468. The controls belong to the census and supply no independent significance estimate or exhaustive upper bound.

NUMERICAL. Forced single-bucket collisions, portable mex and unfiltered scalar window comparisons preserved results for all controls, 1024 endpoints and 669 local leaders. Missing, duplicated and reordered intervals failed coverage checks. Swapping two unequal labels preserved frequencies but changed the interval digest. A balanced change of counts for periods 2 and 3 reproduced the recorded failed-input digest in `how-we-built-it/timing/balanced.json`. Both doubled and halved proposed witness periods were rejected.

## Literal eligibility and provenance

NUMERICAL. I exhaustively reproduced both expressly named earlier gaps, including their complete histograms.

| Term | Population | Maximum | Positive bins |
|---|---:|---:|---:|
| A389690(23) | 4194304 | 3570 | 673 |
| A389689(25) | 16777216 | 1036 | 422 |

The regenerated nimber records through width 27 matched both saved prior tables. The criterion permits *any later unpublished term once those are filled*. It does not require every intervening width to be supplied. I make no finding about width 28.

KNOWN. `the-record-we-beat/A389690.md:3–17` documents the earlier public results and the verification observation. `observations.tsv:32–37` records HTTP 200 for the entry, b-file and four history pages between 13:03:53 and 13:03:57 UTC on 2026-12-20. The recorded inspection covers revisions 36 through 1 and reports no term at 29. I accept this dated source evidence for the verification-time condition.

NUMERICAL. Reconstructing the b-file from the independently recomputed first 22 terms produced 183 bytes and SHA-256 `a0fc3d77b3ef73421b37232cc8d9071031a7eddaf9f5d6f3ce5b0c6fa418a2b8`, matching both recorded observations. The binary b-file reconstruction also matched its recorded digest.

KNOWN. The cited Flammenkamp record at width 29 concerns win/loss outcomes, as documented in `the-record-we-beat/A389690.md:21–23`. NUMERICAL. Direct play for its listed set reproduced binary onset zero and period 4896, with nimber onset 64 and period 4896. It does not subsume the claimed nimber maximum.

KNOWN. The frozen copy contains source observations and citations without the original HTML or dissertation bodies. I could not independently reinspect those bodies offline or establish subsequent publication status. The linked OEIS Python retrieval is recorded, but its execution on the witnesses is not demonstrated in the supplied receipts. That additional design requirement remains unverified. The literal full criterion requires an independent witness program, which I supplied and executed. The explicit OEIS-program requirement belongs to p1.

**Verdict.** The full later-term criterion is supported at the documented verification time. The result is specific to A389690(29). No correction under p1 is claimed.

pass: true