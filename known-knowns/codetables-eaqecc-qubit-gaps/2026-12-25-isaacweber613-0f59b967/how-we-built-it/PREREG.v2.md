# Pre-registration v2 (pivot after v1 object was found superseded in the literature)

frozen_utc: 2026-12-23T15:47:30Z
target_id: codetables-eaqecc-qubit-gaps
supersedes_plan_in: PREREG.md (unchanged; its planned cell and threshold are kept for the record)
null_test: not needed because this is an explicit stabilizer object checked by a deterministic exact checker against the live table value

## Why v2

PREREG.md planned cell (26,10,16) with threshold d >= 9. Search found [[26,10,9;16]]_2. The NOVELTY skeptic then found arXiv:2607.02170 (Table IV row 49, SI TSV `SI-EAQECCs_Table_IV_binary.tsv`) publishes [[26,10,10;16]]_2, reconstructed and verified here as d = 10, which strictly beats d = 9. So that object is not a record and is not claimed.

This v2 is written AFTER the d = 10 hit for the new cell was already seen (as the run's search for a salvage cell ran before v2 was written; the kit permits a new timestamped prereg with this stated). It is frozen before building the new claim/ package and before the new three-skeptic panel.

## Criterion (verbatim, same as v1; from repo/bank/targets.json id codetables-eaqecc-qubit-gaps)

Success means, for a cell with c >= 1, an explicit stabilizer matrix S over GF(2) in symplectic form, with n-k+c rows and 2n columns (the standard EA representation), such that an independent script verifies (1) GF(2)-rank of S is n-k+c, (2) the symplectic Gram matrix S Omega S^T has GF(2)-rank exactly 2c (so exactly c ebits are needed), and (3) the EA minimum distance d, defined as in the table (minimum symplectic weight of a vector in the symplectic dual of rowspace(S) that is not in rowspace(S) ∩ its symplectic dual), is computed EXACTLY by full enumeration; and d is STRICTLY GREATER (direction: max) than d_lower for (n,k,c) in http://www.codetables.de/EAQECC/qubit.php re-fetched live immediately before claiming, with d <= d_upper.

## What will be judged (v2)

One cell only: (n,k,c) = (27,9,16), live d_lower = 9, live d_upper = 18 (page fetched 2026-12-23T15:28:29Z, sha256 c84dea1ab3b3657e268462019569f0bf6b3cb15872ae0675d47ae9ae62536e6a; cell text [[27,9,9-18;16]]2).

Object: a 10 x 27 generator matrix G over GF(4) with Hermitian hull dimension 1; S = phi(C0^perp_H) is 34 x 54 over GF(2). Exact checks required: rank(S) = 34 = n-k+c; rank(S Omega S^T) = 32 = 2c, so c = 16; symplectic dual dimension 20 with isotropic part dimension 2 (4 vectors); full enumeration of all 2^20 vectors of the symplectic dual, excluding the 4 isotropic vectors, gives minimum symplectic weight d = 10 (never sampling). Threshold: d >= 10 and d <= 18. Cross-check: full enumeration of all 4^10 classical codewords gives d(C0) = 10, 9 minimum-weight words, agreeing.

Novelty screen to redo: live table cell, arXiv:2607.02170 Table IV row 59 ([[27,9,9;16]]_2, d=9) and other rows, arXiv:2609.31300, arXiv:2601.20600, TROPHY_CASE.md, known-knowns/codetables-eaqecc-qubit-gaps, and open and closed pull requests. A tie or a published equal/better value fails.

Method used (frozen description): random systematic [27,10]_4 codes G = [I_10 | A], keep those with Hermitian hull rank 1, evaluate d exactly by Gray-code enumeration of all 4^10 = 1,048,576 codewords with early abort below 10 (and, for the final object, exact enumeration of S^perp \ isotropic). A second method (direct symplectic subspace search) is not required for this cell; the v1 run's direct symplectic random search corroborated the v1 cell only.
