# REPRODUCE · CA(339; 3, 37, 5)

context: fresh subagent with claim only

The explicit witness establishes CAN(3, 37, 5) ≤ 339. This review concerns mathematical reproducibility only. It makes no determination of external novelty, strict improvement over the literature, or minimality.

## Independent test

From `claim/target.md`

> A covering array CA(N;t,k,v) is an N x k array over v symbols in which every choice of t columns shows all v^t tuples in some row; CAN(t,k,v) is the least such N.

I wrote and ran `panel/reproduce.py` before opening either author program. Run `python3 panel/reproduce.py` from this folder. NumPy 2.3.5 and a separate standard Python counting loop gave identical histograms. The program accepts exactly 339 lines of 37 tokens each, with each token a single digit 0 through 4. All 339 rows are distinct. The dimensions and SHA-256 agree with `claim/parameters.json`.

- `claim/array.txt` contains 25,086 bytes. Its SHA-256 is `2c0df7519abe239845a9327d32334f66e219bf43fd5c9c4a7a9219e576cd5f51`.
- For each increasing column triple the integer x + 5y + 25z uniquely encodes the projected row by base-5 expansion. Increasing triples suffice since reordering coordinates permutes the tuple set.
- All 7,770 triples × 339 rows gave 2,634,030 projections. Across 7,770 × 125 = 971,250 required codes, the minimum multiplicity was 1, the maximum 24, and 178,501 occurred exactly once. Zero were missing. The necessary row bound 339 ≥ 125 holds.

## Construction and replay

After the independent test I checked the construction against all entries. The cubic X³ + X + 1 takes residues 1, 3, 1, 1, 4 on 0 through 4, so has no root and is irreducible. The 124 nonzero vectors give 31 projective classes of four. I selected the lexicographic minimum in each class and put the six with final coordinate zero first. I recovered inverses of these representatives by polynomial convolution, reduction using X³ = −X − 1 and exponentiation to 123 in the group of order 124. Each product with the original was one. Among columns 6 through 30 the inverse vectors orthogonal to (1, 1, 4) had exactly indices 7, 12, 25, 26.

- For the first 125 − 4 = 121 rows I checked normalized dot products, six scheduled permutations and the six copied columns.
- For the next 125 − 2 = 123 rows I inferred each symbol map from all observations of the inverse dot products. Each was a permutation with the required values at zero, at the designated vector's projection and at each specified supplemental input. The remaining images were in increasing input order. The six copies each added 1 modulo 5.
- I checked the six schedules of 68 digits, their permutation segments, and the four-position selectors for the first three schedules. In the 3 × 5 × 5 = 75 grid rows and 5 × 4 = 20 final rows I inverted the schedule permutations to recover input positions, checked the shifts or free symbols, and checked the middle symbols including every exchange of 3 and 4. The total is 121 + 123 + 75 + 20 = 339. The coverage proof uses direct counting and requires no assumption about the search that produced the schedules.

I ran `claim/rebuild339.py` twice under Python 3.9.6 with PYTHONHASHSEED values 1 and 19. Both outputs matched `claim/array.txt` byte for byte by cmp and SHA-256. The generator has fixed iteration orders, sorted completion choices and no external data or randomness. I compiled `claim/check.c` with `cc -O3 -std=c11` (Apple clang 21.0.0). It also reported 7,770 triples, 971,250 tuples, zero missing and exited 0.

## Negative control

Changing the single zero-based cell (183, 0) from 3 to 4 retained dimensions and alphabet but removed 41 required tuples. The first missing tuple was (3, 0, 0) on columns (0, 1, 2). Both checkers rejected the altered file with exit 1 and agreed on 41 omissions. Its SHA-256 was `104a459b65f5f94394c15bb8e2dcac1907affaa7d85b6f2d44f3b24aca3e9c40`. The independent script repeats the mutation in memory on each successful verification.

pass: true
