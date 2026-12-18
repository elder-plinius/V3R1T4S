# CRITERION review: maxsat-evaluation-best-known-cost, family xai-mindset, 9 rows (version 2)
context: fresh subagent started for this claim only

Role: CRITERION. Question: does each row literally meet the bank's full success criterion (target.md, which matches the bank entry `maxsat-evaluation-best-known-cost` in repo/bank/targets.json) or a named partial win? Are there hidden quantifiers, stretched definitions, or problems with the bundling and the stated gaps?

Read: target.md, CLAIM.md, PREREG.md, rows.csv, REPRODUCE.md, provenance/README.md, data/metadata.md, code/verify.py, code/zero.py, code/fetch.py, and the kit's RULES.md, RUN.md and SUBMIT.md. Checks ran at low priority, one process at a time. My scratch files (my own checker, the scans and their output) are in the run's panel/work-criterion/.

## The criterion, clause by clause

The success criterion has these parts. "For one instance whose meta.db row (re-fetched ... at claim time) has disqualified 'no', optimal_cost 'unknown', numeric best_known_cost B and a family other than aes or aes-key-recovery: a complete assignment to the standardised WCNF (... GBD hash equal to the row's hash) that satisfies every hard clause and whose total weight of falsified soft clauses is strictly less than B, recomputed by an independent checker. The instance must not have a published optimum or lower cost elsewhere (MSE proceedings, solver papers). A cost on a preprocessed or re-encoded instance does not count."

1. **"For one instance"**: the criterion is per instance. Each row of rows.csv is one instance (one GBD hash), with its own object file, and is judged on its own below. A 9-row claim is therefore nine separate full wins, not one larger win. See "Bundling" below.
2. **meta.db row, "re-fetched at claim time"**: I loaded data/meta.db (an SQL dump) into sqlite. All 9 hashes have exactly one row, with family `xai-mindset`, disqualified `no`, optimal_cost `unknown`, unsat `no`, and numeric best_known_cost 555 / 510 / 185 / 535 / 172 / 183 / 137 / 179 / 371, matching rows.csv. I then fetched https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db once with a plain request (HTTP 200, 2026-12-15T13:14:01Z). Its sha256 is 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a, identical to data/meta.db and to the hash PREREG.md records. The live board has not changed since the claim was frozen. The family has 44 non-disqualified rows. Exactly 11 have optimal_cost `unknown`: these 9, plus 88a7c40956 (bupa) and c621bcb28b (liver-disorder), which CLAIM.md says it leaves out. That matches the disclosure.
3. **Family not aes / aes-key-recovery**: all 9 rows are `xai-mindset`.
4. **Same file (GBD hash)**: `gbdc.wcnfhash(data/inst/<hash>.wcnf.xz)` returns the row's hash for all 9 files.
5. **Complete assignment that satisfies every hard clause, cost strictly below B, independent checker**: before reading code/verify.py's logic, I wrote my own streaming checker from the format definition. It handles old 'p wcnf' headers, where weight >= top marks a hard clause, and the new 'h' format. It requires each variable to be assigned exactly once, every variable 1..n to be present, n to equal both the highest variable in the file and the header's variable count, and the header's clause count to equal hard + soft. Results:

| row (hash prefix) | vars | hard clauses | broken | soft clauses | cost | B | best public (rows.csv) | cost < public <= B |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2228134d6a | 61620 | 2065282 | 0 | 10032 | 498 | 555 | 513 | yes |
| 288e384925 | 37653 | 310872 | 0 | 6426 | 504 | 510 | 510 | yes |
| 2a041153d2 | 18664 | 248024 | 0 | 3048 | 179 | 185 | 185 | yes |
| 7ee244cc73 | 41362 | 327600 | 0 | 7128 | 402 | 535 | 412 | yes |
| 8fb8f6b553 | 26903 | 354983 | 0 | 3960 | 149 | 172 | 167 | yes |
| a123bf38e6 | 26903 | 354983 | 0 | 3960 | 149 | 183 | 167 | yes |
| a5ca62b61a | 40724 | 636466 | 0 | 5810 | 129 | 137 | 137 | yes |
| baa25bdccc | 63643 | 467452 | 0 | 10560 | 171 | 179 | 179 | yes |
| e48e53446c | 19358 | 211982 | 0 | 2392 | 366 | 371 | 371 | yes |

   All 9 objects are complete, feasible, and have exactly the claimed cost, which is strictly below B. `sha256sum -c SHA256SUMS` passes for the whole claim folder.
6. **"Must not have a published optimum or lower cost elsewhere"**: this is the criterion's hidden universal quantifier. I checked the part I can check from the claim folder. In all bundled MSE result files (incomplete and anytime tracks, 2017-2026), using only the cost columns, the lowest cost reported for each of the 9 hashes equals that row's best_known_cost. None is at or below ours, and no reported cost is 0. Two other public numbers in rows.csv are below best_known_cost: 412 for 7ee244cc73 (the MSE 2022 best-cost list) and 513 for 2228134d6a (distributed-core-boosting). For heart-h/hungarian the file uses 167 (SCOPE-MaxSAT). Each of those still lies above our cost. The claim always compares against the lower public value, which is the conservative choice. The RELAY cost-0 entries are rightly treated as invalid: code/zero.py showed for all five affected rows (288e384925, 7ee244cc73, 8fb8f6b553, a5ca62b61a, baa25bdccc) that setting every soft clause true breaks a hard clause after unit propagation. Unit propagation is sound, so cost 0 is infeasible. I did not search the literature; that is NOVELTY's job. The stated gap ("the papers behind the files give no per-file costs") is honest and correctly placed, and it is the only open part of this quantifier.
7. **"Preprocessed or re-encoded instance does not count"**: provenance says four rows came from a tool that splits a file into one problem per class. Whatever the search route, every object is a full assignment over all variables of the original GBD-hashed file, and the cost is recomputed on that file. So no row relies on a cost from a preprocessed or re-encoded instance. The heart-h object came from carrying our own hungarian answer through the renumbering. It is also checked directly on the heart-h file, and it seeds from our own object, not a published one.
8. **"Standardised WCNF"**: the files in data/inst/ use the old 'p wcnf' header format, not the newer 'h' format. The criterion defines identity by GBD hash, the hashes match, and the clause set is what is checked. I read this as format only, not a stretched definition: the same assignment is valid for either serialisation of the same clauses.

## Partial wins, scope words, null model

- The claim asks for the full criterion only. It explicitly does not claim p1 (optimality) or p2. That is correct: no row has a proof, and none is an exact-track first-feasible row.
- No forbidden words. CLAIM.md uses "below their best known cost", which is literal. It does not say "record", "optimal" or "solved".
- Null model: none is needed. Each result is an explicit object checked deterministically against a published number; chance plays no part. The only "null" worth checking was the RELAY cost-0 reports, covered in item 6.

## Bundling and honesty of the disclosures

- The kit says "one object or table cell per claim" (RULES.md rule 4). Its honesty gate downgrades "several objects bundled as one claim" (RUN.md step 7). This claim holds 9 objects, one per meta.db cell. That conflicts with the letter of the kit, and the gate has to decide it; it is not a criterion failure of any row. In mitigation: the bundling is disclosed in CLAIM.md, every row is a separate cell with its own object, hash, number to beat and check, PREREG.md's counting rule drops failing rows individually, and the rows are one family. The precedent cited (pull requests 868, 1081, 1229) is the claim's own statement; I did not verify it.
- Two rows are one problem: 8fb8f6b553 (heart-h) and a123bf38e6 (hungarian) are the same data renumbered. They have identical sizes (26903 variables, 354983 hard, 3960 soft clauses), and the heart-h object is the hungarian object mapped across. Both are distinct meta.db cells with distinct hashes, and each object is valid on its own file. So each row literally meets the criterion. But the 9 wins are 8 distinct problems, which CLAIM.md says plainly. Any summary should keep that sentence, and should not present 9 independent achievements.
- The left-out rows (bupa, liver-disorder) and the reasons version 1 was not confirmed are stated. PREREG.md's note that "build/verify.py" is code/verify.py here is disclosed in CLAIM.md. Exploratory, non-preregistered search is disclosed. The diabetes answer, seeded from our own earlier answer (520), is disclosed.

## Verdict per row

All 9 rows pass the literal success criterion as far as the claim folder and one live fetch of the status source can show: 2228134d6a, 288e384925, 2a041153d2, 7ee244cc73, 8fb8f6b553, a123bf38e6, a5ca62b61a, baa25bdccc, e48e53446c. None fails. Two things remain open. First, "no published lower cost elsewhere" depends on the NOVELTY reviewer's search. Second, the bundling conflicts with the kit's one-cell rule and is for the gate to decide; it is honestly disclosed.

confirmed_scope: For each of 9 xai-mindset MaxSAT Evaluation instances (GBD hashes 2228134d6a12f837aaf01e947cf3a9b7, 288e384925e7207da8d6581d97af497f, 2a041153d2a8cd5e225db6a0a8abce81, 7ee244cc7368c15b18195db3f955a922, 8fb8f6b553c6e82b72e1ad36a8af192b, a123bf38e6677c36d1b74356c03dcf43, a5ca62b61a0f1255764b0e99e9b1a503, baa25bdccc197bb2a693215446bdcdcf, e48e53446cd9d219df86ca511e812a05; two of them, 8fb8f6b553 and a123bf38e6, are the same problem renumbered, so 8 distinct problems), the file in claim/object/ is a complete assignment to that exact file that satisfies every hard clause and has falsified-soft-clause cost 498, 504, 179, 402, 149, 149, 129, 171 and 366 respectively, each strictly below that instance's meta.db best_known_cost (unchanged at 2026-12-15T13:14:01Z) and below the lowest public cost listed in claim/rows.csv, with no claim of optimality.

pass: true
