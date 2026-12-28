# CRITERION panel report: equidistant-subspace-codes-b2-8-1-4, partial win p1

context: fresh subagent

## Bank target, verbatim (local V3R1T4S bank at f74d96a, bank/targets.json and known-unknowns/record-tables/equidistant-subspace-codes-b2-8-1-4.md)

Full success criterion: "An explicit set of M >= 41 four-dimensional subspaces of F_2^8 (each a 4x8 binary generator matrix of rank 4) such that every pair intersects in a subspace of dimension exactly 1, with M STRICTLY GREATER (direction: max) than 40, the value in arXiv 2112.11766 Section 9.1 (and greater than any newer published value)."

Partial win p1: "An explicit set of at least 65 five-dimensional subspaces of F_2^10 pairwise intersecting in exactly a 1-dimensional subspace, beating the B_2(10,1;5) >= 64 noted in arXiv 2112.11766."

Bank definition: "B_q(n,t;k) is the maximum number of k-subspaces of F_q^n whose pairwise intersections all have dimension exactly t (t-intersecting equidistant codes)."

## Definition check against Kurz, arXiv:2112.11766v3

- The arXiv abstract page, fetched 2026-12-21, lists v3 as the latest version (20 Dec 2025).
- In the v3 PDF (fetched 2026-12-21T15:49Z, sha256 c1b04c4b74e59ab3f167672361983f03078ec579af1b7dd21b33a15dc19a383b) the equidistant material is Subsection 9.1 "Equidistant subspace codes", pp. 86-88, which is the number the bank cites. The v3 HTML table of contents numbers the same text "12 Equidistant subspace codes", which is the number the package cites. Both labels point to the same subsection.
- Definition there: "By Bq(n, t; k) we denote the maximum number of k-spaces in PG(n - 1, q) such that the intersection of each pair of different k-spaces has dimension exactly t. We also speak of t-intersecting equidistant codes of k-spaces in PG(n - 1, q)." This matches the bank definition and the package README.
- Standing bound there: "the resulting lower bounds B2(8, 1; 4) >= 32 and B2(10, 1; 5) >= 64 have not found their way into the literature on equidistant subspace codes." So the standing lower bound for the p1 cell is 64.
- Trap check (bank): "Exactly one dimension: pairs meeting trivially are not allowed." The package requires intersection dimension exactly 1 for every pair, so no pair meeting in {0} is allowed or present.

## Object check (my own computation, from object/p1_record_76.json)

- sha256 of object/p1_record_76.json: f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa, matching INDEX.csv and README.md. sha256sum -c SHA256SUMS: all 16 entries OK.
- Header: n = 10, k = 5, t = 1, size = 76; the list holds 76 matrices, each 5 x 10 with entries in {0, 1}.
- All 76 matrices have rank 5 over F_2, and all 76 are distinct as subspaces (distinct reduced row echelon forms).
- All C(76, 2) = 2850 pairs have dim(U cap W) = 10 - rank([U; W]) = 1; no pair has intersection dimension 0 or greater than 1.
- The intersection of all 76 members is {0}, so the code is a non-sunflower. This is not required by p1, but it is consistent with the README.
- sh verify-it-yourself/run_checks.sh, re-run by me: SHA256SUMS OK, both GF(2) checkers pass, the corrupted-copy negative control is rejected by both, the rebuild reproduces the same set of subspaces, last line PASS. This agrees with verify-it-yourself/RECEIPTS.md.

## Literal comparison with p1

- Explicit set: yes, the 76 generator matrices are listed in object/p1_record_76.json.
- "at least 65": 76 >= 65.
- "beating the B_2(10,1;5) >= 64": 76 > 64.
- Five-dimensional subspaces of F_2^10, pairwise intersecting in exactly a 1-dimensional subspace: confirmed above.
- The full success criterion (main cell B_2(8, 1; 4)) is not claimed by this package, so the applicable named enumerated partial win is p1, giving CONFIRMED_PARTIAL if the panel and gate agree.

## Hidden quantifiers and stretched definitions

- "Pairwise intersecting in exactly a 1-dimensional subspace" is read as every pair meeting in a subspace of dimension exactly 1, which is Kurz's definition of B_q(n, t; k). It does not require all pairs to meet in the same 1-space (that would be a sunflower), and the bank separates sunflowers from the general case, so this reading is not stretched.
- No exact value and no upper bound for B_2(10, 1; 5) is claimed (README "Not claimed").
- Whether 76 beats every newer published value is a novelty question for the NOVELTY skeptic; p1 itself only asks to beat the 64 noted in arXiv 2112.11766, and 76 does.

## Single-cell check

- INDEX.csv has a header and exactly one row: the cell "B_2(10, 1; 5) lower bound (partial win p1)", value 76, table value 64.
- object/ contains only p1_record_76.json; no main-cell witness (B_2(8, 1; 4)) is included.
- The main cell B_2(8, 1; 4) >= 57 appears only in disclaimers (README "Not claimed", panel/gate.md, the-record-we-beat/TABLE_SNAPSHOT.md) saying it was submitted separately in PR #1526, and as background in HOW_WE_FOUND_IT.md. This matches kit/RULES.md and kit/SUBMIT.md: one object or table cell per claim.
- p1 is a different cell from the main win, so it is not subsumed by PR #1526.

## Null model

No null test is required. The claim is an explicit object checked by a deterministic checker against a table value, which kit/RUN.md names as the example for "null_test: not needed". There is no statistical or "beats chance" element.

## Verdict

The object meets the enumerated partial win p1 literally: 76 >= 65 and 76 > 64, for the cell B_2(10, 1; 5) only.

confirmed_scope: Partial win p1: object/p1_record_76.json is an explicit set of 76 distinct 5-dimensional subspaces of F_2^10 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(10, 1; 5) >= 76, which is at least 65 and strictly greater than the standing lower bound 64 noted in Kurz, arXiv:2112.11766v3 (20 Dec 2025), Subsection 9.1 (numbered Section 12 in the v3 HTML), and this scope covers only the p1 cell B_2(10, 1; 5).

pass: true
