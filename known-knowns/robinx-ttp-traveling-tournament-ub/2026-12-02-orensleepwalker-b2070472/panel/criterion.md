# CRITERION review: claim/ (26 classic TTP schedules)
context: fresh subagent started for this claim only

Reviewer work folder: panel/work-criterion/ (live re-fetches in live/, outputs verify_out.txt, robinx_out.txt, mycheck_out.txt, board_check.txt, hist_check.txt, mutation tests in mut/). Nothing under claim/ was modified.

## The criterion (verbatim, bank entry fetched live 2026-12-02T21:42:55Z, HTTP 200, sha256 6ee3c58304125613e2678457650b665c5a909900b5b43fceeeaef2b079eecc43, byte-identical to claim/data/target_live.md; claim/target.md is the same text with the line `id: robinx-ttp-traveling-tournament-ub` prepended)

> A schedule (RobinX solution XML) for a classic TTP row on https://robinxval.ugent.be/RobinX/travelRepo.php (classification '2RR, C, ∅ | CA3, SE1 | TR'; not a Mirrored or other variant row) whose Best LB is below min(Best UB, Best UB literature), such that the RobinX validator and an independent checker both report a valid double round robin with no more than three consecutive home or away games, no repeaters, and total travel (each team starts and ends at home) strictly below min(Best UB, Best UB literature) for that row (a '/' entry is ignored), with the page re-fetched live immediately before claiming.

## What I ran

- `cd claim && sha256sum -c SHA256SUMS`: 118 of 118 OK; every file in claim/ except SHA256SUMS itself is listed. PREREG.sha256 matches PREREG.md (cc13d8c7...).
- Board re-fetched live by me at 2026-12-02T21:42:55Z (HTTP 200): sha256 003661649651a4f14adfc8f92d31694b3a5fe15548b21761eaef9f9890f82851, byte-identical to claim/data/board.html (fetched 21:33:12Z). I also re-fetched all 78 instance, record and history URLs listed in claim/data/fetch.json: all 78 byte-identical to the frozen copies.
- Parsed the live board (389 rows): each of the 26 names occurs exactly once, its instance link is Instances/{instance}.xml (not a _Mirrored file), its classification cell is exactly '2RR, C, ∅ | CA3, SE1 | TR', Best UB literature is '(/, /)', and Best LB, Best UB match rows.csv. The board has exactly 87 open classic rows, matching the claim's "87 open classic records".
- `python3 code/verify.py data/inst/{instance}.xml object/{file} {record}` for all 26 rows: all PASS, travel equal to rows.csv `ours`.
- RobinX source build (the workspace's build, run as `RobinX -i data/inst/{instance}.xml -s object/{file}`): all 26 print `Objective: 0 {travel}` with the same travel, and no exception lines (so the declared ObjectiveValue and infeasibility in each object also agree). On the 26 posted records in data/rec/ it reproduces every Best UB exactly.
- My own checker (panel/work-criterion/mycheck.py, written from the bank's text with the classic rules hard-coded: n(n-1) games, every team once per slot, each ordered pair once, runs of home or away at most 3, no opponent in two consecutive slots, travel from home through each venue and back home using the file's ordered-pair distances): all 26 objects valid with the claimed travel; all 26 records reproduce their Best UB.
- Each object has exactly n(n-1) ScheduledMatch elements, infeasibility 0, objective equal to `ours`, InstanceName equal to the row.
- History pages (live): no posted solution at or below ours on any of the 26 rows (CON38's history page lists no entries at all; its record and bound are on the board only).

## Clause-by-clause check over the 26 rows

Clauses: classic row (live board classification, not Mirrored) / Best LB below min(Best UB, lit) / RobinX valid / independent checker valid / travel strictly below min / page re-fetched live.

| row | classic, not Mirrored | Best LB | Best UB / lit | open | ttp_check (verify.py) | RobinX (infeas, travel) | panel checker | ours < min | history at or below ours | row verdict |
|---|---|---:|---|---|---|---|---|---|---|---|
| INCR10 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 1440 | 1570 / / | yes | valid 1520, PASS | 0, 1520 | valid 1520 | 1520 < 1570 | none | meets |
| INCR12 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 2880 | 3008 / / | yes | valid 2976, PASS | 0, 2976 | valid 2976 | 2976 < 3008 | none | meets |
| INCR14 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 5180 | 5528 / / | yes | valid 5504, PASS | 0, 5504 | valid 5504 | 5504 < 5528 | none | meets |
| INCR18 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 13608 | 14856 / / | yes | valid 14848, PASS | 0, 14848 | valid 14848 | 14848 < 14856 | none | meets |
| INCR20 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 20440 | 22994 / / | yes | valid 22944, PASS | 0, 22944 | valid 22944 | 22944 < 22994 | none | meets |
| INCR24 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 41472 | 44884 / / | yes | valid 44856, PASS | 0, 44856 | valid 44856 | 44856 < 44884 | none | meets |
| INCR26 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 56628 | 63536 / / | yes | valid 63128, PASS | 0, 63128 | valid 63128 | 63128 < 63536 | none | meets |
| INCR32 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 127424 | 142592 / / | yes | valid 142364, PASS | 0, 142364 | valid 142364 | 142364 < 142592 | none | meets |
| INCR38 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 249964 | 278322 / / | yes | valid 275438, PASS | 0, 275438 | valid 275438 | 275438 < 278322 | none | meets |
| LINE10 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 288 | 302 / / | yes | valid 300, PASS | 0, 300 | valid 300 | 300 < 302 | none | meets |
| LINE12 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 480 | 512 / / | yes | valid 510, PASS | 0, 510 | valid 510 | 510 < 512 | none | meets |
| LINE14 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 740 | 794 / / | yes | valid 792, PASS | 0, 792 | valid 792 | 792 < 794 | none | meets |
| LINE20 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 2044 | 2320 / / | yes | valid 2294, PASS | 0, 2294 | valid 2294 | 2294 < 2320 | none | meets |
| LINE26 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 4356 | 5030 / / | yes | valid 4952, PASS | 0, 4952 | valid 4952 | 4952 < 5030 | none | meets |
| LINE32 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 7964 | 8932 / / | yes | valid 8928, PASS | 0, 8928 | valid 8928 | 8928 < 8932 | none | meets |
| LINE38 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 13156 | 14756 / / | yes | valid 14616, PASS | 0, 14616 | valid 14616 | 14616 < 14756 | none | meets |
| CIRC24 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 2688 | 2958 / / | yes | valid 2936, PASS | 0, 2936 | valid 2936 | 2936 < 2958 | none | meets |
| CIRC26 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 3380 | 3882 / / | yes | valid 3812, PASS | 0, 3812 | valid 3812 | 3812 < 3882 | none | meets |
| CIRC32 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 6144 | 6862 / / | yes | valid 6832, PASS | 0, 6832 | valid 6832 | 6832 < 6862 | none | meets |
| CIRC38 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 10108 | 11170 / / | yes | valid 11094, PASS | 0, 11094 | valid 11094 | 11094 < 11170 | none | meets |
| CON32 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 1344 | 1358 / / | yes | valid 1344, PASS | 0, 1344 | valid 1344 | 1344 < 1358 | none | meets |
| CON36 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 1692 | 1701 / / | yes | valid 1699, PASS | 0, 1699 | valid 1699 | 1699 < 1701 | none | meets |
| CON38 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 1900 | 1913 / / | yes | valid 1900, PASS | 0, 1900 | valid 1900 | 1900 < 1913 | none | meets |
| GAL32 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 108374 | 119098 / / | yes | valid 117302, PASS | 0, 117302 | valid 117302 | 117302 < 119098 | none | meets |
| GAL34 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 134269 | 142468 / / | yes | valid 142383, PASS | 0, 142383 | valid 142383 | 142383 < 142468 | none | meets |
| GAL40 | yes (2RR, C, ∅ \| CA3, SE1 \| TR) | 227134 | 240063 / / | yes | valid 239345, PASS | 0, 239345 | valid 239345 | 239345 < 240063 | none | meets |

All 26 rows meet every clause. The "page re-fetched live immediately before claiming" clause: the claim's fetch (21:33:12Z) preceded the claim build (file times 21:40:14Z) by 7 minutes, and my re-fetch at 21:42:55Z is byte-identical; the gate must fetch once more before filing (the claim's own PREREG also requires this).

### Does the checker implement the rules from the instance files?

- All 26 instance files carry exactly two CA3 constraints (`intp="4" max="3" min="0" mode1="H"` and `mode1="A"`, `mode2="GAMES"`, `teamGroups1="0"`, HARD) and one SE1 (`min="1"`, `max` = 2(n-1), HARD); numberRoundRobin 2, compactness C, no gameMode element. Team group 0 is "All teams" and every team belongs to it (checked in all 26 files).
- ttp_check.py counts H (resp. A) games of each team in every window of `intp` consecutive slots and flags a count above `max`: with intp 4, max 3 this is exactly "no more than three consecutive home or away games". It ignores teamGroups, which is harmless here because group 0 is all teams; it asserts mode2 GAMES and HARD, so an unexpected form would crash, not pass silently.
- SE1: flags a pair when `abs(s - s') - 1 < min`, i.e. adjacent slots for min 1: correct "no repeaters". SE1 `max` is not checked, but max = 2(n-1) exceeds the largest possible gap (2n-4), so it is never binding.
- Round robin: flags duplicated pairs, missing pairs, a team twice in a slot, idle teams, self-games and unknown teams or slots. The check that `nrr == 2`, compactness C and 2(n-1) slots is present; gameMode is loaded but unused (irrelevant: no Mirrored file is involved).
- Travel: sequence [t] + venues + [t], distances D[(from, to)] from the file's ordered pairs: start and end at home, asymmetric-safe. Correct.
- Mutation tests on INCR10 (panel/work-criterion/mut/): duplicated game, flipped home/away, dropped game, moved game, swapped rounds creating rematches and 4-runs. ttp_check.py rejected all five; my checker rejected all five.

## Independence (item 2)

- The bank requires "the RobinX validator and an independent checker". Read in context (the bank's "How a win is checked" describes its own 40-line checker cross-checked with the RobinX C++ validator), "independent" means a second implementation independent of RobinX, not one independent of the claimants. code/ttp_check.py is a separate Python implementation that reads the instance's own CA3/SE1, so the clause is met literally.
- It is not independent of the claim: it was written by the claim's lead agent and, per provenance/README.md ("on the lead agent's checker"), was the evaluation function of the search. A search can exploit a blind spot in its own evaluator. That risk is closed here by evidence, not by the wording: RobinX (third-party code by the board's maintainer) gives infeasibility 0 and the same travel on all 26, and the panel's own checker, written without the claim's code, agrees on all 26. This must be disclosed, not just mentioned in provenance.
- Confirmed RobinX weakness: a schedule with one game duplicated (91 games for INCR10) is reported as `Objective: 0 1520`, i.e. feasible, with no exception. RobinX does flag a dropped game (infeasibility 1), a home/away flip (2), a moved game (4) and rematches/4-runs (5). So the "valid double round robin" part of the criterion rests on the Python checkers for duplicated games; every object has exactly n(n-1) games and no duplicates (both Python checkers). REPRODUCE.md already states the duplicate weakness; the gate and package must keep it.
- The RobinX commit 878bf2db7b25b43cc3022bc08c00be938b997b6a is stated by the claim but the build I ran has no git metadata next to it, so I could not confirm the commit from the build. Its outputs match on all 26 records and objects; disclose the commit as stated by the builder, not verified by this panelist.

## CON32 and CON38 (item 3)

- CON32: ours 1344 = Best LB 1344; CON38: ours 1900 = Best LB 1900. Both rows were open when fetched (LB below UB 1358, 1913), so both meet the full criterion. The live bound files (Bounds/CON32_Bound.xml, Bounds/CON38_Bound.xml, HTTP 200) name the contributors: Fujiwara, Imahori, Matsui, Miyashiro, 2006 ("Constructive Algorithms for the Constant Distance Traveling Tournament Problem").
- CLAIM.md words this correctly in substance: "reach the Best LB on the board (set by others), so for them the board's own bound shows the schedule is optimal; we claim only the travel values." Required improvement (does not change a number): name the bound's authors (kit rule 13, credit) and phrase optimality conditionally: "equals the lower bound listed on the board (Fujiwara, Imahori, Matsui and Miyashiro, 2006); if that bound is correct, the schedule is optimal; optimality is not proved here". The SE1 constraint can only raise the optimum, so a bound for the CON TTP remains a valid bound here.
- Partial wins: no partial win is claimed separately. ttp-gal-circ-improve (GAL or CIRC, literature empty) is implied for the 7 GAL/CIRC rows and subsumed by the full wins; the claim does not count it twice. ttp-nl-nfl-literature-match and ttp-variant-improve do not apply. Nothing overstated.

## Batching (item 4)

- Each of the 26 rows meets the criterion on its own evidence (its own object, instance, board cell and history), and my table gives a separate verdict per row; no row's verdict depends on another. In that sense the 26 claims are independent and were only reviewed in one sitting.
- Kit rule 4 ("One object or table cell per claim"), SUBMIT.md ("one object or table cell per package") and RUN.md step 7 ("several objects bundled as one claim" is a downgrade trigger) are not met by the claim document as written: CLAIM.md is one claim over 26 objects. The PREREG quotes the human's decisions ("one PR per family sounds like a good idea", "Hit it"); those decide how pull requests are grouped, not that 26 objects form one package.
- Acceptable only on these terms: (a) the gate records the result as 26 separate claims panelled together, each with its own status and confirmed_scope (template below), and states that a failure or a live-table change on one row drops only that row; (b) 26 packages, one per row, each with its own submission-id (sha256 of its own object), its own object/, INDEX.csv with one row, README "What" with that row's sentence, its own the-record-we-beat extract, and the verify script run on that one object; (c) five draft PRs per family (INCR 9, LINE 7, CIRC 4, CON 3, GAL 3) each carrying several packages is a deviation from SUBMIT.md section 3 (one submission-id per branch and PR, title "[claim] {target-id}: {scope}"), so each PR body must say it bundles N independent packages by the human's decision, list each package with its row, value and record, and say that each package can be accepted or rejected alone. One package per family (several objects in one package) is not acceptable under SUBMIT.md.
- The shared panel files (reproduce.md, novelty.md, criterion.md, gate.md) cover all 26 rows; copying them into each package must be disclosed ("this panel reviewed 26 rows together; see the row {instance}").

## Wording and documentation defects

1. CLAIM.md "(the literature column is empty on all 26 rows)": the board shows '(/, /)', which the criterion says to ignore. Say "'/' on all 26 rows". Does not change a number.
2. CLAIM.md "classification 2RR, C, no mirroring | CA3, SE1 | TR": a paraphrase; the board's cell is '2RR, C, ∅ | CA3, SE1 | TR'. Quote it exactly. Does not change a number.
3. CLAIM.md "an independently written checker": true with respect to RobinX, but the checker was written by the lead agent and used by the search (only provenance/README.md says so). Must be disclosed in the claim sentence or directly under it. Does not change a number.
4. CLAIM.md "(built from source at commit 878bf2db...)": not confirmable from the build I ran (no git metadata); disclose as builder-stated. Does not change a number.
5. CLAIM.md "All 26 records are David Van Bulck's (simulated annealing, 2024)": supported by the board's Winner column and by the record files' metadata (all SA_..., 2024-01-01); for CON38 the history page is empty, so the 2024 date comes only from the record file's metadata. Does not change a number.
6. CON32/CON38 lower bound authors not named (credit, rule 13). Does not change a number.
7. PREREG.md fixes "data/object_list.csv (sha256 22f39ca4...)" but no such file is in claim/ and no file in claim/ has that hash; the panel cannot check the frozen object list. rows.csv plus SHA256SUMS identify the 26 objects, so nothing changes, but the gate should note the missing file. Does not change a number.
8. PREREG.md and provenance/README.md point to scans/2026-11-28-ttp-charlie and attempts/search, which are outside claim/ and were not read (by instruction). Provenance only. Does not change a number.
9. rows.csv `method` column and object `Remarks` describe search methods that the panel did not verify; mark them as contributor text, unverified, in packages. Does not change a number.
10. REPRODUCE.md: the Boost archive hash was not checked by me (no download); the commands I could run behaved as written. Does not change a number.
11. All hashes in rows.csv (object_sha256, instance_sha256) and fetch.json agree with SHA256SUMS and with my live re-fetch; URLs return 200; timestamps are consistent (fetch 21:33:12Z, PREREG frozen 21:39:30Z, claim files 21:40:14Z). No defect found that changes any number.

### Third-party files that must stay out of any package (SUBMIT.md "no third-party pages, PDFs or datasets copied in")

- data/board.html and data/hist/*.html (third-party pages; board.html also contains email-like strings);
- data/inst/*.xml (the repository's instance dataset) and data/rec/*.xml (David Van Bulck's record schedules; data/rec/CON32.xml also contains an absolute path with a private username in InstanceName);
- data/target_live.md is the bank's own text (not needed in a package).
Packages should carry URLs plus sha256 for these (the-record-we-beat: URL, fetch time, HTTP status, page sha256, extracted cell) and have verify-it-yourself fetch or ask for the instance file and check its sha256. code/records87_validate.txt (derived numbers and contributor names) may stay but is not needed.

## What the gate must disclose

1. The 26 rows are 26 separate claims reviewed together; each has its own verdict and scope; a row whose record moves to or below ours on the pre-filing re-fetch is withdrawn alone.
2. The independent checker was written by the claim's lead agent and served as the search's evaluator; independence from the claim rests on RobinX (third-party) and on the panel's own checkers, which agree on all 26.
3. RobinX accepts a duplicated game as feasible (confirmed by mutation test); duplicate-freeness rests on the Python checkers.
4. RobinX commit 878bf2db is as stated by its builder; not confirmed from the build's metadata.
5. CON32 and CON38 equal the board's Best LB by Fujiwara, Imahori, Matsui and Miyashiro (2006); optimality is read from that bound, not proved here.
6. PR grouping by family is the human's decision and deviates from one submission-id per PR; packages stay one row each.
7. data/object_list.csv named in PREREG.md is absent from claim/.
8. The board must be re-fetched once more immediately before filing (bank criterion clause; RUN.md 6-hour rule).

## Suggested confirmed_scope

For the batch (gate.md):

confirmed_scope: For each of the 26 classic TTP rows INCR10, INCR12, INCR14, INCR18, INCR20, INCR24, INCR26, INCR32, INCR38, LINE10, LINE12, LINE14, LINE20, LINE26, LINE32, LINE38, CIRC24, CIRC26, CIRC32, CIRC38, CON32, CON36, CON38, GAL32, GAL34 and GAL40 of the RobinX travel repository (classification '2RR, C, ∅ | CA3, SE1 | TR', Best UB literature '/'), the schedule in claim/object/ is a valid compact double round robin with at most three consecutive home or away games and no immediate rematch, whose total travel with each team starting and ending at home, computed identically by the RobinX validator and by two independent Python checkers, is strictly below the row's Best UB as fetched on 2026-12-02 at 21:33:12Z and re-fetched unchanged at 21:42:55Z, with CON32 (1344) and CON38 (1900) equal to the board's Best LB.

Per-row template for each package: "The schedule object/{instance}_{travel}.xml for the classic TTP row {instance} of the RobinX travel repository ('2RR, C, ∅ | CA3, SE1 | TR') is a valid compact double round robin with at most three consecutive home or away games and no immediate rematch, with total travel {travel} (each team starting and ending at home) as computed by the RobinX validator and by two independent Python checkers, strictly below the row's Best UB {record} (Best UB literature '/') as fetched on {fetch time}."

## Verdict

All 26 rows meet the bank's full success criterion literally and separately: each is a classic, non-Mirrored, open row on the live board; RobinX and two Python checkers (the claim's and mine) agree on validity and on the exact travel; every travel is strictly below min(Best UB, Best UB literature); the board was re-fetched and is unchanged. No number in the claim is wrong. The defects are wording, credit and process (bundling, checker provenance, RobinX duplicate weakness, missing object_list.csv), none of which changes a value; they must be disclosed by the gate and fixed in the packages as listed above, and packaging must be one row per package.

pass: true
