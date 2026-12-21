# Honesty gate: equidistant-subspace-codes-b2-8-1-4, partial win p1

Three-skeptic panel: RUN, in three fresh contexts, on this standalone p1 package. Verdicts, copied as written in the panel files:
- reproduce: pass (panel/reproduce.md ends with pass: true)
- novelty: pass (panel/novelty.md ends with pass: true)
- criterion: pass (panel/criterion.md ends with pass: true), meeting the enumerated partial win p1, which gives CONFIRMED_PARTIAL.

Scope: this package covers only partial win p1, B_2(10, 1; 5) >= 76. The criterion skeptic confirmed it is strictly single-cell. The main cell B_2(8, 1; 4) >= 57 was submitted separately in PR #1526, per the one-object-or-table-cell-per-claim rule.

Downgrade checks:
- Bundling: none; one cell only.
- Reproduction mismatch: none reported.
- Value better than the p1 threshold and the record: 76 >= 65 and 76 > 64.
- Novelty: the novelty skeptic found no newer published or submitted value above 64 for B_2(10, 1; 5).

status: CONFIRMED_PARTIAL
confirmed_scope: Partial win p1: object/p1_record_76.json is an explicit set of 76 distinct 5-dimensional subspaces of F_2^10 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(10, 1; 5) >= 76, which is at least 65 and strictly greater than the standing lower bound 64 noted in Kurz, arXiv:2112.11766v3 (20 Dec 2025), Subsection 9.1 (numbered Section 12 in the v3 HTML), and this scope covers only the p1 cell B_2(10, 1; 5).
