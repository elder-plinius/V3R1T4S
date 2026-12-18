# CRITERION review: 15 single-cell-dna-sequencing MaxSAT instances below best_known_cost (maxsat-evaluation-best-known-cost)
context: fresh subagent started for this claim only

Role: CRITERION. Inputs read: claim/target.md, claim/CLAIM.md, claim/PREREG.md, claim/rows.csv, claim/REPRODUCE.md, claim/provenance/README.md, claim/code/*.py, the kit's RULES.md, RUN.md and SUBMIT.md, and the bank entry maxsat-evaluation-best-known-cost in bank/targets.json. Scratch files are in the panel's work-criterion folder. No solver was started. Every check ran as one process at a time under `nice -n 15`.

## 1. The criterion, read literally

The bank's success_criterion is satisfied by ONE instance when all of these hold:
(a) its meta.db row, re-fetched at claim time, has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B, and a family other than aes or aes-key-recovery;
(b) there is a complete assignment to the standardised WCNF, with GBD hash equal to the row's hash;
(c) the assignment satisfies every hard clause;
(d) its falsified-soft weight is strictly below B, recomputed by an independent checker;
(e) the instance has no published optimum and no lower published cost elsewhere;
(f) the cost is not on a preprocessed or re-encoded instance.

The claim asserts (a)-(d) and (f) for each of 15 rows on its own. For (e) it compares each row with a stated "best public" value. It does not claim p1, p2, optimality, or anything about the whole family. I found no hidden quantifier. The title and table say 15 rows. The 16th open row of the family, 259e7a54b9, is left out and the reason is disclosed. In meta.db the family has exactly 16 rows with optimal_cost 'unknown' and a numeric B: the 15 claimed rows plus 259e7a54b9. So the claim does not suggest that the whole family is beaten.

## 2. Checks run and results

1. `sha256sum -c SHA256SUMS`: all OK. The object hashes in PREREG.md match the files, and so do object_sha256 and instance_sha256 in rows.csv. The PREREG cost column equals `ours` for all 15 rows. The sha256 of code/verify.py equals the one in PREREG (50061f19...).
2. Board (a): I loaded data/meta.db into sqlite with Python. For every claimed hash there is exactly one row, with family single-cell-dna-sequencing, disqualified 'no', optimal_cost 'unknown', and best_known_cost equal to rows.csv. Claim time: I fetched the live meta.db once (plain curl, HTTP 200, 13,120,574 bytes, at 2026-12-15T03:16:12Z). Its sha256 (68255bd6...) is identical to data/meta.db and to the hash pinned in PREREG. No row has moved.
3. Identity (b), (f): `gbdc.wcnfhash` on each data/inst file returns the row's hash, 15 of 15 MATCH. Five files use the old format with a `p wcnf` header: 52abf84a0c, 8fb439367e, b136c5b771, ebbfbaaa32 and fcb898bbb6, the five fetched from benchmark-database.de. In each of them top = (sum of all soft weights) + 1, which my checker printed. So the hard/soft split is unambiguous, and the clause set is the same as in the standardised new-format file (same GBD hash, same variable numbering). I do not count this as re-encoding.
4. Feasibility and cost (c), (d): I wrote my own streaming C++ checker (work-criterion/chk.cpp) before reading code/verify.py. It treats 'h' lines, or weight >= top in the old format, as hard. The cost is the sum of weights of soft clauses with no true literal, using 128-bit sums. For every row:
   - every variable 1..n is assigned exactly once (0 repeated, 0 missing);
   - n equals the largest variable in the instance;
   - 0 hard clauses are falsified;
   - the hard and soft counts equal rows.csv;
   - the cost equals `ours` exactly.
5. Ordering: for every row, `ours` < public_best <= B, and below_public and below_public_pct match the recomputation.
6. MSE results shipped in data/mse-results (2017-2026). The lowest numeric cost in any anytime or incomplete track equals B for all 15 rows; none is at or below `ours`. In the complete and exact tracks, every entry for these hashes is a timeout, memout or 3600 s, so no exact solver proved an optimum. The one sub-`ours` value named in CLAIM.md (PX-TT-Open-WBO-Inc on 525bb7b659) is marked 'incorrect' in the 2026 60 s and 1707 s CSVs, which is consistent with the disclosure.

| row | B (meta.db) | best public | ours (recomputed) | hard broken | hash | verdict |
|---|---:|---:|---:|---:|---|---|
| 26cbedb22d | 1547430962711202 | 1547430962711202 | 1539737897422222 | 0 | match | meets |
| 2d655dead8 | 825303004422848 | 822716631543200 | 816233900111282 | 0 | match | meets |
| 3e7323d788 | 1078385915841721 | 1072641029828876 | 1066423655378042 | 0 | match | meets |
| 4a7a9159c6 | 4572868207305600 | 4572868207305600 | 4530584396253753 | 0 | match | meets |
| 525bb7b659 | 247704136203892 | 247150113275636 | 246710476966194 | 0 | match | meets |
| 52abf84a0c | 1933421698075122 | 1617717848907654 | 1605773820147507 | 0 | match (old fmt) | meets |
| 719f76d24f | 985724551960378 | 940603203580178 | 937411362795270 | 0 | match | meets |
| 8fb439367e | 8412990598493466 | 2047186186893526 | 2040820415489524 | 0 | match (old fmt) | meets |
| a14e900d27 | 384590591060481 | 383767157932528 | 382943724804575 | 0 | match | meets |
| af8c165964 | 1497973685335542 | 1497973685335542 | 1483790936814584 | 0 | match | meets |
| b136c5b771 | 12522730322858662 | 3144137760578690 | 3104456106110096 | 0 | match (old fmt) | meets |
| b772801028 | 1144513018168104 | 1144513018168104 | 1142754472930336 | 0 | match | meets |
| df6db306ef | 3164173709717367 | 3164173709717367 | 3127014509130243 | 0 | match | meets |
| ebbfbaaa32 | 660351384442107 | 652388698602009 | 648849727117521 | 0 | match (old fmt) | meets |
| fcb898bbb6 | 949478456536992 | 942400513568016 | 937792952450397 | 0 | match (old fmt) | meets |

## 3. Stretched definitions, null models, subsumption

- "Lower it" versus a weak B. On 8fb439367e and b136c5b771, B is about 4 times the best public cost, so beating B alone would mean little. The claim does not rely on B: every row is also below the stated best public cost, by 0.15% to 1.26%. This is the non-subsumption test, and every row passes it on the evidence in the folder.
- Trivial-edit null. For the six rows with a public MSE 2026 assignment, the claim reports a local clean-up of that assignment (moves of single cells and mutations within its own tree), and ours is below it on all six. I did not rerun that clean-up because that is NOVELTY's work. For the other nine rows no public assignment exists, so the test cannot be made. This is disclosed.
- Seeding. Provenance says no published assignment was used as a start, and five answers were polished from the team's own answers only. This is consistent with the claim. The searches were exploratory and the PREREG was frozen after the objects were found, which is disclosed. For explicit objects judged by a deterministic checker against a fixed number, this does not weaken the criterion. `null_test: not needed` is justified.
- Clause (e), "no published optimum or lower cost elsewhere". Within the claim folder this holds (point 6 above). The claim openly lists what it did not read: the Genome Research supplement of PhISCS and the benchmark authors' data folder. These leave some residual risk of an unseen lower cost. Whether the outside search is complete is NOVELTY's call, not mine. The pitfall about public-library families (MIPLIB, CVRPLIB and similar) does not apply here: the instances encode simulated single-cell data, and no source-library cost table exists for them.

## 4. Bundling and honesty of the stated gaps

- RULES.md rule 4 says "one object or table cell per claim", and RUN.md step 7 lists "several objects bundled as one claim" as a downgrade at the gate. This claim bundles 15 objects. It says so plainly, gives each row its own eligibility, object, hash and comparison, and says each row stands or falls alone. The bundling does not stretch the criterion: it is applied to each instance singly and nothing is asserted at family level. I judge the disclosure honest. Whether to file the rows as one package or split them is the gate's and the filer's decision; I flag it here so it is not missed.
- One inaccuracy. CLAIM.md says "Six instance files are in the old WCNF format". I count five: 52abf84a0c, 8fb439367e, b136c5b771, ebbfbaaa32 and fcb898bbb6. No row is affected, but the sentence should say five in any public copy.
- The other stated gaps are accurate as far as the folder lets me check:
  - 259e7a54b9 is left out;
  - the PX-TT 'incorrect' entry is as described;
  - the verify.py path note is correct (same sha256);
  - 10 files come from 2020.zip and 5 from gbd, as rows.csv lists.

## 5. Verdict

All 15 rows, each on its own, meet the bank's full success criterion as far as it can be checked from the claim folder and the live meta.db:
- the row is eligible;
- the GBD hash is identical;
- the assignment is complete and feasible;
- the recomputed cost is strictly below B and below every public cost listed.

No row fails. No enumerated partial win is claimed or needed. Open items, none of which changes the verdict on any row:
- the five-versus-six wording;
- the bundling, left for the gate;
- the unread sources named in Known gaps, left for NOVELTY.

confirmed_scope: For each of the 15 single-cell-dna-sequencing instances listed in claim/rows.csv, claim/object/ holds a complete assignment to the WCNF file with that GBD hash that satisfies every hard clause and has exactly the listed cost, which is strictly below the instance's meta.db best_known_cost (meta.db fetched 2026-12-14T20:00:58Z, unchanged at 2026-12-15T03:16:12Z) and strictly below every public cost listed for it in claim/rows.csv; optimality is not claimed.

pass: true
