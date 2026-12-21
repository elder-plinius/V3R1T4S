# CRITERION skeptic: equidistant-subspace-codes-b2-8-1-4

context: fresh subagent

## Bank target (verbatim, bank/targets.json in the local V3R1T4S clone at f74d96a)

- success_criterion: "An explicit set of M >= 41 four-dimensional subspaces of F_2^8 (each a 4x8 binary generator matrix of rank 4) such that every pair intersects in a subspace of dimension exactly 1, with M STRICTLY GREATER (direction: max) than 40, the value in arXiv 2112.11766 Section 9.1 (and greater than any newer published value)."
- p1: "An explicit set of at least 65 five-dimensional subspaces of F_2^10 pairwise intersecting in exactly a 1-dimensional subspace, beating the B_2(10,1;5) >= 64 noted in arXiv 2112.11766."
- p2: an upper-bound certificate B_2(8,1;4) <= U < 210. Not claimed by this package.
- disclosure: open. verification_method: dim(U cap W) = 8 - rank([U;W]) over F_2 equals 1 for every pair; all matrices rank 4; subspaces distinct by RREF.

## Definition check

Kurz, arXiv:2112.11766, HTML, fetched 2026-12-21T15:24:17Z: the abs page lists v3 (20 Dec 2025) as the latest version. Section 12 "Equidistant subspace codes" defines: "By B_q(n,t;k) we denote the maximum number of k-spaces in PG(n-1,q) such that the intersection of each pair of different k-spaces has dimension exactly t." The k-spaces of PG(n-1,2) are the k-dimensional subspaces of F_2^n, so this is the same object as the bank's "k-subspaces of F_q^n whose pairwise intersections all have dimension exactly t" and as README.md's definition. Kurz writes the ambient length as n, and once as v ("B_q(v,t;k)"); these are the same parameter. The definition matches in substance; the wording differs only in notation.
Section numbering: the bank says "Section 9.1". In v3 the equidistant section is numbered 12, while its internal labels still read "Exercise 9.1", "Theorem 9.2", so 9.1 is the older scheme. The package correctly cites Section 12. The same section gives "so that B_2(8,1;4) >= 40" and "the resulting lower bounds B_2(8,1;4) >= 32 and B_2(10,1;5) >= 64".

## Literal check of the main object (own checker, written for this review)

object/best_record_57.json: header n=8, k=4, t=1, size=57; 57 matrices, each 4 x 8 with entries in {0,1}; every matrix has rank 4 over F_2; 57 distinct subspaces by RREF; over all C(57,2) = 1596 pairs, dim(U cap V) = rank U + rank V - rank(U+V) is exactly 1 (pair-dimension histogram {1: 1596}). sha256 58a826a34d5232ecd154fecc41afc519c755fd69751a09474e4395b1281f9332 matches README.md and INDEX.csv.
So M = 57 >= 41 and 57 > 40: the full success criterion is met literally (the "newer published value" clause is for the NOVELTY skeptic; at my fetch, arXiv:2112.11766 was still at v3).

## Literal check of the p1 object

object/p1_record_76.json: header n=10, k=5, t=1, size=76; 76 matrices, each 5 x 10 binary, all rank 5, 76 distinct by RREF; all 2850 pairs have dim(U cap V) = 1. sha256 f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa matches README.md. So 76 >= 65 and 76 > 64: p1 is met literally, as a separate object and a separate table cell.
Controls: how-we-built-it/controls/best_code_40.json (40 members) and kurz_lifted_32.json (32 members) are valid 1-intersecting equidistant codes, consistent with Kurz.
sh verify-it-yourself/run_checks.sh ended with PASS; SHA256SUMS 27/27 OK.

## Null models

No null test is required. This is an explicit object checked by a deterministic checker against a table value, which kit/RUN.md step 3b gives as the example of "null_test: not needed". It is not a search, key or "beats chance" claim. how-we-built-it/BUILD.md notes that no PREREG.md was frozen; that is a process gap, not a criterion failure, because the criterion is decided by the saved object.

## Hidden quantifiers and stretched definitions

- The package does not claim an exact value or an upper bound. Maximality (no 4-subspace can be added to the 57) is correctly described as not ruling out a larger code elsewhere.
- The codes being non-sunflowers (common intersection of all members is {0}, checked here) is descriptive and not needed for the criterion.
- README.md and panel/gate.md say the kit "prefers" one cell per package. That understates the rule: kit/RULES.md rule 4 says "One object or table cell per claim", and kit/SUBMIT.md says "one object or table cell per package".

## Bundling of the main target and p1

The package claims two objects in two different table cells: the main cell B_2(8, 1; 4) (object/best_record_57.json) and the p1 cell B_2(10, 1; 5) (object/p1_record_76.json). This shows in the README.md title, in INDEX.csv's cell field ("B_2(8, 1; 4) lower bound (plus p1: ...)"), and in the gate's confirmed_scope, which covers both. That is "several objects bundled as one claim", a downgrade trigger in kit/RUN.md step 7, and it conflicts with kit/RULES.md rule 4 and kit/SUBMIT.md. Earlier confirmed packages in known-knowns/ that reached a partial win claimed exactly one cell or one partial win each.
Verdict on bundling: not clean. The package should be scoped to the main win alone (the main object, with p1 not claimed in this package), or split into a separate p1 package. Since the full criterion is met, p1 adds nothing needed for a CONFIRMED_SOLUTION here, so scoping to the main win is the simplest fix. The p1 result is itself valid and could be submitted on its own.

## confirmed_scope

confirmed_scope: object/best_record_57.json is an explicit set of 57 distinct 4-dimensional subspaces of F_2^8 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(8, 1; 4) >= 57, which is strictly greater than the 40 in the bank success criterion (Kurz, arXiv:2112.11766v3, Section 12), meeting the full success criterion; this scope covers only the main cell and does not include the bundled p1 object object/p1_record_76.json.

The main object meets the full success criterion literally and genuinely. This pass applies only if the package is scoped to the main cell; as bundled, the honesty gate should downgrade it under "several objects bundled as one claim".

pass: true
