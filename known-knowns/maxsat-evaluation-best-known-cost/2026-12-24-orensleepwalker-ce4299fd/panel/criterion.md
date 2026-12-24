# CRITERION review: maxsat-evaluation-best-known-cost, bnn-verification version 3 (2 rows)

context: fresh subagent started for this claim only

Role: CRITERION. Read: claim/target.md, CLAIM.md, PREREG.md, rows.csv, REPRODUCE.md, provenance/README.md, code/fetch.py, data/metadata.md; the kit's RULES.md, RUN.md, SUBMIT.md; the bank entry (id maxsat-evaluation-best-known-cost) in bank/targets.json, which matches claim/target.md word for word in name, statement, success_criterion and partial_wins. All numbers below are from command output in this session (2026-12-24, about 16:00-16:20 UTC).

## The criterion, read literally, and what was checked

The bank's success criterion has these parts, for ONE instance:
(a) the meta.db row, re-fetched at claim time, has disqualified 'no', optimal_cost 'unknown', numeric best_known_cost B, family not aes/aes-key-recovery;
(b) a complete assignment to the standardised WCNF whose GBD hash equals the row's hash;
(c) every hard clause satisfied; (d) total falsified soft weight strictly below B; (e) recomputed by an independent checker;
(f) no published optimum or lower cost elsewhere; (g) not a cost on a preprocessed or re-encoded instance.

Checks done:
- `sha256sum -c SHA256SUMS` in claim/: all OK. PREREG.md sha256 7db22d15... equals PREREG.sha256; code/verify.py sha256 50061f19... equals the value frozen in PREREG.md.
- (a) Loaded claim/data/meta.db (sha256 68255bd6..., equal to PREREG) into sqlite. I also re-fetched meta.db once from the status source at 2026-12-24T16:16:01Z: HTTP 200, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a, identical to the claim's copy.
- (b) Downloaded both instances with claim/code/fetch.py into my scratch folder. The sha256 values match rows.csv (7228: 6319010f...; e8d9: 93acb774...). `gbdc.wcnfhash` gives 7228cf74c3606b3ef226831276a20707 and e8d9dce1cd33f43868d4d6e975bcca70. Both files begin "c Standarized MaxSat Instance" (std_wcnf output) in the new h/weight format.
- (c)-(e) I wrote my own streaming C++ checker before opening code/verify.py, and did not need verify.py afterwards. It reads the v-line object, checks that every variable is assigned once, checks every hard clause and sums the falsified soft weights. It also handles the old p-wcnf format, though neither file uses it.
- Negative control: I flipped one variable (783) in the e8d9 object. The checker then reported 200 falsified hard clauses, so it does reject a broken assignment.
- (g) The objects are assignments to the original standardised files themselves, not to a re-encoding. The model of the network appears only in provenance/ as the search route. Every answer was completed by unit propagation and checked against the full WCNF, which I re-did here.
- (f) Mainly a NOVELTY matter. I did a light check: the MSE result files bundled in claim/data/mse-results contain these hashes only in 2020-incomplete-weighted (e8d9), 2021-complete/incomplete-weighted (7228) and 2026-exact-weighted (see the sibling note below). data/mse20-incomplete-weighted-best.csv gives 85 for the e8d9 file name. The benchmark author's repository tree (533 paths, via the GitHub API) has only images/*.png for these two images: no log, no value. That matches CLAIM.md.

## Row by row

| row | meta.db row | B | lowest public (claim) | GBD hash | vars assigned / missing / dups | hard clauses / falsified | soft falsified | cost | meets criterion |
|---|---|---:|---:|---|---|---|---:|---:|---|
| 7228cf74c3606b3ef226831276a20707 | family bnn-verification, disqualified no, optimal_cost unknown, unsat no | 30 | 25 (maxrr MaxHS UB) | match | 1825402 / 0 / 0 | 132682525 / 0 | 3 of 160 | 3 | yes |
| e8d9dce1cd33f43868d4d6e975bcca70 | family unknown, disqualified no, optimal_cost unknown, unsat no | 85 | 85 | match | 1825401 / 0 / 0 | 132682524 / 0 | 13 of 159 | 14 | yes |

- Row 1 (7228cf74c3): cost 3 < B = 30 and < the public 25. Each part (a)-(e) and (g) holds literally. The family is bnn-verification, so the exclusion does not apply. A full win on its own.
- Row 2 (e8d9dce1cd): cost 14 < B = 85. The family is 'unknown'; the criterion excludes only aes/aes-key-recovery, so the row qualifies literally, as CLAIM.md says. A full win on its own.

## Hidden quantifiers and stretched definitions

1. "For one instance": the criterion covers one cell. The kit (RULES.md 4, SUBMIT.md, RUN.md step 7) prefers one object or table cell per claim, and the gate downgrades "several objects bundled as one claim". CLAIM.md discloses the bundling. Each row is self-contained, with its own object, hash, B and check, and the counting rule drops rows one by one. I judge each row alone, and both pass. Whether to split for packaging is the gate's and the filer's decision. The bundling is honest, not a stretch.
2. Undisclosed sibling row (a disclosure gap, not a failure). meta.db has a second row, 4778dc6f6c5e740e59bc016ee7fb38b0, with submitted_as bnn_mnist_back_image_4_label0_adversarial_norm_inf_totalizer.wcnf. That is the same file name as row 2. It has family bnn-verification, optimal_cost and best_known_cost both 'unknown', disqualified no, and was used only in 2026-exact-weighted, where claim/data/mse-results/2026-exact-weighted.csv shows only timeout/memout.
   - I fetched that file from MSE 2026 Zenodo record 21358014 (benchmarks-exact-weighted.zip). Its GBD hash is 4778dc6f6c..., and its std_wcnf header (sha1sum 95a0b7af..., counts) is identical to e8d9's. The clause lists differ as text: different body sha256 and order-independent line-multiset hash.
   - Even so, the claim's e8d9 object satisfies all 132,682,524 hard clauses of 4778dc6f6c at cost 14 as well (my checker). So the same assignment is also a first feasible solution for a 2026 exact-track bnn-verification row. That looks like partial win p2's territory, and it is not claimed.
   - Effects: (i) it does not change row 2's eligibility. Row 2 has its own hash and its own row, and the sibling carries no published cost, so nothing at or below 14 is known through it. (ii) CLAIM.md's family disclosure for e8d9 says it is "family 'unknown' in meta.db" and derives the family from MSE 2020 file names. It omits that meta.db itself lists a bnn-verification row of exactly that file name. "Known gaps: none" is therefore slightly incomplete. I recommend a dated amendment to the disclosure naming 4778dc6f6c. That would make the family placement stronger and avoid a reader confusing the two hashes. It is not a reason to fail.
3. "Best known cost" B is 'found during a MSE'. Beating B is the literal bar. The claim also beats the lower non-MSE public value on row 1 (25), so it does not lean on the narrower reading.
4. Null model: not applicable. The decision is a deterministic recomputation of an explicit assignment against a published number, with no statistic involved. PREREG says so, and I agree.
5. Optimality is correctly not claimed. The model-of-network exhaustion is labelled as evidence, not proof. Nothing in the confirmed scope depends on it.
6. Subsumption: neither cell is covered by an equal or better known value that I found. The version 2 objects (5 and 42) and the version 2 reviewer's private 3 and 15 were never published, and CLAIM.md discloses all of them. Row 1's cost 3 was first found by that reviewer, and CLAIM.md says so; that is credit, not prior publication.

## Verdict

Both rows meet the bank's full success criterion on their own. I found no row failures. One disclosure omission: the sibling meta.db row 4778dc6f6c, which the row-2 object also satisfies at cost 14. It should be added by amendment but does not change eligibility. Bundling of two cells is disclosed and each row stands alone; I leave the packaging decision to the gate.

confirmed_scope: For each of the two MaxSAT Evaluation bnn-verification instances 7228cf74c3606b3ef226831276a20707 and e8d9dce1cd33f43868d4d6e975bcca70 (meta.db of 2026-12-24, sha256 68255bd6..., optimal_cost unknown, best_known_cost 30 and 85), the assignment in claim/object/ satisfies every hard clause of the standardised WCNF with that GBD hash and has falsified soft weight 3 and 14 respectively, strictly below best_known_cost and below the lowest other public costs listed in claim/rows.csv (25 and 85); optimality is not claimed.

pass: true
