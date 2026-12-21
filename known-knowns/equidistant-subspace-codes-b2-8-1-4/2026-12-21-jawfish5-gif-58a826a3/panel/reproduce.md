# Reproduce skeptic report: equidistant-subspace-codes-b2-8-1-4

context: fresh subagent
role: REPRODUCE
claim folder: known-knowns/equidistant-subspace-codes-b2-8-1-4/2026-12-21-jawfish5-gif-58a826a3/ (paths below are relative to it)
date: 2026-12-21 (Mountain Time)

## Mandate

kit/RUN.md Step 6: "Before reading the author's code, write your own checker from the definition (quote it). Verify every property and the claimed value from the saved files; re-derive every proof step. For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch, missing object or non-determinism."

Procedure followed: I read only README.md, RUN_IT_YOURSELF.md, object/ and the-record-we-beat/ first. I wrote and ran my own GF(2) checker from scratch, outside the claim folder, before opening how-we-built-it/ or verify-it-yourself/. Only afterwards did I run the author's checks and read the rest of the package.

## Definition (quoted)

From README.md: "B_q(n, t; k) is the largest number of k-dimensional subspaces of F_q^n whose pairwise intersections all have dimension exactly t."

Working definition used for my checker: B_2(v, 1; k) is the maximum size of a family of k-dimensional subspaces of F_2^v such that every pair of distinct members U, V satisfies dim(U cap V) = 1. Equivalently, since dim(U cap V) = dim U + dim V - dim(U + V), the stacked matrix [U; V] must have rank 2k - 1: rank 7 for k = 4, rank 9 for k = 5.

Claimed scope (README.md): "an explicit set of 57 distinct 4-dimensional subspaces of F_2^8 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(8, 1; 4) >= 57", and "an explicit set of 76 distinct 5-dimensional subspaces of F_2^10 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(10, 1; 5) >= 76". Also: "Both codes are non-sunflowers: no nonzero vector lies in every member." And: "The 57-member code is maximal (nothing can be added to it)".

## My independent checker

Pure Python 3 standard library, written from this definition. Each row of a generator matrix is packed into an integer. Rank and reduced row echelon form come from my own Gaussian elimination over GF(2). For each object it checks:
- the header (n, k, t) and that the declared size equals the number of listed matrices;
- that every entry is 0 or 1 and every matrix has the stated shape;
- that every matrix has rank k;
- that the subspaces are distinct, by comparing RREF bases;
- every unordered pair, two ways: dim(U cap V) = 2k - rank([U; V]), and the size of the explicit intersection of the two spans (enumerated, 2^k vectors each);
- the sunflower question: the intersection of the spans of all members;
- maximality of the 57-member code: it enumerates every 4-subspace of F_2^8 in RREF (one per choice of pivot columns and free entries) and tests each subspace outside the code against all 57 members.

## Results: object/best_record_57.json (main target)

- sha256: 58a826a34d5232ecd154fecc41afc519c755fd69751a09474e4395b1281f9332 (matches README.md and INDEX.csv)
- header n=8, k=4, t=1, declared size 57; listed matrices: 57
- matrices of shape 4 x 8 with binary entries: 57 of 57; rank exactly 4: 57 of 57
- distinct subspaces (by RREF): 57
- unordered pairs checked: 1596 (= 57 x 56 / 2)
- histogram of dim(U cap V) by rank([U; V]): {1: 1596}
- histogram of dim(U cap V) by explicit span intersection: {1: 1596}
- common intersection of all 57 members has 1 element, so it is {0}: non-sunflower confirmed
- my checker took about 0.01 s

Maximality (exhaustive, not a sample):
- 4-subspaces of F_2^8 enumerated: 200787, all distinct; this equals the Gaussian binomial [8 choose 4]_2 = 200787
- code members found among them: 57
- subspaces outside the code: 200730
- outside subspaces that meet all 57 members in dimension exactly 1: 0
- so the code is maximal, as claimed; about 3.0 s

## Results: object/p1_record_76.json (partial win p1)

- sha256: f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa (matches README.md)
- header n=10, k=5, t=1, declared size 76; listed matrices: 76
- matrices of shape 5 x 10 with binary entries: 76 of 76; rank exactly 5: 76 of 76
- distinct subspaces (by RREF): 76
- unordered pairs checked: 2850 (= 76 x 75 / 2)
- histogram of dim(U cap V) by rank([U; V]): {1: 2850}
- histogram of dim(U cap V) by explicit span intersection: {1: 2850}
- common intersection of all 76 members has 1 element, so it is {0}: non-sunflower confirmed
- my checker took about 0.03 s
- maximality of the p1 code is not claimed, so I did not check it

## Claimed values against the record

- 57 > 40 (Kurz, arXiv:2112.11766v3, Section 12, as quoted in the-record-we-beat/TABLE_SNAPSHOT.md: "so that B_2(8, 1; 4) >= 40"), and 57 >= 41 as the main criterion asks.
- 76 > 64 (same section: "B_2(10, 1; 5) >= 64"), and 76 >= 65 as p1 asks.
- No exact value and no upper bound is claimed, which fits: maximality does not rule out a larger code elsewhere.

## Descriptive claims in README.md (checked separately)

- "invariant under a cyclic group of order 7 acting on F_2^8 = F_(2^3) + (F_(2^3))* + F_2^2 by the dual pair of primitive cubics x^3 + x + 1 and x^3 + x^2 + 1; it splits as 1 + 7 + 7 x 7 orbits." I built the companion maps of both cubics (each of order 7) and searched every placement of the three blocks on the 8 coordinates. I found a linear map of order 7, built from x^3 + x + 1 on one 3-block and x^3 + x^2 + 1 on the other with the identity on F_2^2, that preserves the 57-member code. Under it the code splits into orbits of sizes [1, 7, 7, 7, 7, 7, 7, 7, 7], that is 1 + 8 x 7 = 1 + 7 + 7 x 7. Confirmed.
- p1 "splits as 1 + 15 + 60". With the companion maps of x^4 + x + 1 and x^4 + x^3 + 1 (each of order 15), I found an order-15 linear map on F_2^10 that preserves the 76-member code. Under it the orbits have sizes [1, 15, 15, 15, 15, 15], that is 1 + 15 + 60. Confirmed. I did not separately reconstruct the larger group C_15 : C_4.

## Negative controls (my own corrupted copies, made outside the claim folder)

- main, codeword 1 replaced by another basis of codeword 0: REJECTED (distinct 56; one pair with dim 4)
- main, one bit flipped (codeword 10): REJECTED (pair dims {0: 16, 1: 1572, 2: 8})
- main, one codeword dropped (56 left): REJECTED (count 56 != 57)
- main, one row zeroed: REJECTED (1 matrix of rank < 4)
- main, entry set to 2: REJECTED (non-binary entry)
- p1, duplicate subspace under a swapped basis: REJECTED (distinct 75; one pair with dim 5)
- p1, one bit flipped (codeword 40): REJECTED (pair dims {0: 15, 1: 2827, 2: 8})
- p1, one codeword dropped (75 left): REJECTED (count 75 != 76)

## Determinism

I ran my checker twice. The counts, histograms and verdicts were identical; only the recorded seconds differed. With the timing fields removed, both outputs have sha256 083ef162f7ac900dfb16a4780146de917865d6aeafadc98cc342d798d2dbfe15.

## Author's checks (run after my own checker)

From the claim folder, sh verify-it-yourself/run_checks.sh, exit code 0, about 10 s:
```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. verify_code.py
PASS: 57 distinct 4-subspaces in F_2^8, all 1596 pairs have dim(U∩V)=1
PASS: 76 distinct 5-subspaces in F_2^10, all 2850 pairs have dim(U∩V)=1
PASS: 40 distinct 4-subspaces in F_2^8, all 780 pairs have dim(U∩V)=1
PASS: 32 distinct 4-subspaces in F_2^8, all 496 pairs have dim(U∩V)=1
== 3. independent_check.py
INDEPENDENT PASS [object/best_record_57.json]: n=8, k=4, t=1, M=57, pairs=1596, non-sunflower=True, sha256=58a826a34d5232ecd154fecc41afc519c755fd69751a09474e4395b1281f9332
INDEPENDENT PASS [object/p1_record_76.json]: n=10, k=5, t=1, M=76, pairs=2850, non-sunflower=True, sha256=f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa
INDEPENDENT PASS [how-we-built-it/controls/best_code_40.json]: n=8, k=4, t=1, M=40, pairs=780, non-sunflower=True, sha256=4312450cad7764c76fc1a31718dd32b6937cf9ef7a2133d8217cee4b21630b69
INDEPENDENT PASS [how-we-built-it/controls/kurz_lifted_32.json]: n=8, k=4, t=1, M=32, pairs=496, non-sunflower=True, sha256=b7d60b5e4f6cf8308ee40384610e98ed4532dac1c2a5da46f6c95cfc911b5b46
INDEPENDENT CHECK PASS
== 4. maximality of the 57-member code
enumerated 4-subspaces of F_2^8: 200787
4-subspaces outside the code compatible with all 57 members: 0
MAXIMALITY PASS
== 5. negative controls (corrupted copies must be rejected)
negative controls: corrupted copies rejected by both checkers
== 6. rebuild the search programs and reproduce both objects
rebuilt best_record_57.json equals object/best_record_57.json as a set of subspaces: True
rebuilt p1_record_76.json equals object/p1_record_76.json as a set of subspaces: True
PASS
```

sha256sum -c SHA256SUMS, exit code 0: all 27 listed files OK (HOW_WE_FOUND_IT.md, INDEX.csv, README.md, RUN_IT_YOURSELF.md, 11 files under how-we-built-it/code/, 2 controls, 2 objects, panel/gate.md, the-record-we-beat/TABLE_SNAPSHOT.md, 5 files under verify-it-yourself/).

My own checker on the two positive controls: how-we-built-it/controls/best_code_40.json (sha256 4312450c...30b69) has 40 distinct 4-subspaces and all 780 pairs meet in dimension 1; how-we-built-it/controls/kurz_lifted_32.json (sha256 b7d60b5e...5b46) has 32 distinct 4-subspaces and all 496 pairs meet in dimension 1. Both pass.

git status showed no changes in the claim folder after the author's checks ran.

## Discrepancies

None. Every count from my checker matches the claim, and the author's checks agree with mine.

## Verdict

The saved objects are exactly what is claimed: 57 distinct 4-subspaces of F_2^8 with all 1596 pairs meeting in dimension exactly 1, maximal, non-sunflower; and 76 distinct 5-subspaces of F_2^10 with all 2850 pairs meeting in dimension exactly 1, non-sunflower. So B_2(8, 1; 4) >= 57 and B_2(10, 1; 5) >= 76 are reproduced. This report covers reproduction only; novelty and criterion are for the other two skeptics.

pass: true
