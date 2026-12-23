# FJSSP-W (flexible job shop with worker flexibility): 32 schedules below the published best makespan and below the merged results of PR #868

## What
For each of the 32 listed instances (ChambersBarnes 5, 8, 9, 10, 12, 13; Fattahi19; and 25 Hurink instances), the schedule in object/<file>.json passes an independently written checker against the byte-identical upstream instance file and has a makespan at least 3 below the rounded UB in the best_known.csv fetched live on 2026-11-15 (sha256 74f982d5...30cf, unchanged at 23:57:38Z), so each meets the full criterion separately, the set meets p2, and 31 of them (all but Fattahi19) meet p3; nothing is confirmed about PR #868's values or about optimality.

32 instances of the FJSSP-W benchmark (jrc-rodec/FJSSP-W-Benchmarking), found with CP-SAT (30 rows with a plain model, 2 with a hybrid engine; time limits 60-900 s). Each row meets the target's full success criterion on its own (a checker-valid schedule with makespan strictly below the table's UB); together they meet partial wins p2 and p3. Each is also strictly below the value of the same cell in PR #868, merged on 2026-12-03 (total 392 time units below those values).

| Table row | Listed UB | PR #868 value | Ours | Below PR #868 by | Below UB by |
|---|---:|---:|---:|---:|---:|
| chambersbarnes10 | 893 | 855 | 854 | 1 | 39 |
| chambersbarnes12 | 859 | 853 | 837 | 16 | 22 |
| chambersbarnes13 | 890 | 864 | 845 | 19 | 45 |
| chambersbarnes5 | 805 | 789 | 783 | 6 | 22 |
| chambersbarnes8 | 896 | 875 | 871 | 4 | 25 |
| chambersbarnes9 | 892 | 860 | 851 | 9 | 41 |
| fattahi19 | 1024 | 994 | 985 | 9 | 39 |
| hurinkedata10 | 741 | 738 | 736 | 2 | 5 |
| hurinkedata12 | 855 | 851 | 828 | 23 | 27 |
| hurinkedata25 | 850 | 819 | 816 | 3 | 34 |
| hurinkedata26 | 942 | 937 | 887 | 50 | 55 |
| hurinkedata57 | 924 | 916 | 913 | 3 | 11 |
| hurinkrdata2 | 651 | 640 | 638 | 2 | 13 |
| hurinkrdata23 | 709 | 706 | 704 | 2 | 5 |
| hurinkrdata49 | 4857 | 4840 | 4793 | 47 | 64 |
| hurinkrdata51 | 5426 | 5408 | 5393 | 15 | 33 |
| hurinkrdata53 | 5581 | 5410 | 5387 | 23 | 194 |
| hurinkrdata62 | 710 | 704 | 703 | 1 | 7 |
| hurinkrdata66 | 712 | 701 | 694 | 7 | 18 |
| hurinkrdata8 | 444 | 438 | 434 | 4 | 10 |
| hurinksdata24 | 1031 | 1000 | 988 | 12 | 43 |
| hurinksdata25 | 869 | 861 | 860 | 1 | 9 |
| hurinksdata27 | 924 | 904 | 903 | 1 | 21 |
| hurinksdata28 | 909 | 908 | 906 | 2 | 3 |
| hurinksdata57 | 1033 | 1000 | 995 | 5 | 38 |
| hurinksdata59 | 976 | 954 | 945 | 9 | 31 |
| hurinkvdata4 | 549 | 546 | 543 | 3 | 6 |
| hurinkvdata50 | 5612 | 5608 | 5601 | 7 | 11 |
| hurinkvdata51 | 5474 | 5406 | 5311 | 95 | 163 |
| hurinkvdata6 | 458 | 456 | 450 | 6 | 8 |
| hurinkvdata7 | 486 | 480 | 478 | 2 | 8 |
| hurinkvdata8 | 439 | 437 | 434 | 3 | 5 |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It checks each schedule's sha256, downloads each instance file from the organisers' repository at commit eb1d28381c34 (about 8 MB; not redistributed here), checks its sha256, validates the schedule with an independent checker and requires makespan = the value in INDEX.csv and at most UB - 1. A few minutes on a laptop (Python 3 standard library, curl, sha256sum).

## Compared to
best_known.csv of jrc-rodec/FJSSP-W-Benchmarking (https://raw.githubusercontent.com/jrc-rodec/FJSSP-W-Benchmarking/main/instances/InstanceData/FJSSP-W/best_known.csv), fetched 2026-11-15T23:52:11Z, sha256 74f982d5fdbdd7ebf6b889b0a57106474f9dd677a3813cf5762fc54afdfe30cf (the-record-we-beat/record.md; the table is not copied here). Re-fetched 2026-12-05: unchanged (same sha256). Pull request #868 of this repository (userblaname; 91 rows; merged 2026-12-03, folder known-knowns/fjssp-w-worker-flexibility-bks/2026-10-31-abdelghafour-3f464583, INDEX.csv sha256 c8f5a411e6a1ea65bf060867d3574e07ec561c17c187e7f9fd5bd3ce31811ad6) holds, for these 32 cells, values between the table and ours (the PR #868 column above, re-checked against the merged INDEX.csv on 2026-12-05); our schedules were produced independently of its schedules and are strictly below its values on every row. Our earlier claim (a different set of 65 cells, draft PR #1081) has no cell in common with this one.

## Not claimed
Optimality of any schedule (the solver proved some rows optimal; provenance only); anything about instances not listed, including the other rows of PR #868; that the values PR #868 lists are valid (they are only the baseline each row was compared with); the lower bounds; any claim about the search method as new (it is CP-SAT; how-we-built-it/ is provenance). The search was an exploratory campaign without preregistration; the plan that fixes the object list and the counting rule was frozen after it (how-we-built-it/PREREG.md). Results are against the table as fetched at the time above.

## Paths in the reports
The panel reports refer to the reviewers' frozen claim folder (claim/), and how-we-built-it/PREREG.md and the run reports refer to working folders of the claim run (attempts/, data/, scans/, build/). Those folders are not included: the schedules are object/, the checker and expected values are verify-it-yourself/, the instances and table are the upstream files named in the-record-we-beat/record.md.

## Credits
Benchmark and table: Hutter, Steinberger and Hellwig (Josef Ressel Centre; jrc-rodec/FJSSP-W-Benchmarking; arXiv:2501.16159); the underlying instance families: Behnke and Geiger, Brandimarte, Chambers and Barnes, Dauzere-Peres and Paulli, Fattahi et al., Hurink et al. The author of PR #868 (userblaname) for the baseline values we compared against and for the cell list we worked from. OR-Tools CP-SAT (Google) for the solver.
