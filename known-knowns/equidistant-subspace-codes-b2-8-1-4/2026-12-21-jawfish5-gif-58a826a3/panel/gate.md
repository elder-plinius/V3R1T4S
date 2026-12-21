# Honesty gate: equidistant-subspace-codes-b2-8-1-4 (main cell only)

Three-skeptic panel: RUN, in three fresh contexts. Verdicts, copied as written in the panel files:
- reproduce: pass (panel/reproduce.md ends with pass: true)
- novelty: pass (panel/novelty.md ends with pass: true)
- criterion: pass (panel/criterion.md ends with pass: true), on the condition that the package is scoped to the main cell alone.

Scope decision after the panel: the criterion skeptic found that the earlier package bundled the main cell B_2(8, 1; 4) and the p1 cell B_2(10, 1; 5), against the one-object-or-table-cell-per-claim rule. This package is now scoped strictly to the single main cell B_2(8, 1; 4) >= 57: the p1 object and the p1 search programs were removed from this folder, and the README, index and checker now cover only the 57-member code. The three skeptic reports are kept exactly as written; where they discuss the p1 object, they describe the earlier bundled package.

Downgrade checks:
- Bundling: resolved by scoping to the main cell.
- Reproduction mismatch: none reported.
- Value strictly better than the record: 57 > 40.
- Novelty: the novelty skeptic found no newer published or submitted value above 40.

status: CONFIRMED_SOLUTION
confirmed_scope: object/best_record_57.json is an explicit set of 57 distinct 4-dimensional subspaces of F_2^8 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(8, 1; 4) >= 57, which is strictly greater than the 40 in the bank success criterion (Kurz, arXiv:2112.11766v3, Section 12), meeting the full success criterion; this scope covers only the main cell and does not include the bundled p1 object object/p1_record_76.json.
