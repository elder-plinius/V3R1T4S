# REPRODUCE review: claim/ (26 classic TTP schedules)
context: fresh subagent started for this claim only

## What I did
1. `sha256sum -c SHA256SUMS` in claim/: all 118 entries OK. Also recomputed rows.csv instance_sha256 and object_sha256 for all 26 rows: all match.
2. Before opening claim/code/, wrote my own checker panel/work-reproduce/mycheck.py (Python stdlib, ElementTree). It reads teams, slots, the full distance matrix (rejects missing or conflicting entries; uses team1 -> team2, no symmetry assumed), the format (requires 2RR, C, objective TR) and every HARD constraint in the Constraints section (any constraint type other than CA3/SE1 would be reported as unhandled; none occur). Checks: exactly n(n-1) ScheduledMatch elements; ids and slots in range, home != away; each ordered pair exactly once; each team exactly one game in every one of the 2(n-1) slots; CA3 as stated (intp window, min..max count of mode1 games of teams in teamGroups1 against teams in teamGroups2, every window); SE1 as stated (slots strictly between the two legs within min..max). Travel: home start, venue per slot (home = own, away = opponent), return home.
3. All 26 instance files have exactly one CA3 H and one CA3 A (intp 4, max 3, min 0, all teams, HARD) and one SE1 (min 1, max 2n-2, HARD); no other constraints. All 26 distance matrices are complete and in fact symmetric.
4. Ran my checker and the RobinX source build (`scans/2026-11-26-robinx-build/src/RobinX`, a single binary file; nothing else in scans/ was read) on the 26 posted records (data/rec/) and the 26 objects (object/).
5. Parsed data/board.html (column order checked from the table header: Instance name, Teams, Slots, Classification, Best LB, Best UB, Best UB literature; Contributor column is commented out). Each of the 26 instances has exactly one board row, with classification `2RR, C, ∅ | CA3, SE1 | TR`; Best UB equals rows.csv record, Best UB literature is `(/, /)` on all 26, Best LB equals rows.csv best_lb. So record = min(Best UB, Best UB literature) holds on every row.
6. Then read code/ttp_check.py and code/verify.py, ran verify.py for all 26 (from inside claim/), and ran corruption tests (generated in panel/work-reproduce/corrupt/).
7. Re-downloaded INCR10, CON32, GAL40, LINE38, CIRC26 instance files from the rows.csv URLs into panel/work-reproduce/dl/: sha256 identical to rows.csv (INCR10 byte-identical to data/inst).

## Records (validation of my checker)
My checker finds all 26 posted record schedules valid with travel exactly equal to rows.csv best_ub; RobinX prints `Objective: 0 {best_ub}` for each. (Table below, columns "record" and "RobinX on record".)

## Results
| instance | record (board) | my checker on record | ours (rows.csv) | my checker on object | RobinX on record | RobinX on object | verify.py | row |
|---|---:|---|---:|---|---|---|---|---|
| CIRC24 | 2958 | valid 2958 | 2936 | valid 2936 | 0 2958 | 0 2936 | PASS (travel 2936) | PASS |
| CIRC26 | 3882 | valid 3882 | 3812 | valid 3812 | 0 3882 | 0 3812 | PASS (travel 3812) | PASS |
| CIRC32 | 6862 | valid 6862 | 6832 | valid 6832 | 0 6862 | 0 6832 | PASS (travel 6832) | PASS |
| CIRC38 | 11170 | valid 11170 | 11094 | valid 11094 | 0 11170 | 0 11094 | PASS (travel 11094) | PASS |
| CON32 | 1358 | valid 1358 | 1344 | valid 1344 | 0 1358 | 0 1344 | PASS (travel 1344) | PASS |
| CON36 | 1701 | valid 1701 | 1699 | valid 1699 | 0 1701 | 0 1699 | PASS (travel 1699) | PASS |
| CON38 | 1913 | valid 1913 | 1900 | valid 1900 | 0 1913 | 0 1900 | PASS (travel 1900) | PASS |
| GAL32 | 119098 | valid 119098 | 117302 | valid 117302 | 0 119098 | 0 117302 | PASS (travel 117302) | PASS |
| GAL34 | 142468 | valid 142468 | 142383 | valid 142383 | 0 142468 | 0 142383 | PASS (travel 142383) | PASS |
| GAL40 | 240063 | valid 240063 | 239345 | valid 239345 | 0 240063 | 0 239345 | PASS (travel 239345) | PASS |
| INCR10 | 1570 | valid 1570 | 1520 | valid 1520 | 0 1570 | 0 1520 | PASS (travel 1520) | PASS |
| INCR12 | 3008 | valid 3008 | 2976 | valid 2976 | 0 3008 | 0 2976 | PASS (travel 2976) | PASS |
| INCR14 | 5528 | valid 5528 | 5504 | valid 5504 | 0 5528 | 0 5504 | PASS (travel 5504) | PASS |
| INCR18 | 14856 | valid 14856 | 14848 | valid 14848 | 0 14856 | 0 14848 | PASS (travel 14848) | PASS |
| INCR20 | 22994 | valid 22994 | 22944 | valid 22944 | 0 22994 | 0 22944 | PASS (travel 22944) | PASS |
| INCR24 | 44884 | valid 44884 | 44856 | valid 44856 | 0 44884 | 0 44856 | PASS (travel 44856) | PASS |
| INCR26 | 63536 | valid 63536 | 63128 | valid 63128 | 0 63536 | 0 63128 | PASS (travel 63128) | PASS |
| INCR32 | 142592 | valid 142592 | 142364 | valid 142364 | 0 142592 | 0 142364 | PASS (travel 142364) | PASS |
| INCR38 | 278322 | valid 278322 | 275438 | valid 275438 | 0 278322 | 0 275438 | PASS (travel 275438) | PASS |
| LINE10 | 302 | valid 302 | 300 | valid 300 | 0 302 | 0 300 | PASS (travel 300) | PASS |
| LINE12 | 512 | valid 512 | 510 | valid 510 | 0 512 | 0 510 | PASS (travel 510) | PASS |
| LINE14 | 794 | valid 794 | 792 | valid 792 | 0 794 | 0 792 | PASS (travel 792) | PASS |
| LINE20 | 2320 | valid 2320 | 2294 | valid 2294 | 0 2320 | 0 2294 | PASS (travel 2294) | PASS |
| LINE26 | 5030 | valid 5030 | 4952 | valid 4952 | 0 5030 | 0 4952 | PASS (travel 4952) | PASS |
| LINE32 | 8932 | valid 8932 | 8928 | valid 8928 | 0 8932 | 0 8928 | PASS (travel 8928) | PASS |
| LINE38 | 14756 | valid 14756 | 14616 | valid 14616 | 0 14756 | 0 14616 | PASS (travel 14616) | PASS |

All three evaluators (my checker, RobinX, ttp_check.py via verify.py) agree on validity (valid, RobinX infeasibility 0) and travel for every object, travel equals rows.csv ours, and ours < record on every row. CON32 (1344) and CON38 (1900) equal the board Best LB, as the claim says.

## Corruption tests (INCR10, CON32, GAL40 objects; travel shown as each tool reports it)
| instance | corruption | my checker | ttp_check.py | RobinX (infeasibility travel) |
|---|---|---|---|---|
| INCR10 | flip_venue_one_game | INVALID 1520 (duplicate pair 0-1 (slots 0,10)) | INVALID 1520 (pair (0, 1) played twice) | 2 1518 |
| INCR10 | move_game | INVALID 1554 (team 1 plays twice in slot 5) | INVALID 1518 (team 1 plays twice in slot 5) | 5 1626 |
| INCR10 | drop_game | INVALID 1508 (game count 89 != 90) | INVALID 1508 (pair (6, 5) missing) | 1 1508 |
| INCR10 | duplicate_game | INVALID 1520 (game count 91 != 90) | INVALID 1520 (pair (4, 8) played twice) | 0 1520 |
| INCR10 | swap_rounds_0_1 | valid 1616 | valid 1616 | 0 1616 |
| INCR10 | swap_rounds_2_last | INVALID 1842 (CA3 H team 3 window 2 count 4) | INVALID 1842 (CA3 H team 3 slots 2-5: 4) | 5 1842 |
| INCR10 | swap_venues_of_pair | INVALID 1518 (CA3 H team 0 window 0 count 4) | INVALID 1518 (CA3 H team 0 slots 0-3: 4) | 1 1518 |
| INCR10 | rotate_halves | INVALID 1570 (CA3 H team 1 window 6 count 4) | INVALID 1570 (CA3 H team 1 slots 6-9: 4) | 6 1570 |
| INCR10 | random_round_perm | INVALID 2654 (CA3 H team 2 window 10 count 4) | INVALID 2654 (CA3 H team 2 slots 10-13: 4) | 25 2654 |
| CON32 | flip_venue_one_game | INVALID 1345 (duplicate pair 14-1 (slots 0,43)) | INVALID 1345 (pair (14, 1) played twice) | 1 1344 |
| CON32 | move_game | INVALID 1343 (team 14 plays twice in slot 5) | INVALID 1343 (team 14 plays twice in slot 5) | 4 1346 |
| CON32 | drop_game | INVALID 1343 (game count 991 != 992) | INVALID 1343 (pair (6, 13) missing) | 1 1343 |
| CON32 | duplicate_game | INVALID 1344 (game count 993 != 992) | INVALID 1344 (pair (15, 22) played twice) | 0 1344 |
| CON32 | swap_rounds_0_1 | valid 1344 | valid 1344 | 0 1344 |
| CON32 | swap_rounds_2_last | INVALID 1354 (CA3 H team 0 window 2 count 4) | INVALID 1354 (CA3 H team 0 slots 2-5: 4) | 21 1354 |
| CON32 | swap_venues_of_pair | INVALID 1345 (CA3 H team 1 window 43 count 4) | INVALID 1345 (CA3 H team 1 slots 43-46: 4) | 2 1345 |
| CON32 | rotate_halves | INVALID 1355 (SE1 pair 6,13 gap 0) | INVALID 1355 (SE1 pair 6-13 slots 31,30) | 1 1355 |
| CON32 | random_round_perm | INVALID 1478 (CA3 H team 0 window 11 count 4) | INVALID 1478 (CA3 H team 0 slots 11-14: 4) | 274 1478 |
| GAL40 | flip_venue_one_game | INVALID 239455 (duplicate pair 13-0 (slots 0,36)) | INVALID 239455 (pair (13, 0) played twice) | 2 239399 |
| GAL40 | move_game | INVALID 239332 (team 0 plays twice in slot 5) | INVALID 239340 (team 0 plays twice in slot 5) | 5 239392 |
| GAL40 | drop_game | INVALID 239327 (game count 1559 != 1560) | INVALID 239327 (pair (4, 28) missing) | 1 239327 |
| GAL40 | duplicate_game | INVALID 239345 (game count 1561 != 1560) | INVALID 239345 (pair (10, 21) played twice) | 0 239345 |
| GAL40 | swap_rounds_0_1 | INVALID 241074 (CA3 A team 39 window 1 count 4) | INVALID 241074 (CA3 A team 39 slots 1-4: 4) | 1 241074 |
| GAL40 | swap_rounds_2_last | INVALID 245989 (CA3 H team 6 window 0 count 4) | INVALID 245989 (CA3 H team 6 slots 0-3: 4) | 24 245989 |
| GAL40 | swap_venues_of_pair | INVALID 239517 (CA3 H team 0 window 36 count 4) | INVALID 239517 (CA3 H team 0 slots 36-39: 4) | 2 239517 |
| GAL40 | rotate_halves | INVALID 239500 (CA3 A team 5 window 37 count 4) | INVALID 239500 (CA3 A team 5 slots 37-40: 4) | 2 239500 |
| GAL40 | random_round_perm | INVALID 367788 (CA3 H team 0 window 51 count 4) | INVALID 367788 (CA3 H team 0 slots 51-54: 4) | 454 367788 |

Reading: every structural corruption (flipped venue, moved game, dropped game, duplicated game) and every constraint-breaking round change is rejected by my checker and by ttp_check.py. RobinX reports positive infeasibility for all of them except the duplicated game (an exact copy of an existing ScheduledMatch): RobinX prints `0 {travel}`, i.e. it accepts a 91-game INCR10 schedule. This is the weakness REPRODUCE.md already discloses; it does not affect the claim because my checker confirms each object has exactly n(n-1) distinct games. swap_rounds_0_1 stays valid on INCR10 and CON32 and all three tools agree on its travel (1616, 1344). Travel numbers on invalid schedules differ between tools (e.g. move_game: 1554 / 1518 / 1626) because the tools resolve double-booked slots differently; travel on an invalid schedule is undefined, so this is not a disagreement about anything claimed.

## Weaknesses noticed (none affects the 26 rows)
- RobinX does not reject an exactly duplicated game (confirmed; disclosed in REPRODUCE.md).
- ttp_check.py ignores CA3 teamGroups and SE1 max, and silently takes the last value for a repeated distance entry; it does not count total games directly (it detects duplicates via the pair map). All harmless on these instances: teamGroups are all teams, SE1 max (2n-2) cannot bind, distance matrices are complete with no conflicting entries (checked by my checker).
- ttp_check.py was written by the claimant team; independence on the travel/validity values here rests on my checker and RobinX, which agree with it exactly.

## Verdict per row
- CIRC24: PASS (valid, 2936 < 2958)
- CIRC26: PASS (valid, 3812 < 3882)
- CIRC32: PASS (valid, 6832 < 6862)
- CIRC38: PASS (valid, 11094 < 11170)
- CON32: PASS (valid, 1344 < 1358)
- CON36: PASS (valid, 1699 < 1701)
- CON38: PASS (valid, 1900 < 1913)
- GAL32: PASS (valid, 117302 < 119098)
- GAL34: PASS (valid, 142383 < 142468)
- GAL40: PASS (valid, 239345 < 240063)
- INCR10: PASS (valid, 1520 < 1570)
- INCR12: PASS (valid, 2976 < 3008)
- INCR14: PASS (valid, 5504 < 5528)
- INCR18: PASS (valid, 14848 < 14856)
- INCR20: PASS (valid, 22944 < 22994)
- INCR24: PASS (valid, 44856 < 44884)
- INCR26: PASS (valid, 63128 < 63536)
- INCR32: PASS (valid, 142364 < 142592)
- INCR38: PASS (valid, 275438 < 278322)
- LINE10: PASS (valid, 300 < 302)
- LINE12: PASS (valid, 510 < 512)
- LINE14: PASS (valid, 792 < 794)
- LINE20: PASS (valid, 2294 < 2320)
- LINE26: PASS (valid, 4952 < 5030)
- LINE32: PASS (valid, 8928 < 8932)
- LINE38: PASS (valid, 14616 < 14756)

No discrepancy between my checker, RobinX and verify.py on any of the 26 objects or 26 records.
pass: true
