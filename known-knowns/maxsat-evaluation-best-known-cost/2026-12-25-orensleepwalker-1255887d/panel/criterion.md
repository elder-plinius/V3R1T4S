# CRITERION review: maxsat-evaluation-best-known-cost, family bounded-treewidth-bayesian-networks (2 rows)
context: fresh subagent started for this claim only

## What I judged against
The bank's success criterion for `maxsat-evaluation-best-known-cost` (repo/bank/targets.json, copied word for word in claim/target.md), the partial wins p1 and p2, the pitfalls, and the kit rules (RULES.md, RUN.md steps 6-7, SUBMIT.md). The claim is a full win per row, not p1 or p2. Neither p1 nor p2 is claimed, and neither would fit: there is no optimality proof (p1), and both rows already had a numeric best_known_cost (p2).

I split the criterion into its literal clauses and checked each one for each row:
1. The meta.db row, re-fetched at claim time, has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B, and a family other than aes or aes-key-recovery.
2. The assignment is complete and is for the standardised WCNF whose GBD hash equals the row's hash.
3. Every hard clause is satisfied.
4. The falsified soft weight is strictly less than B, recomputed by an independent checker.
5. There is no published optimum or lower cost elsewhere (MSE proceedings, solver papers).
6. The cost is not on a preprocessed or re-encoded instance.
7. The aes and cipher exclusion, and the library-instance pitfall.

## What I ran (one process at a time, at nice 15, peak memory under 250 MB)
- `sha256sum -c SHA256SUMS`: all 84 entries OK. PREREG.md matches PREREG.sha256 (37c1fa71…). data/meta.db sha256 68255bd6… and code/verify.py sha256 50061f19… match the values frozen in PREREG.md.
- **Own checker.** I wrote it from the definition in REPRODUCE.md step 2 before reading code/verify.py. It streams the xz file, reads `h` lines as hard clauses and `w …` lines as soft clauses, and reads the `v` line of the object. Results:
  - 6e33df7fcb: 53868 variables in the instance, 53868 assigned, 0 assigned twice, 0 clauses with an unassigned variable. 456905 hard clauses with 0 falsified; 2260 soft clauses; cost **49978139691**.
  - 0c0a29fa05: 88116 variables in the instance, 88116 assigned, 0 assigned twice, 0 clauses with an unassigned variable. 630397 hard clauses with 0 falsified; 3768 soft clauses; cost **49898579768**.
  - The authors' code/verify.py prints PASS for both, with the same costs.
- **Identity.** `gbdc.wcnfhash` of data/inst/6e33df7fcb2ffecd52a125a8d3a4fa2e.wcnf.xz returns 6e33df7fcb2ffecd52a125a8d3a4fa2e, and of data/inst/0c0a29fa0592bda0bdc60af531d271ae.wcnf.xz returns 0c0a29fa0592bda0bdc60af531d271ae. The files are in the new format (`h` lines, no `p` line). The instance sha256 values match rows.csv.
- **Board.** I loaded data/meta.db into sqlite. I also fetched the live meta.db once at 2026-12-25T05:19:53Z (HTTP 200, plain generic client). Its sha256 is 68255bd6…, byte-identical to the claim's snapshot of 2026-12-21, so neither row has moved. Rows:
  - 6e33df7fcb: family bounded-treewidth-bayesian-networks, optimal_cost unknown, best_known_cost 50247945691, unsat no, disqualified no.
  - 0c0a29fa05: family bounded-treewidth-bayesian-networks, optimal_cost unknown, best_known_cost 49975317164, unsat no, disqualified no.
- **MSE result tables in claim/data/mse-results/** (2017 to 2026). Lowest cost over all `*_cost` columns:
  - 6e33df7fcb: 50247945691 (2019 incomplete weighted 300 s, Open-WBO-ms), equal to B.
  - 0c0a29fa05: 49975317164 (2020 incomplete weighted 300 s, TT-Open-WBO), equal to B.
  - Both of our costs are strictly below these.
- **2016 tables** (evidence/old-evaluations). I parsed both pages.
  - Incomplete track minima are 52899277080 (W=2) and 52466936580 (W=3), both above our costs.
  - In the complete track, every cost is above 52000000000 except the maxino16 entries: 46344517510 and 46664249900 (W=2), and 43322155490 and 44644755290 (W=3). All four are on timed-out runs (T = TO). The claim quotes these exactly.
- **Lower bound** (evidence/check_bound.py, run as REPRODUCE.md says):
  - 6e33df7fcb: "NO ASSIGNMENT COSTS LESS THAN 49383588273" (7 s).
  - 0c0a29fa05: "NO ASSIGNMENT COSTS LESS THAN 49075181227" (34 s).
  - The certificate sums match. I read the argument and it is sound as a cluster-cut LP-dual bound:
    - at least one parent set per node comes from the hard clauses, and at most one is checked by propagation;
    - "parent j is before child i" is derived from implications in the original clauses;
    - so in any feasible assignment, the member of each cluster C with the smallest position uses a set with no parent in C;
    - the reduced costs then give sum q + sum of min r as a lower bound.
  - All four maxino16 numbers are below these bounds, so they cannot be costs of assignments to these formulas. Setting them aside follows the PREREG novelty rule. The bound is a script-checked argument, not a formal proof file, and the claim says so.
  - Small caveat: the 2016 files were the pre-standardisation versions. The bound is computed on the std file and carries over only if the 2016 file is the same formula, which is the normal relation between a file and its std_wcnf output.
- **Width** (evidence/width_test.py, 40 s each):
  - 6e33df7fcb: our network keeps limit 2 and does not keep limit 1. Of 622 random networks wider than 2, 0 were accepted. Of 1805 random networks within the limit, 154 were rejected.
  - 0c0a29fa05: our network keeps limit 3 and does not keep limit 2. Of 116 random networks wider than 3, 0 were accepted. Of 930 random networks within the limit, 203 were rejected.
  - These agree in kind with the logs in evidence/.
- **Arithmetic.**
  - 50247945691 − 49978139691 = 269806000 (0.5369 %); 49975317164 − 49898579768 = 76737396 (0.1536 %).
  - Parviainen et al. scores × −100000: 50277120000, 50048017000 and 49765187000. All three are correct as quoted.
- **Table-access audit.** code/fetch.py uses User-Agent `python-urllib` with plain HTTP range requests. No browser User-Agent, cookie or retry logic appears in code/ or evidence/.

## Row by row
**Row 6e33df7fcb2ffecd52a125a8d3a4fa2e** (Rounded_BTWBNSL_hailfinder_10000_1_3.scores_TWBound_2): clauses 1 to 4 and 6 hold. The cost is 49978139691 < B = 50247945691, recomputed by my own checker on the hash-verified original file.
- Clause 5: no MSE value 2016 to 2026 below ours survives the lower bound.
- The published width-2 score for the same data (50277120000) is above ours.
- The unlimited score (49765187000) is below ours, but it is published for a different problem, not as a cost of this file.
- Clause 7: the family is not aes, and the pitfall is handled by the disclosures.
- Verdict for the row: **meets the full criterion.**

**Row 0c0a29fa0592bda0bdc60af531d271ae** (…TWBound_3): clauses 1 to 4 and 6 hold. The cost is 49898579768 < B = 49975317164, recomputed by my own checker.
- Clause 5: same situation as row 1. The published width-3 score is 50048017000, above ours. The 2020-24 list value 50007681202 that the claim quotes is also above ours.
- Width-2 values cannot undercut this row: the best public width-2 cost is 50247945691, and our own width-2 cost is 49978139691. Both are above ours.
- Verdict for the row: **meets the full criterion.**

Neither row subsumes the other: they are different instances with different hashes and limits, and neither is a trivial restriction of a published object.

## Hidden quantifiers and stretched points
1. **"No published … lower cost elsewhere".** Two things here are not proved, and the claim discloses both:
   - (a) The 2015 per-file tables are not archived, so 2015 values are unknown. 2016 solvers, which came later, stayed above 52·10⁹ apart from the impossible maxino values, so a lower 2015 value is unlikely.
   - (b) The published unlimited network score 49765187000 is below both of our costs.
   - On (b), one sentence of CLAIM.md is stronger than its evidence: "It is not a cost of these files". The random-network test shows only that the files seem to enforce their limits. It does not show that the published unlimited network has moral treewidth above 2 and 3. That network is not in the claim, so whether it would fit these files is untested.
   - This does not break the literal criterion: no source publishes a cost of these instances below ours. But the confirmed scope must not say that no lower cost is known for the underlying Bayesian-network problem. NOVELTY should look at (a) and (b) with the web.
2. **"A cost on a preprocessed or re-encoded instance does not count".** Satisfied. The check runs on the original std file with the matching GBD hash.
3. **The file is not exactly the named problem.** It rejects some networks that keep the limit. The claim correctly limits itself to "the cost of the files".
4. **Null model.** "null_test: not needed" is correct. The result is a deterministic check of explicit assignments against a published number, and no statistic or chance enters the decision.
5. **Labels.** The bound is script-checked, not a formal proof, and is correctly called that. It is used only to set aside the 2016 timed-out numbers, not to claim optimality.

## Bundling
The claim bundles two objects (two instances), one per row. Each row stands on its own: separate hash, object and sha256, and a counting rule under which a failed row is dropped. Both rows pass, so nothing is hidden by the bundling, and the stated gaps are honest and complete as far as I can see.

However, kit/RULES.md rule 4 ("One object or table cell per claim"), kit/SUBMIT.md ("one object or table cell per package") and kit/RUN.md step 7 ("several objects bundled as one claim" is a downgrade reason) all forbid this as packaged. My pass is for each row separately. The honesty gate must either split the rows into one claim and one package per instance, or downgrade. I do not count the bundle itself as a confirmed object.

confirmed_scope: For each of the two bounded-treewidth-bayesian-networks MaxSAT Evaluation instances 6e33df7fcb2ffecd52a125a8d3a4fa2e (TWBound_2) and 0c0a29fa0592bda0bdc60af531d271ae (TWBound_3), separately, the assignment in claim/object/ satisfies every hard clause of the hash-verified standardised WCNF and has cost 49978139691 and 49898579768 respectively, strictly below the meta.db best_known_cost 50247945691 and 49975317164 (live meta.db of 2026-12-25 unchanged from the 2026-12-21 snapshot) and below every MSE 2016-2026 cost for these files that the package records, except 2016 timed-out values that are below the files' script-checked lower bounds; this says nothing about optimality or about the underlying Bayesian-network problem beyond the cost of these files.

Overall verdict: each row meets the full success criterion on its own. The pass applies to the two rows as two separate wins and depends on the gate splitting the bundle as the kit's one-object rule requires.

pass: true
