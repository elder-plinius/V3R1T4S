# CRITERION review: maxsat-evaluation-best-known-cost, large-graph-community-detection (3 rows, version 2)
context: fresh subagent started for this claim only

## What I read
claim/target.md, CLAIM.md, PREREG.md, PREREG.sha256, rows.csv, REPRODUCE.md, provenance/README.md, code/verify.py, code/zero.py, code/fetch.py, data/metadata.md; the kit's RULES.md, RUN.md, SUBMIT.md (and POLICY.md, LESSONS.md for the bundling and unread-source rules); the bank entry `maxsat-evaluation-best-known-cost` in bank/targets.json. target.md's success criterion and partial wins match the bank entry word for word.

## Reading the criterion literally
The bank criterion is stated "for one instance". Its clauses are:
(a) the meta.db row, re-fetched at claim time, has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B, and a family other than aes or aes-key-recovery;
(b) the assignment is complete and for the standardised WCNF whose GBD hash equals the row's hash;
(c) every hard clause is satisfied;
(d) the cost (total weight of falsified soft clauses) is strictly below B;
(e) an independent checker recomputes the cost;
(f) no published optimum or lower cost exists elsewhere (MSE proceedings, solver papers);
(g) the instance is not preprocessed or re-encoded.
The claim states its aggregate as "each row stands on its own". It does not use any total over rows, so there is no hidden "for all" or "on average". The claim asks for no partial win (p1 or p2) and none is needed. The claim does not stretch "best known" either: rows.csv shows that public logs already went below meta.db's B on all three rows (80130 < 81439, 48829 < 49131, 52467 < 53010). The claim reads clause (f) the strict way and requires `ours` to be below those public values as well, not just below B.

## Checks I ran (scratch in panel/work-criterion/)
1. `sha256sum -c SHA256SUMS`: all 75 entries OK. Object, instance, meta.db and code/verify.py hashes match PREREG.md and rows.csv (code/verify.py = 50061f19..., the value PREREG gives for "build/verify.py", as CLAIM.md discloses).
2. Clause (a): I loaded data/meta.db into sqlite with Python and queried table `features`:
   - 38a78b87e53c46614f478b00dd29f205: family large-graph-community-detection, disqualified no, optimal_cost unknown, best_known_cost 81439, unsat no (submitted as YOUTUBE).
   - 55c6173815781ffbb5a668ae3d5d5ae2: same family, no / unknown / 49131 / unsat no (AMAZON).
   - c11072a5d2c67cb65c5c3abade10277f: same family, no / unknown / 53010 / unsat no (DBLP).
   On 2026-12-17T23:21:13Z I fetched the status source once with plain curl (https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db): HTTP 200, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. This is byte-identical to data/meta.db, so none of the three rows has moved since the claim was frozen.
3. Clause (b): `gbdc.wcnfhash` on each data/inst/<hash>.wcnf.xz returns exactly its own hash (3/3). Each file starts with the "Standarized MaxSat Instance" header written by std_wcnf.
4. Clauses (c)-(e): I wrote my own streaming C++ checker (work-criterion/chk.cpp) before running the authors' one. It reads 'h' lines as hard clauses and weighted lines as soft clauses, and handles the old 'p'/top format too. It requires each variable 1..n to be assigned exactly once.
   | row | vars (object = file) | hard | broken | soft | cost | B | public best |
   |---|---|---|---|---|---|---|---|
   | 38a78b87e5 | 261730 | 3056286 | 0 | 261730 | 79608 | 81439 | 80130 |
   | 55c6173815 | 265088 | 1694408 | 0 | 265088 | 48172 | 49131 | 48829 |
   | c11072a5d2 | 269181 | 2222629 | 0 | 269181 | 52331 | 53010 | 52467 |
   The assignments have no repeated, missing or out-of-range literals. All soft clauses are negative unit clauses of weight 1, so the cost is the number of true variables. code/verify.py prints PASS on all three with the same numbers. The counts match rows.csv, and the percentages in CLAIM.md are correct (522/80130, 657/48829, 136/52467).
5. Clause (g): the assignment is checked on the GBD-hash-verified standardised file itself. Charlie's DBLP search used reductions (merging vertices, solving components separately), but they were only a search route. The final object is a full assignment to the original file.
6. Clause (f), the part that can be checked inside the folder: I scanned data/mse-results (2017-2026, every track). The three instances appear from 2020 on. Complete/exact tracks show only timeouts, memouts or "unknown"; no solver proved an optimum. The lowest anytime/incomplete costs are 81439, 49131 and 53010 (2026, BouMS or BouMS-CaDiCaL), which equal B. Nothing is at or below `ours`. code/zero.py shows that cost 0 is impossible on all three files (a hard clause with only positive literals, e.g. `h 1 4 2 6 0`, while all soft clauses are negative units; I confirmed this by grep). So the RELAY "cost 0" entries are failed runs, as CLAIM.md says, and they do not defeat (f).
7. Null model: none is needed. Each object is an explicit assignment checked by a deterministic checker against a published number, so chance plays no part. PREREG.md says so correctly.

## Row-by-row verdict on the criterion
- 38a78b87e5 (YOUTUBE): meets (a)-(e) and (g). For (f), it is below every value in the claim's sources (79608 < 80130). PASS.
- 55c6173815 (AMAZON): meets (a)-(e) and (g). For (f), 48172 < 48829. PASS.
- c11072a5d2 (DBLP): meets (a)-(e) and (g). For (f), 52331 < 52467 (DeepDist log), the value that sank version 1. This is a new, lower object, not the version 1 object reworded. PASS.

## Bundling, disclosures and gaps
- Bundling: the kit says "one object or table cell per claim" (RULES.md 4), and the gate lists bundling as a reason to downgrade. This claim puts three cells of one family in one folder. It says so plainly, gives a separate criterion check for each row, and has no shared or aggregate quantity. Each row is a stand-alone instance of the bank's "for one instance" criterion. No row is subsumed by another: they are different instances with different hashes. I count this as honest, but the gate must still deal with it. The packaging should keep the rows separable (one cell each), as SUBMIT.md requires.
- Exploratory search before PREREG: disclosed. It does not matter here, because the decision rule is a fixed, deterministic comparison.
- Known gap, the instance authors' 2018 paper: disclosed as unread ("IEEE BigData 2018"). Flag for NOVELTY and the gate: a web search found a 2018 paper by the same authors (Jabbour, Mhadhbi, Raddaoui, Sais, "Triangle-driven community detection in large graphs using propositional satisfiability", AINA 2018) with an open-archive record at hal.archives-ouvertes.fr/hal-01870266. My single fetch hit a bot-check page; I did not retry or bypass it. The claim may name a different paper, or may have the venue wrong. In either case, "no open copy found" may not hold for this related paper, and the disclosure should name it.
- The criterion names "MSE proceedings". data/metadata.md points to the benchmark descriptions (2019 proceedings p42, 2020 proceedings p55). CLAIM.md's "Compared with" list covers MSE results and best-cost lists, but does not say these description pages were read. My single fetch of the 2019 handle also hit a bot check, with no retry. Such pages rarely list costs, but the disclosure should mention them. This is a NOVELTY-side check. I cannot close it from inside the folder.
- Clause (f) is a literature check, which belongs to the NOVELTY reviewer. My pass covers the claim's reading of the criterion and every clause that can be checked from the folder and the status source. It does not certify the literature search. The scope sentence below is limited to that.

confirmed_scope: For each of the three large-graph-community-detection instances 38a78b87e53c46614f478b00dd29f205, 55c6173815781ffbb5a668ae3d5d5ae2 and c11072a5d2c67cb65c5c3abade10277f, whose meta.db rows (unchanged at 2026-12-17T23:21Z) have disqualified 'no', optimal_cost 'unknown' and best_known_cost 81439, 49131 and 53010, the object in claim/object/ is a complete assignment to the GBD-hash-verified standardised WCNF that satisfies every hard clause and has cost 79608, 48172 and 52331 respectively, each strictly below best_known_cost and below every public cost in the sources the claim lists (80130, 48829, 52467), with the instance authors' 2018 paper and the MSE benchmark-description pages not read.

pass: true
