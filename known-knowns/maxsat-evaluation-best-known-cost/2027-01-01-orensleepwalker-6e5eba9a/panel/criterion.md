# CRITERION review: one single-cell-dna-sequencing instance (259e7a54b91f75603b7491788012096f), target maxsat-evaluation-best-known-cost
context: fresh subagent started for this claim only

Read: target.md, CLAIM.md, PREREG.md, rows.csv, REPRODUCE.md, the kit's RULES/RUN/SUBMIT and the bank entry. The criterion, partial wins and pitfalls in target.md agree with the bank entry.

## Criterion, clause by clause (the single row)
| requirement | finding |
|---|---|
| meta.db re-fetched | Fetched once at 2027-01-01T02:06Z, HTTP 200. sha256 68255bd6..., identical to data/meta.db. |
| disqualified 'no', optimal_cost 'unknown', numeric B, family not aes | Met: no / unknown / 732829487196577 / single-cell-dna-sequencing. |
| GBD hash equals the row's hash | gbdc.wcnfhash of data/inst/259e7a54b91f75603b7491788012096f.wcnf.xz returns exactly the hash. |
| complete assignment | 104179 literals for variables 1..104179, none repeated or missing. |
| every hard clause satisfied | My own C++ streaming checker: 7508608 hard clauses, 0 violated. |
| cost strictly below B | Same checker: 47573 soft clauses, cost 726263903181897, which is 6565584014680 (0.8959%) below B. |
| not preprocessed or re-encoded | The cost is measured on the original variables and clauses. The file has the old header format, but the GBD hash matches; only the syntax differs from std_wcnf output. |
| no published optimum or lower cost elsewhere | Met on the evidence I examined (below). The general literature search belongs to the NOVELTY review; I did not repeat it. |

SHA256SUMS verifies, PREREG.md matches PREREG.sha256, and the verify.py and object hashes match PREREG.md. No null model is needed: this is an explicit object with a deterministic check. The criterion says "for one instance", and the claim has one row, so there is no bundling.

## The lower printed number, 726139624307754
This is 124278874143 below the claimed cost, so it would defeat the claim if it were a published cost. I judge that it is not, for these reasons:
- I read the original outputs for this instance from logs.zip (Zenodo record 21358014) for all MSE 2026 solvers with standard output, exact and anytime. Only two runs print anything below B: PX-TT-Open-WBO-Inc at 1707 s (726139624307754, no assignment, ends in a solver error) and the same solver at 60 s (730591323880775). Every other printed value is at least 732829487196577.
- I checked the printed 60 s assignment with my checker: 363 hard clauses are violated, so its number is not a cost of a feasible solution. MSE marks it incorrect. The best valid public assignment (PASMaxSAT-c) checks at 732829487196577 with 0 violations.
- In the 1707 s log, the number appears directly as the cost of a crossover child, then as an "o" line. The messages match the code path cited in CLAIM.md. I downloaded the solver source: MaxSAT.cc has the stated sha256, lines 383-414 and 515-547 are as described, and computeCostModel sums falsified soft clauses only. No hard-clause check stands between the crossover and the "o" line.
- I reran evidence/px_table.py and its output equals evidence/px_table.log: 20 of 20 judged runs ending on a crossover value are incorrect, and 3 print a value below a known optimum.
- MSE itself lists the 1707 s run as no-sol and kept B unchanged in meta.db.

The criterion speaks of a "published lower cost". A cost is a property of an assignment that satisfies the hard clauses. Here no assignment was shown, the organisers did not credit the number, and the mechanism that produced it is demonstrably unsound. It is an unverified solver message, not a published lower cost. This is not proof that no valid assignment of that cost exists: the number is arithmetically possible (348 x 1251760148443 + 354 x 820698001835, against 354 and 345 for the claimed object). CLAIM.md says plainly that it cannot be excluded. The disclosure must stay prominent in anything filed.

## Honesty of gaps and disclosures
- Accurate where I could check: the disputed number, the 27 logs, the two known-optimum files, the impossibility of cost 0 (zero.py rerun: a hard clause is violated), and the board state.
- The unread sources (a PhISCS supplement, the authors' data folder) and the missing 2020 logs are disclosed. They limit the novelty statement to what is known, and CLAIM.md words it that way.
- Statements about earlier reviewers' experiments (annealing, local clean-up) are second-hand. I did not repeat them, and the verdict does not use them.
- Remark, not blocking: CLAIM.md says the seven starts were "each from nothing". The logs in evidence/starts/ all begin with the same line "INIT cost=730798455337680", some then report "WARM_POLISH", and the search program is not in the claim folder. The logs therefore do not establish what the common initial state was. "Seven runs with different seeds" is what they support. Neither feasibility, cost nor the comparison with B depends on this. The object differs from the best valid public assignment in 1122 variables (139 of the first 50000), so it is not that assignment with a few values changed.

## Partial wins and stretched wording
p1 and p2 are not claimed and not met. Optimality is not claimed. "Best public" means the lowest cost with a valid assignment among the listed sources; it must not be read as the lowest number ever printed. This is a benchmark result for one file, not a result about tumour phylogeny.

confirmed_scope: For the MaxSAT Evaluation instance with GBD hash 259e7a54b91f75603b7491788012096f (family single-cell-dna-sequencing), the supplied complete assignment satisfies all 7508608 hard clauses and has cost 726263903181897, strictly below the best_known_cost 732829487196577 listed in meta.db (optimal_cost unknown) as fetched on 2027-01-01; optimality is not claimed, and a lower number (726139624307754) printed without an assignment by a crashed MSE 2026 run is not counted as a published cost.

pass: true
