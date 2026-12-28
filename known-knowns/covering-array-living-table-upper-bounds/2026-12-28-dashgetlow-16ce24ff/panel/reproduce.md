# Independent reproduction of CA(343; 3, 38, 5)
context: fresh subagent

From the opening sentence of `claim/criterion.json`, field `statement`:

> A covering array CA(N;t,k,v) is an N x k array over v symbols in which every choice of t columns shows all v^t tuples in some row; CAN(t,k,v) is the least such N.

I fixed N = 343, k = 38, t = 3, v = 5 and alphabet {0,1,2,3,4} from the definition and supplied claim before inspecting the author's programs.

## Scope and method

I wrote and ran `panel/reproduce-check.c` and `panel/reproduce-run.py` from scratch before reading the supplied code. The parser requires exactly 343 lines, each with 38 single digits in range, single spaces between digits, LF at the end and no trailing bytes. The file has 26,068 bytes. Its SHA-256 matches `claim/parameters.json`.

```
16ce24ff880ee9fa22608a144b45fc0ed4f4325b95602a65e6df5ae130cb9f52
```

Each triple has exactly one ordering lo < mid < hi. For each such choice I counted every row in the bin a + 5b + 25c, where a, b, c are the three symbols in this order. Successive remainders modulo 5 after division by powers of 5 recover all three symbols, so 125 nonempty bins are equivalent to complete coverage. The checker counts empty bins and also sums the frequency histogram with and without multiplicity weights.

```
shape=343x38 alphabet=0..4 triples=8436 row_projections=2893548 defective_triples=0 missing=0
requirements=1054500 weighted=2893548
```

These totals equal C(38,3) = 8,436, multiplied by 125 for the requirements and by 343 for the row projections. The least multiplicity was 1 and the greatest 25. Exactly 186,584 requirements had one witness. The parameters satisfy the stated ranges and 343 ≥ 125.

## Controls and replay

- My checker rejected an illegal digit, a wildcard, a short row, a missing row and an extra row. Duplicating the second column into the first lost 3,600 tuples across 36 triples. Each triple containing both copies can show only 25 pairs, all present by the original coverage. The other triples remain covered. Changing just the first digit of row 125 from 3 to 4 lost 45 tuples, including (3,0,3) in columns 1–3. All these edits were in memory.
- After reading the author's code I counted sets of literal tuples independently in Python. The original had zero missing. Copying column 1 over column 38 lost 3,600 tuples on 36 triples. Deleting row 1 lost 119 tuples on 119 triples. These results agree with the supplied checker.
- Two fresh executions of `claim/rebuild.py` using different Python hash seeds produced byte-identical matches to `claim/array.txt`. Both checkers yielded identical results on the saved and regenerated files. I independently formed inverse points by brute-force multiplication modulo the first monic root-free cubic over GF(5), X³ + X + 1. All 80 coefficient entries matched the solutions Q[k] = uQ[i] + vQ[j] for i < j < k and j < 7 with u,v nonzero. I checked the 123 normalized rows, recovered all 31 bijections in the 125 inverse rows, checked the shifted copies and compared all 95 residual rows against the saved schedule. The search is identified as provenance only. No search score or search replay is needed for the finite witness.

## Reproduction commands

Run from the review directory. The two text receipts contain the full outputs and were identical on repetition.

```sh
cc -std=c11 -Wall -Wextra -pedantic -Werror -O2 panel/reproduce-check.c -o panel/reproduce-check
python3 -B panel/reproduce-run.py | cmp - panel/reproduce-results.txt
cc -std=c11 -O2 claim/coverage.c -o panel/reproduce-author
python3 -B panel/reproduce-replay.py | cmp - panel/reproduce-replay.txt
```

By the minimum in the definition, this explicit witness proves CAN(3,38,5) ≤ 343. The verdict covers numerical reproduction only. Strict improvement relative to external records is reserved for the separate novelty review.

pass: true
