# binary-sink-automata-reset-threshold-record: n = 17, exact reset threshold 99

## What

At n = 17 the explicit complete binary DFA in object_n17_rt99.json has a sink (state 11) fixed by both letters, is synchronizing, and has exact reset threshold 99, strictly above ceil(n^2/4 + 2n - 9) = 98, confirmed by two independent programs.

## Check it yourself

From this folder (needs only Python 3.8+, standard library):

```
sh verify-it-yourself/run_checks.sh
```

Expected last line: PASS (rough laptop time: under a second). It prints the sink
states, the exact reset threshold by BFS over subsets, a witness replay and the
bar. See verify-it-yourself/RECEIPTS.md for the real output.

## Compared to

| table | cell | value | URL | fetched |
|---|---|---|---|---|
| Volkov's living list of slowly synchronizing automata, item B1 | binary automata with a sink, n = 17 | published 97 (tail construction); Ananichev-Vorel formula 98 | https://arxiv.org/abs/2508.15655 | 2026-12-22T16:36:31Z |
| this claim | same cell | exact rt 99 | object/object_n17_rt99.json | 2026-12-22 |

The status page is v4 (13 Jan 2026), fetched once, HTTP 200, page sha256
f46913e8f581de23f4a243230032c45718ada646cdc5b90dfb3a5d5d0a11308e. The B1 survey
tables live in the PDF, not the abs page; the n = 17 baseline of 97 is the value
recorded in the target's bank entry (pitfalls), not a re-read of the table.

## Not claimed

- Not a solution of the headline cells: at n = 16 our best is 89 (unpanelled,
  not packaged) and at n = 28 nothing was attempted (2^28 subsets).
- Not a proof that the binary-sink maximum is n^2/4 + O(n), and not a statement
  about the maximum over all automata at n = 17: one object, one table cell.
- The margin over the published value depends on the 97 baseline above.

## Credits

- D. S. Ananichev and M. V. Volkov (and Vorel for the JALC version): the lower
  bound n^2/4 + 2n - 9 and the tail construction, https://arxiv.org/abs/1701.07954
- M. V. Volkov: the living list of open cases, https://arxiv.org/abs/2508.15655
- I. Rystsov: the general upper bound n(n-1)/2 for automata with zero
- A. N. Trahtman and others who computed the small-n values this work calibrates against
