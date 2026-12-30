# CRITERION review: railway-timetabling, 10 rows below best_known_cost (version 9)
context: fresh subagent started for this claim only

## What I judged against
The bank's success criterion for `maxsat-evaluation-best-known-cost`, which reads: "For one instance whose meta.db row (re-fetched ... at claim time) has disqualified 'no', optimal_cost 'unknown', numeric best_known_cost B and a family other than aes or aes-key-recovery ...: a complete assignment to the standardised WCNF (... GBD hash equal to the row's hash) that satisfies every hard clause and whose total weight of falsified soft clauses is strictly less than B, recomputed by an independent checker. The instance must not have a published optimum or lower cost elsewhere (MSE proceedings, solver papers). A cost on a preprocessed or re-encoded instance does not count."
I read the bank entry in the kit repository's bank/targets.json, the pinned commit f3b19b4. claim/target.md reproduces its criterion, partial wins and pitfalls word for word. I also read RULES.md, RUN.md and SUBMIT.md from the kit, and from the claim: CLAIM.md, PREREG.md, rows.csv, REPRODUCE.md, provenance/README.md and evidence/reviewer_rounds_2026-12-29_30.txt.

## Checks, and how I ran them
1. **Integrity.** `sha256sum -c SHA256SUMS` passes for all 177 files. PREREG.md matches PREREG.sha256. The ten object hashes in PREREG.md match the files, and every object_sha256 and instance_sha256 in rows.csv matches its file.
2. **Board (literal clause 1).** I loaded data/meta.db into an in-memory sqlite database with Python. On each of the ten hashes the result is family railway-timetabling, disqualified 'no', optimal_cost 'unknown', and a numeric best_known_cost equal to rows.csv. **Re-fetch at claim time:** I made one plain request for the status_source with a generic client name, at 2026-12-30T13:59:36Z. It returned HTTP 200, and the file's sha256 is 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a, identical to data/meta.db. So no row has moved.
3. **Identity (GBD hash).** `gbdc.wcnfhash` on every file in data/inst/ returns exactly the row's hash, 10 out of 10. The files carry the std_wcnf "Standarized MaxSat Instance" header. The objects assign variables of these files directly, so there is no preprocessed or re-encoded instance.
4. **Independent checker (literal clause 2).** Before running code/verify.py I wrote my own streaming C++ checker. It handles the old `p wcnf n m top` format, where a clause of weight ≥ top is hard, and the new `h` format. It checks that every variable 1..n is assigned exactly once, that no literal falls outside 1..n, that no token is malformed, that every hard clause is satisfied, and it sums the weight of the falsified soft clauses. Two negative tests behaved correctly. Turning on one excluded slot broke 5 hard clauses. Dropping 5 literals gave missing=5 and 5 broken hard clauses.
5. **The authors' checker.** code/verify.py (sha256 50061f19…, as in PREREG.md) printed PASS on all ten rows, with the same costs as my checker.
6. **Lower cost in the MSE results.** I scanned every incomplete or anytime results CSV in data/mse-results/ from 2017 to 2026, matching on hash or file name and using the cost columns only. On every row the lowest MSE cost equals B, and ours is below it.
7. **Stated gaps.** With my own checker I scored the final reviewer answers in evidence/reviewer_final/. All are feasible, and their costs equal rows.csv reviewer_best on all ten rows. The ordering ours < public_best ≤ best_known_cost holds on every row, as do ours < polish_best and ours < reviewer_best, and every "below_*" column is arithmetically right. The round log supports the "until a full round brought no gain" statements. Two exceptions:
   - On 6ad341a037, round 4 on the PC produced no valid output. A later 60-minute round on the Pi, starting from 2014470, made no move, so the stated final still stands.
   - On e261b085f6, the log line for Pi round 2 says 152909 with "a different assignment", yet round 3 starts from 152908. This is a small bookkeeping inconsistency. It does not affect the criterion.

## Row by row
Every row: the meta.db row is eligible, the hash matches, my checker found 0 broken hard clauses with every variable assigned once, the cost equals `ours`, ours < B, and no lower published cost is listed in the claim or in the bundled MSE results. "Gap" below is the margin under the final reviewer answer.

| row (hash) | B | public best | my recomputed cost | meets criterion |
|---|---:|---:|---:|---|
| 4c1825b8c1d8e91362332a82456658ea | 25442 | 25426 | 25417 | yes (gap 2) |
| 6ad341a03765d944df57fa97b9500846 | 2015921 | 2015921 | 2014319 | yes |
| 75701632104e3e597dc815a0a33e74fb | 459066 | 459027 | 458602 | yes |
| 7e0aa11845ef1a9ca9a4dde2109e4fca | 1051060 | 1051060 | 1050282 | yes |
| 8e1a34408598a551034c64197df6cbba | 73906 | 73903 | 73893 | yes (gap 4) |
| aa5346e0caf38f37610f288c71c581ed | 43961393 | 43941819 | 43906883 | yes |
| e261b085f69e740b24ab7cfa112d8443 | 152915 | 152915 | 152903 | yes (gap 4) |
| f6b1ac2b4f9e49f03a20f056eb5929fc | 185457 | 185424 | 185401 | yes (gap 5) |
| f891f513398f55ca8de1bd6bf72753c8 | 3635104 | 3633325 | 3628873 | yes |
| f980ce9d0885185589a767b556970122 | 116348 | 116348 | 116333 | yes (gap 5) |

## Hidden quantifiers and stretched definitions
- **"For one instance":** each row is one instance with its own meta.db row, hash and B. The claim says nothing about the family as a whole, and nothing about the underlying timetabling problem or optimality ("Not claimed"). No partial win (p1 or p2) is claimed or needed.
- **Weighted and unweighted pairs:** five pairs of files come from the same conflict graph (SingleDay_15, MultiDay_2, MultiDay_3 and MultiDay_4), and CLAIM.md says so. They are distinct meta.db rows with distinct objectives and B, so neither row of a pair subsumes the other under the criterion. Their number should not be read as ten independent problems, and CLAIM.md does not claim that.
- **8e1a344085:** in meta.db it is submitted_as "weighted/MultiDay_1_weighted", but all its soft weights are 1 (top = nsoft + 1). CLAIM.md discloses both names, and the criterion is keyed by hash, so this is fine.
- **"No published optimum or lower cost elsewhere":** this check is literature-dependent and belongs mainly to NOVELTY. Within what I can check, it is consistent:
  - the MSE result tables give nothing below B;
  - the listed third-party costs (MaxFPS logs, RELAY, the authors' MSE 2020 upper bounds) are all above ours;
  - the RELAY zero costs are shown infeasible by an argument (code/zero.py) that I agree with: cost 0 would keep two conflicting slots;
  - for SingleDay15 the EJOR comparison is handled carefully: the paper's set and bound translate to costs of 25528 and 25511 on this file, both above ours;
  - SingleDay_37 unweighted (51b87e0420), where the paper is lower, was correctly left out.

  The remaining gaps are disclosed: the EJOR and KI papers were read in non-published versions, and four dissertation chapters were not read. I could not verify the proceedings pages or papers myself, because they are not in claim/.
- **Null model:** not applicable. Each row is an explicit object checked deterministically against a table number, and PREREG.md says `null_test: not needed` with that reason. PREREG.md was frozen after the objects were found, and says so. That is harmless here because the pass/fail rule is the bank's fixed criterion, applied to fixed objects.
- **Bundling:** the kit's RULES.md (rule 4, "One object or table cell per claim") and RUN.md step 7 (gate downgrade on "several objects bundled as one claim") literally forbid a ten-cell claim. CLAIM.md discloses the bundling, says each row can be accepted or rejected alone, and lays out the per-row evidence separately, so the bundling is honest. The precedent pull requests it cites (868, 1081, 1229) are not in the pinned repo copy, and I could not verify them. Its only multi-row package there has 2 rows (packomania-scu). This is a gate and packaging matter, not a failure of the success criterion. **The gate must split the claim into ten one-row claims or apply its own downgrade rule.**
- **Thin margins:** 4c1825b8c1 is 2 below a reviewer final, and that final came after two moving rounds and only one flat 35-minute round. Four other rows are 4 to 5 below. The criterion sets no margin, and CLAIM.md states this plainly. Whether the edits/search rule makes these rows subsumed is for NOVELTY to decide.

## Verdict
All ten rows, each on its own, meet the bank's full success criterion. The meta.db row is unchanged at my re-fetch, the GBD hash matches, the assignment is complete and feasible, its cost is strictly below B (recomputed by my own checker), and none of the sources I could check has a lower cost or an optimum. No row fails. The scope is stated honestly and no wider than the evidence. One condition stands: the kit's one-cell rule must be resolved at the gate, as described under Bundling.

confirmed_scope: For each of the ten railway-timetabling MaxSAT Evaluation instances listed in rows.csv (GBD hashes 4c1825b8c1d8e91362332a82456658ea, 6ad341a03765d944df57fa97b9500846, 75701632104e3e597dc815a0a33e74fb, 7e0aa11845ef1a9ca9a4dde2109e4fca, 8e1a34408598a551034c64197df6cbba, aa5346e0caf38f37610f288c71c581ed, e261b085f69e740b24ab7cfa112d8443, f6b1ac2b4f9e49f03a20f056eb5929fc, f891f513398f55ca8de1bd6bf72753c8, f980ce9d0885185589a767b556970122), the assignment object/<hash>.sol.xz satisfies every hard clause of the standardised WCNF with that hash and has falsified soft weight 25417, 2014319, 458602, 1050282, 73893, 43906883, 152903, 185401, 3628873 and 116333 respectively, each strictly below that instance's meta.db best_known_cost (meta.db sha256 68255bd6…, re-fetched 2026-12-30T13:59:36Z) and below every other public cost the claim cites for it.

pass: true
