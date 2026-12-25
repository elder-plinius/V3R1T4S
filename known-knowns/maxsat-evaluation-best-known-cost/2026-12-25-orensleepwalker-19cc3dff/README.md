# MaxSAT Evaluation: bounded-treewidth-bayesian-networks hailfinder TWBound_3 below its best known cost

## What
For each of the two bounded-treewidth-bayesian-networks MaxSAT Evaluation instances 6e33df7fcb2ffecd52a125a8d3a4fa2e (TWBound_2) and 0c0a29fa0592bda0bdc60af531d271ae (TWBound_3), separately, the assignment in claim/object/ satisfies every hard clause of the hash-verified standardised WCNF and has cost 49978139691 and 49898579768 respectively, strictly below the meta.db best_known_cost 50247945691 and 49975317164 (live meta.db of 2026-12-25 unchanged from the 2026-12-21 snapshot) and below every MSE 2016-2026 cost for these files that the package records, except 2016 timed-out values that are below the files' script-checked lower bounds; this says nothing about optimality or about the underlying Bayesian-network problem beyond the cost of these files.

This is one of two bounded-treewidth-bayesian-networks instances we claim, each in its own package; the other, TWBound_2 (6e33df7fcb2ffecd52a125a8d3a4fa2e), is in a separate package. The file asks for a Bayesian network over the 56 hailfinder variables with tree-width at most 3 that maximises the data score; the cost is the negated, rounded score.

| instance (GBD hash) | file (MSE name) | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| 0c0a29fa0592bda0bdc60af531d271ae | Rounded_BTWBNSL_hailfinder_10000_1_3.scores_TWBound_3 | 49,975,317,164 | 49,975,317,164 | **49,898,579,768** | 0.1536% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 1 MB of instance files, which are not redistributed here. The file is small (under 1 MB compressed); the check takes well under a minute.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2026-12-21T14:28:50Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. All 1 rows have optimal_cost 'unknown' and are not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality; partial wins p1 or p2; a record for the Bayesian-network problem beyond the cost of the given file; any search method as new.
Known gaps: the per-file tables of the 2015 evaluation, which used this file, are not archived (only summary pages are; our reviewer's one try at the Wayback Machine and the live 2015 site returned 503), so 2015 values are unknown to us. Not proved optimal. The lower bound in how-we-built-it/evidence/ rests on a script and unit propagation, not on a formal proof file.

## Disclosures
- Published scores for the same data. Parviainen, Shahrabi Farahani, Lagergren, "Learning Bounded Tree-width Bayesian Networks using Integer Linear Programming", AISTATS 2014 (PMLR 33, https://proceedings.mlr.press/v33/parviainen14.pdf), Table 1,
  row "hailfinder 10000": -502771.20 for width 2, -500480.17 for width 3, -497651.87 without a width limit. Times -100,000 these are 50277120000, 50048017000 and 49765187000. The first two are above ours for the same limits.
  The third is below ours, but it belongs to the problem without the limit. It is not shown to be a cost of these files (no network for it is published): our networks keep the limits, and both files rejected every one of the random networks we tested that is wider than the limit (how-we-built-it/evidence/width_test.py and logs).
- Sister files with the same scores and another limit. A network for a stricter limit also keeps a looser one. The width-2 table is the part of the width-3 table with at most two parents. The best public cost for width 2 (50247945691) is above ours for width 3. The best public cost for width 3 (49975317164) is slightly below our width-2 cost (49978139691); it does not carry over, because a network of width 3 need not keep limit 2.
  The width-4 file (a8f2daae616987d2129b273f32e8128e) is not claimed: it accepts networks wider than 4, so the published score without a limit may be reachable on it.
- Lower numbers printed in 2016. The 2016 complete track (Wayback Machine copy in how-we-built-it/evidence/old-evaluations) prints, for runs that timed out, maxino16-c10 46344517510 and maxino16-dis 46664249900 on the width-2 file, and 43322155490 and 44644755290 on the width-3 file.
  They cannot be costs of answers: no assignment costs less than 49383588273 (width 2) or 49075181227 (width 3). how-we-built-it/evidence/check_bound.py proves this in integer arithmetic from the original clauses and a certificate; the method is explained in the script. All other 2016 values are above 52000000000.
- The files are not always exactly the problem they are named after. They reject some random networks that do keep the limit (counts in how-we-built-it/evidence/*_width.log); we do not know which part of the encoding causes it. The claim is only about the cost of the files.
- Compared with: MSE results 2017-2026, the official best-cost lists of 2020 to 2024 (one of them gives 50007681202 for the width-3 file), the 2016 tables, RELAY (github.com/Abrar2652/RELAY), SATLC, SGAT-MS, and the solver logs in github.com/jmhmaxsat/DeepDist,
  jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT and CheungYuyam/SCOPE-MaxSAT, and the costs in teemukoukkari/distributed-core-boosting; the six repositories other than SATLC and SGAT-MS have no commit after our comparison (checked 2026-12-21).
  Also searched for "hailfinder" without a hit: Berg et al. 2014; Nie et al., arXiv 1406.1411; Nie et al., AAAI 2016; Scanagatta et al., arXiv 1605.03392 and 1802.02468; Peruvemba Ramaswamy and Szeider, arXiv 2006.13843; Berg, Hyttinen, Jarvisalo, survey, POS 2015.
- One row of a two-row claim: the other row (TWBound_2, 6e33df7fcb2ffecd52a125a8d3a4fa2e) is filed in its own package; each can be accepted or rejected alone.
- Added after our review (gate, panel/gate.md): a published assignment of cost 49986819152 for the width-3 file is in github.com/iliazintchenko/agent-sat (decoded and checked by our reviewer); it is above both the MSE 2020 value and ours, so no verdict changes. One arXiv API query of our reviewer returned 429 and was not retried.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark: bounded tree-width Bayesian network structure learning (BTWBNSL), MaxSAT Evaluation 2015 and 2016 industrial tracks; scores for the hailfinder data with 10000 samples. Published scores for the same data: Parviainen, Shahrabi Farahani, Lagergren, AISTATS 2014 (PMLR 33), Table 1. A published assignment for the width-3 file: github.com/iliazintchenko/agent-sat.
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Claude Code (lead agent: search, checks, claim), Antigravity (first answers used as search starts) and three fresh reviewer subagents.
