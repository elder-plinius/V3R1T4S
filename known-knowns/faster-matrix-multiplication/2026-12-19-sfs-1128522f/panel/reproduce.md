context: fresh subagent, independent reproduction from the frozen claim and saved comparison data, offline

# Integer matrix program for 2 × 6 by 6 × 7

I wrote and ran my own checker before reading the supplied implementation. My input was `object/scheme.json`, SHA-256 `1128522fada7b83b394f511a6121a696499b2773a6082893ab9e9a5059241ea8`.

## Definition

From `REPRODUCE.md` —

> The input vectors have A at 6i + j and B at 7j + k. Each of u, v and w has a separate register array. It starts with its inputs, then appends the value of each corresponding `_fresh` row in order. A term is the earlier register at `index` multiplied by its sign `value`. Sum the terms in the row. Final rows select signed registers. Multiply u[t] by v[t] for t from 0 through 64 to initialize the w array. Read C[i,k] at w[2k+i]. For each row with h terms charge h − 1, including final rows. Negation is free.

## PROVED-HERE

**Legality and cost.** The inputs have widths 12 and 42. The product stage has 65 distinct nonzero rank-one contributions. All 65 reach the outputs with nonzero coefficients. The three stages use only earlier registers, distinct operands in each binary instruction and integer signs ±1. Tracing dependencies backwards from the outputs reaches every register. Every intermediate in its own stage expands to a nonzero ternary vector. The 65, 65 and 14 final rows are all unary. This leaves exactly 54 + 101 + 106 = **261 additions**. Expanded final forms have 216, 514 and 219 nonzeros respectively, giving the declared naïve count (216 − 65) + (514 − 65) + (219 − 14) = 805.

**Identity over the integers.** I propagated coefficient maps starting from formal input variables. Each signed sum preserves the linear expansion by induction on register number. At a product I paired each left variable with each right variable and multiplied their coefficients. Every subsequent operation adds or subtracts maps on these ordered pairs, so no other monomials occur. For every i and k the map at output 2k+i was exactly the six keys (A[i,j], B[j,k]) for 0 ≤ j < 6 with coefficient one. All other coefficients vanished. This is the full standard product with no change of basis required of the caller.

A separate scalar interpreter ran every one of the 12 × 42 pairs of matrix units. Each pair must give a single output unit when the two inner indices agree, and zero otherwise. The 7,056 entries matched, with 84 ones and 6,972 zeros. Bilinearity makes these tests exhaustive for this object. I also inverted each of the 666 sign occurrences individually. Every inversion changed at least one integer coefficient.

**Saved comparison.** I repeated the algebra and counting on both matching schedules, including all final sums.

| File | U | V | W | Reduced | Naïve |
|---|---:|---:|---:|---:|---:|
| `inputs/reference262.json` | 33 + 21 | 63 + 39 | 53 + 53 | 262 | 778 |
| `inputs/reference264.json` | 32 + 23 | 68 + 35 | 52 + 54 | 264 | 704 |

The minimum is 262 and 261 is strictly smaller. The different expanded support totals rule out a mere permutation and sign relabelling of either program.

## KNOWN

The criterion in `CLAIM.md` matches `PREREG.md` verbatim. I matched the sizes and SHA-256 values of the 13 saved payloads in `the-record-we-beat/RECORD.md` and the eight applicable blob identifiers in the saved tree. The unused landing page is only described in the record. The digest in `inputs/tables/sota.json` gives rank 65. The saved tree is marked complete. Scanning all 7,428 blobs across the six dimension orders gave 19 matching paths and exactly the two rank-65 reduced ZT files above. The 257 and 215 counts use other ranks. The additions table and change log agree with 262. The saved README and reduced-known table give no lower entry. Lille and the coverage table show rank 66. Neither extra factor list supplies a reduced circuit. The sparse factor list contains coefficients of magnitude two.

## NUMERICAL and repeatability checks

My separate 400 seed-87 signed integer input pairs per circuit matched ordinary multiplication. Ten deliberate corruptions were rejected. After inspecting the supplied code, I replayed the four Python checks from `verify-it-yourself/run_checks.sh` and both reference checks twice. The preregistered checker digest matched. The supplied challenge included 19 rejections and 400 signed input pairs. Repeated runs of `how-we-built-it/build.py` with the seed and both saved orders reproduced the selected bytes exactly. Undoing the final coordinate permutations and the matched seven-axis shear recovered the seed support with 62 signs changed. I checked the exact product at both intermediate steps.

The comparison is limited to the dated saved evidence. I did not independently fetch live pages, establish global optimality or test an exhaustive search claim.

pass: true
