# Novelty review (skeptic: NOVELTY)

context: fresh Claude Code subagent started by the run's lead agent with only this brief; read only claim/ and the public web/GitHub (workspace notes auto-inserted into context were ignored).

## Primary table fetch
- URL: https://raw.githubusercontent.com/jrc-rodec/FJSSP-W-Benchmarking/main/instances/InstanceData/FJSSP-W/best_known.csv
- fetched 2026-11-15T23:57:39Z (date -u), HTTP 200, one attempt; sha256 74f982d5...30cf, byte-identical to references/best_known.csv (claim fetch 23:52:11Z). All 32 rows have UB equal to the claim's table_ub.

## Searched and found, per source
- Benchmark repo git history: table commits decf4618, 22e1c02c, c5d3007b, e8574fbd, c894f279, fb2d06a7 (latest 2026-04-27; main HEAD eb1d2838 as in claim). In none of the 7 versions is any of the 32 UBs at or below our makespan. No releases; only issue #1 (leonlan, Behnke1 UB 86/87 vs 88; no schedules attached, no cell of ours); no PRs; branches main, gh-pages only.
- jrc-rodec/FJSSP-W-Competition: all 16 open PRs/issues (submissions) read and all 15 attached zips downloaded and parsed; PR #16 only adds a poster PDF. Only ChambersBarnes10 (4_ChambersBarnes_10_workers.fjs, instance byte-identical to the benchmark's) is a competition instance among our cells. Best competition scenario-1 value: 856 (Yu Sun, validated_summary.csv; seeds 7/8), next 868 (HUST OR team), 873-897 others, 892 CIAM. 856 > our 854. The 4 other submissions of other teams are above this. Other 31 cells are not competition instances.
- benbekir/GECCO-2026: results/best_known.csv (older/other table, all values higher than ours, e.g. chambersbarnes10 949); results JSONs only cover competition instances (CB10 best ~1013+).
- xuqqqqq/FJSSP-W: experiments/layer2_public402.csv has empty result columns; results/atpts_reference_scan lists CB10 884. Nothing at or below ours.
- ScheduleOpt/optalcp-benchmarks flexible-jobshop-w: data + README only, no results table. jrc-rodec/FJSSPW-GA and scheduling_model: code/analysis only, no per-cell schedule values found for our cells.
- arXiv 2501.16159 and web search: no later work found reporting new FJSSP-W makespans for these cells (not an exhaustive literature read of tables; the paper's best-known are the repo table).
- V3R1T4S: only PRs mentioning fjssp are #868 and #1081 (open); no closed PR, TROPHY_CASE.md has no FJSSP/Hurink/Chambers entry; known-unknowns file only describes the target. PR #868 head 9476a004 (OPEN): INDEX.csv values for all 32 cells equal claim's pr868_value and table_value (checked programmatically). PR #1081 (head 0eb8d707) INDEX: 65 cells, overlap with the 32 = none.

## Per-row table
| row | table UB | PR #868 | best other public value found | ours | margin vs PR #868 |
|---|---:|---|---|---:|---:|
| chambersbarnes10 | 893 | 855 (PR #868) | 856 (competition, Yu Sun S1) | 854 | 1 |
| chambersbarnes12 | 859 | 853 (PR #868) | none found | 837 | 16 |
| chambersbarnes13 | 890 | 864 (PR #868) | none found | 845 | 19 |
| chambersbarnes5 | 805 | 789 (PR #868) | none found | 783 | 6 |
| chambersbarnes8 | 896 | 875 (PR #868) | none found | 871 | 4 |
| chambersbarnes9 | 892 | 860 (PR #868) | none found | 851 | 9 |
| fattahi19 | 1024 | 994 (PR #868) | none found | 985 | 9 |
| hurinkedata10 | 741 | 738 (PR #868) | none found | 736 | 2 |
| hurinkedata12 | 855 | 851 (PR #868) | none found | 828 | 23 |
| hurinkedata25 | 850 | 819 (PR #868) | none found | 816 | 3 |
| hurinkedata26 | 942 | 937 (PR #868) | none found | 887 | 50 |
| hurinkedata57 | 924 | 916 (PR #868) | none found | 913 | 3 |
| hurinkrdata2 | 651 | 640 (PR #868) | none found | 638 | 2 |
| hurinkrdata23 | 709 | 706 (PR #868) | none found | 704 | 2 |
| hurinkrdata49 | 4857 | 4840 (PR #868) | none found | 4793 | 47 |
| hurinkrdata51 | 5426 | 5408 (PR #868) | none found | 5393 | 15 |
| hurinkrdata53 | 5581 | 5410 (PR #868) | none found | 5387 | 23 |
| hurinkrdata62 | 710 | 704 (PR #868) | none found | 703 | 1 |
| hurinkrdata66 | 712 | 701 (PR #868) | none found | 694 | 7 |
| hurinkrdata8 | 444 | 438 (PR #868) | none found | 434 | 4 |
| hurinksdata24 | 1031 | 1000 (PR #868) | none found | 988 | 12 |
| hurinksdata25 | 869 | 861 (PR #868) | none found | 860 | 1 |
| hurinksdata27 | 924 | 904 (PR #868) | none found | 903 | 1 |
| hurinksdata28 | 909 | 908 (PR #868) | none found | 906 | 2 |
| hurinksdata57 | 1033 | 1000 (PR #868) | none found | 995 | 5 |
| hurinksdata59 | 976 | 954 (PR #868) | none found | 945 | 9 |
| hurinkvdata4 | 549 | 546 (PR #868) | none found | 543 | 3 |
| hurinkvdata50 | 5612 | 5608 (PR #868) | none found | 5601 | 7 |
| hurinkvdata51 | 5474 | 5406 (PR #868) | none found | 5311 | 95 |
| hurinkvdata6 | 458 | 456 (PR #868) | none found | 450 | 6 |
| hurinkvdata7 | 486 | 480 (PR #868) | none found | 478 | 2 |
| hurinkvdata8 | 439 | 437 (PR #868) | none found | 434 | 3 |

No row has a public value or schedule at or below ours; none fail. Weakest margins vs PR #868 (1 each): chambersbarnes10, hurinkrdata62, hurinksdata25, hurinksdata27; chambersbarnes10 also beats the competition best 856 by 2.

## Trivial-edit analysis
- No published schedule exists for these cells other than PR #868's objects (and the competition CB10 schedules). I compared each of our 32 objects with PR #868's object for the same cell: share of operations with identical (machine, worker) is 0.24-0.57 (mean about 0.42), far from a restriction or relabelling of one another; start times differ. A deletion/propagation/numeric polish of a PR #868 schedule would keep nearly all assignments. The claim says no PR #868 schedule was an input; the runner scripts only use PR #868 makespans as target numbers, and warm-start hints are the team's own earlier outputs (paths in their own work folders). Own-output hints are not published objects, so the rule 'seeded from a published object' is not triggered; the measured divergence supports that.
- Competition CB10 schedules (856 best) are higher than ours, so even a polish of them would not be a derivation of ours unless it reached 854; same-pair comparison was not run against them (not needed: ours is lower and the origin is a CP-SAT run seeded by its own earlier outputs).
- Method is plain CP-SAT (and a hybrid for 2 rows): generic, so the novelty is in the values, not the method; that matches the criterion.

## Verdict
All 32 rows strictly beat PR #868 and the table UB, and I found no public value or schedule at or below ours for any row. Residual limits: arXiv paper tables and every competition team's non-zip artifacts were not exhaustively read; the competition covers only CB10 among our cells.

pass: true
