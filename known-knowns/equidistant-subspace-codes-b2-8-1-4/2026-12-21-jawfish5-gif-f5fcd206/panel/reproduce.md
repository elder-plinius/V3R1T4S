# Reproduce skeptic report: equidistant-subspace-codes-b2-8-1-4, partial win p1

context: fresh subagent
role: REPRODUCE
claim folder: known-knowns/equidistant-subspace-codes-b2-8-1-4/2026-12-21-jawfish5-gif-f5fcd206/ (paths below are relative to it, or to the repository root for kit/ and bank/)
date: 2026-12-21 (Mountain Time)

## Mandate

kit/RUN.md Step 6: "Before reading the author's code, write your own checker from the definition (quote it). Verify every property and the claimed value from the saved files; re-derive every proof step. For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch, missing object or non-determinism."

Procedure followed: I first read only README.md, RUN_IT_YOURSELF.md, object/p1_record_76.json, the-record-we-beat/TABLE_SNAPSHOT.md, plus panel/gate.md (for the recorded scope) and the bank entry in bank/targets.json (for the definition). I wrote and ran my own GF(2) checker from scratch, outside the claim folder, before opening how-we-built-it/ or verify-it-yourself/. Only afterwards did I run the author's checks.

## Definition (quoted)

Bank partial win p1 (bank/targets.json): "An explicit set of at least 65 five-dimensional subspaces of F_2^10 pairwise intersecting in exactly a 1-dimensional subspace, beating the B_2(10,1;5) >= 64 noted in arXiv 2112.11766."

Bank statement: "B_q(n,t;k) is the maximum number of k-subspaces of F_q^n whose pairwise intersections all have dimension exactly t (t-intersecting equidistant codes)."

Bank verification method: "For every pair compute dim(U cap W) = 8 - rank([U;W]) over F_2 and assert it equals 1; assert all matrices have rank 4 and the subspaces are distinct (compare RREFs)." For p1 the same rule reads dim(U cap V) = 10 - rank([U; V]), so the condition is rank([U; V]) = 9.

Claimed scope (README.md): "Partial win p1: object/p1_record_76.json is an explicit set of 76 distinct 5-dimensional subspaces of F_2^10 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(10, 1; 5) >= 76, which is at least 65 and strictly greater than the standing lower bound 64 noted in Kurz, arXiv:2112.11766v3 (20 Dec 2025), Section 12. This scope covers only the p1 cell B_2(10, 1; 5)." Also: "The code is a non-sunflower: no nonzero vector lies in every member."

## My independent checker

Pure Python 3 standard library, written from the definition above; it imports none of the author's code. Each row is packed into a 10-bit integer. Rank and reduced row echelon form come from my own Gaussian elimination over GF(2). It checks:
- the header (n = 10, k = 5, t = 1) and that the declared size equals the number of listed matrices;
- that every matrix is 5 x 10 with entries that are integers 0 or 1;
- that every matrix has rank 5;
- that the subspaces are distinct, by comparing RREF bases;
- every unordered pair, two ways: dim(U cap V) = 10 - rank([U; V]), and the size of the explicit intersection of the two enumerated spans (32 vectors each), requiring both to give 1 and to agree;
- the sunflower question: the intersection of the spans of all 76 members;
- the count against 65 (p1 minimum) and 64 (standing lower bound).

## Results: object/p1_record_76.json

- sha256: f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa (matches README.md and INDEX.csv)
- header n=10, k=5, t=1, declared size 76; listed matrices: 76
- matrices of shape 5 x 10 with binary entries: 76 of 76; rank exactly 5: 76 of 76
- distinct subspaces (by RREF): 76
- unordered pairs checked: 2850 (= 76 x 75 / 2), exhaustively, not a sample
- histogram of dim(U cap V) by rank([U; V]): {1: 2850}
- histogram of dim(U cap V) by explicit span intersection: {1: 2850}
- common intersection of all 76 members has 1 element, so it is {0}: non-sunflower confirmed
- my checker printed CHECK: PASS, exit code 0

Output of my checker (run 1):
```
{"M": 76, "beats_table": true, "common_intersection_size": 1, "dimcount": {"1": 2850}, "distinct": 76, "fails": [], "ge_min": true, "ok": true, "pairs": 2850, "sha": "f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa", "sunflower": false}
CHECK: PASS
```

## Claimed value against the record

- 76 >= 65, as p1 asks, and 76 > 64, the standing lower bound. the-record-we-beat/TABLE_SNAPSHOT.md quotes Kurz, arXiv:2112.11766v3, Section 12: "the resulting lower bounds B_2(8, 1; 4) >= 32 and B_2(10, 1; 5) >= 64 have not found their way into the literature on equidistant subspace codes."
- No exact value and no upper bound is claimed.
- Whether a newer published value exists is a novelty question, for the NOVELTY skeptic; I did not re-fetch sources.

## Descriptive claims in README.md (checked separately)

- "It splits as 1 + 15 + 60: one fixed 5-space, one C_15-orbit of size 15, and one full C_15 : C_4-orbit of size 60." With the companion maps of x^4 + x + 1 and x^4 + x^3 + 1, I searched all placements of two 4-blocks and one 2-block on the 10 coordinates, with every invertible map on the 2-block. I found 2 linear maps of order 15 that preserve the 76-member code as a set of subspaces. Under one of them the orbits have sizes [1, 15, 15, 15, 15, 15], that is 1 + 15 + 60, with one fixed 5-space. Confirmed for the orbit sizes. I did not reconstruct the larger group C_15 : C_4 or the Frobenius generator. These statements are descriptive and are not needed for the lower bound.

## Negative controls (my own modified copies, made outside the claim folder)

- one bit flipped (codeword 10, row 2, column 7): REJECTED (pair dims {0: 29, 1: 2809, 2: 12})
- codeword 75 replaced by a copy of codeword 3: REJECTED (distinct 75; one pair with dim 5)
- codeword 75 replaced by codeword 3 with its rows reversed (same subspace, different matrix): REJECTED (distinct 75; one pair with dim 5)
- row 4 of codeword 5 zeroed: REJECTED (matrix 5 has rank 4; pair dims disagree or differ from 1)
- entry set to 2: REJECTED (non-binary entry)
- last codeword dropped, header size left at 76: REJECTED (header size 76 != 75 listed)
- header t changed to 2: REJECTED (header t=2 != 1)
- codeword 40 replaced by a random 5-row matrix, 5 seeded trials: REJECTED in all 5 (between 27 and 34 bad pairs each)
- positive control: rows of codeword 7 reversed (same subspace): ACCEPTED, as it should be, since the subspace is unchanged

## Determinism

I ran my checker twice on the object. The two outputs were byte-identical (cmp), both with sha256 8163f75242c6ff5ae48293754225b33e3a8f58867e59869330f398368e03b839, and both exited 0.

## Author's checks (run after my own checker)

From the claim folder, sh verify-it-yourself/run_checks.sh, exit code 0, about 4.6 s:
```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. verify_code.py
PASS: 76 distinct 5-subspaces in F_2^10, all 2850 pairs have dim(U∩V)=1
== 3. independent_check.py
INDEPENDENT PASS [object/p1_record_76.json]: n=10, k=5, t=1, M=76, pairs=2850, non-sunflower=True, sha256=f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa
INDEPENDENT CHECK PASS
== 4. negative control (a corrupted copy must be rejected)
negative control: corrupted copy rejected by both checkers
== 5. rebuild the search program and reproduce the object
rebuilt p1_record_76.json equals object/p1_record_76.json as a set of subspaces: True
PASS
```

sha256sum -c SHA256SUMS, exit code 0: all 16 listed files OK (HOW_WE_FOUND_IT.md, INDEX.csv, README.md, RUN_IT_YOURSELF.md, how-we-built-it/BUILD.md, 4 files under how-we-built-it/code/, object/p1_record_76.json, panel/gate.md, the-record-we-beat/TABLE_SNAPSHOT.md, 3 files under verify-it-yourself/).

Direct run of python3 verify-it-yourself/verify_code.py object/p1_record_76.json 10 5 1: "PASS: 76 distinct 5-subspaces in F_2^10, all 2850 pairs have dim(U∩V)=1", exit code 0.

git status showed no changes in the claim folder before or after the author's checks ran.

## Discrepancies

None. Every count from my checker matches the claim, and the author's checks agree with mine.

## Verdict

The saved object is what is claimed: 76 distinct 5-dimensional subspaces of F_2^10, each given by a binary 5 x 10 matrix of rank 5, with all 2850 pairs meeting in dimension exactly 1, and with common intersection {0}. So B_2(10, 1; 5) >= 76 is reproduced, and 76 >= 65 and 76 > 64. This report covers reproduction only; novelty and criterion are for the other two skeptics.

pass: true
