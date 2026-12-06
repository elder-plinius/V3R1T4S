# NOVELTY review: claim/ (26 classic TTP schedules)
context: fresh subagent started for this claim only

Scope: is any of the 26 claimed travel values (claim/rows.csv) not new? I looked for a published or posted value at or below ours on each row, a stale or misread board, a mix-up with the Mirrored rows, and objects that are trivial edits of the posted record schedules. Work files are in panel/work-novelty/ (board.html, hist/, live/, gh_repo/, gh_repo_extra/, lit/, scan_repo.py, repo_scan.txt, trivial_edit.py, trivial_edit2.py and their outputs). Nothing under claim/ was modified.

## 1. Re-fetch of the board and history pages

- Board https://robinxval.ugent.be/RobinX/travelRepo.php: fetched 2026-12-02T21:41:23Z, HTTP 200, 288,265 bytes, **byte-identical** to claim/data/board.html (frozen 2026-12-02T21:33:12Z).
- 26 history pages (history.php?instanceFileName=TravelOptimization/Instances/{instance}.xml&repositoryName=TravelOptimization): fetched 21:41:23Z to 21:41:30Z, all HTTP 200, **all 26 byte-identical** to claim/data/hist/.
- The 26 instance files and the 26 posted record schedules (URLs from claim/data/fetch.json): re-fetched at about 21:57Z, **52 of 52 byte-identical** to claim/data/inst/ and claim/data/rec/.
- I re-evaluated the 26 objects and the 26 records with claim/code/ttp_check.py: every object is valid and gives exactly the claimed value, and every record gives exactly its Best UB.

Board rows (classic, 2RR, C, ∅ | CA3, SE1 | TR). On every one of the 26 rows the Best UB equals the claim's record value, the holder is David Van Bulck, and Best UB literature is "(/, /)". Every Best LB matches rows.csv. No board value is at or below ours.

History pages. Every solution entry on all 25 readable pages is strictly above ours. Lowest entries: INCR10 1570, INCR12 3008, INCR14 5528, INCR18 14856, INCR20 22994, INCR24 44884, INCR26 63536, INCR32 142592, INCR38 278322, LINE10 302, LINE12 512, LINE14 794, LINE20 2320, LINE26 5030, LINE32 8932, LINE38 14756, CIRC24 2958, CIRC26 3882, CIRC32 6862, CIRC38 11170, CON32 1358, CON36 1701, GAL32 119098, GAL34 142468, GAL40 240063. The GAL pages also carry the literature history: GAL32 Uthus et al. 136253, Langford 127488, Goerigk and Westphal 120021 and 119996, Abe and Imahori 119749, Hirano, Abe and Imahori 119665; GAL34 Goerigk, Hoshino, Kawarabayashi and Westphal 143298 is the lowest literature value; GAL40 Goerigk, Hoshino, Kawarabayashi and Westphal 241908, plus a Van Bulck SA 241829. Bound entries are the Best LBs.

**CON38 history page is broken.** The live page and the frozen copy are identical, and both end in a PHP fatal error: the server fails to load Solutions/CON38_UB_Fujiware.xml, a mistyped name. I recovered that entry from the RobinX GitHub backup (github.com/Robin-X/RobinX, master, last TravelOptimization commit 878bf2db on 2026-10-22, the commit the claim's validator was built from). The backup holds Bounds/CON38_UB_Fujiwara.xml with an upper bound of **1918** (Fujiwara, Imahori, Matsui, Miyashiro, 2007), also served live at robinxval.ugent.be/validator/Repository/TravelOptimization/Bounds/CON38_UB_Fujiwara.xml. That is above our 1900. Every other CON38 file in the backup is also above 1900: CON38_1913, SA_CON38_0_1915, CON38Sol_ModifiedCircle 1930, CON38Mirrored_Comp_NoLex_1912.

Full repository sweep. I downloaded every Bounds/ and Solutions/ file in the RobinX GitHub backup whose name contains one of the 26 instance names: 178 files, including mirrored-row files and unlinked files. I evaluated every schedule with the checker and read the stated objective of every bound or objective-only history file. The lowest upper-bound-type value per row is strictly above ours on all 26 rows (panel/work-novelty/repo_scan.txt). Unlinked files found this way: CON32_UB_Fujiwara 1359, CON38_UB_Fujiwara 1918, GAL32_UB_Trick 119665, GAL34_UB_Trick 143298, GAL40_UB_Trick 241908, and Zhao, Xiao and Xu (2022) schedules INCR12 3234, INCR18 15264, INCR24 45846, LINE12 538, CIRC24 3014. All are above ours. Recent RobinX commits from 2026 add only incomplete-TTP (I_*) and unconstrained files, nothing on these classic rows.

**Mirrored rows (checked so they are not mixed up).** All 26 objects name the classic instance (InstanceName CIRC24, ...), all 26 instance files are the classic ones (compact, no gameMode, URLs without _Mirrored), and their hashes match the live classic files.

A mirrored schedule is also a valid classic schedule, so I checked the mirrored rows' values against ours too:
- INCR, LINE, CIRC, GAL mirrored UBs are all far above ours.
- CON32_Mirrored 1348 and CON38_Mirrored 1912 (Van Bulck, Goossens) are below the classic-row records 1358 and 1913. I verified both files as valid classic schedules. So the classic CON32 and CON38 boards are slightly stale: the true best posted classic schedules are 1348 and 1912, not 1358 and 1913. Ours (1344 and 1900) are strictly below these too.
- CON36_Mirrored 1728 is above our 1699.

## 2. Literature and web search

Each source and what it says about these 26 rows. Every value at or near these rows that I found is listed; none is at or below ours.

- **Van Bulck, Yang, Goossens, Trick, "The TTP: An Overview", arXiv 2609.03612 (v1, 3 Sep 2026); read in full from the TeX source.** It gives no per-instance UB table and refers readers to the RobinX repository for the best known values. Relevant statements: LINE/INCR were introduced by Hoshino and Kawarabayashi and added to RobinX; Fujiwara et al.'s CD-TTP lower bound (4/3)n²-n, (4/3)n²-5/6n-1, (4/3)n²-2/3n is tight for n ≡ 1 mod 3, n ≤ 50, and their second algorithm is optimal for n ≡ 4 mod 6, n ≤ 50. That covers 22, 28, 34, 40, none of our CON rows (32, 36, 38). No values on our rows.
- **Michael Trick's challenge page https://mat.tepper.cmu.edu/TOURN/** (live, "Final Update: October 26, 2022", content kept in an HTML comment) and **Wayback copies** of 2018-06-17 and 2021-04-20. GAL32 best 119665 (Hirano, Abe, Imahori 2018); GAL34 143298 and GAL40 241908 (Goerigk, Hoshino, Kawarabayashi, Westphal 2013). The CIRC list stops at circ20 and the CON list at CON24. No LINE/INCR. Nothing at or below ours.
- **Hoshino and Kawarabayashi, "The Linear Distance TTP", AAAI 2012** (author copy sc7.pdf), and the **JAIR 45 (2012) version** (arXiv 1401.6049): read. They define LINE and INCR, solve only n = 4 and 6 (LINE6 84, INCR6 250), and pose "solve LINEn and INCRn for n ≥ 8" as an open problem. Their construction table covers n = 10 and 16 only (CONS, CIRC, NL, SUPER, GALAXY). No values on our rows.
- **Hoshino's other papers** (sc1 to sc13 on his Northeastern page; scanned): only GAL/NFL values, in sc12.
- **Goerigk, Hoshino, Kawarabayashi, Westphal, "Solving the TTP by packing three-vertex paths", AAAI 2014** (sc12.pdf, read). GAL34 145165 (phases 1-2), then 143298; GAL40 245052, then 241908. Both above ours (142383, 239345).
- **Langford, "An improved neighbourhood for the TTP", arXiv 1007.0501** (source read). GAL36/38/40 table; GAL40 258899. On the history pages: GAL32 127488, GAL34 162390 and 153530, GAL40 281082. All above ours.
- **Uthus, Riddle, Guesgen** (DFS*, ant colony optimization, GAL instances). Their GAL32/34/40 values 136253, 168721, 304689 (Trick page, history pages, RobinX *_Sol_Uthus.xml, which I checked: valid at exactly those values). No CIRC/CON values for 24 or more teams. I found no separate bounds page by them.
- **Goerigk and Westphal (2011-2012; Ann. Oper. Res. 2016)**: GAL32 120021 and 119996, GAL34 146982 and 147612, GAL40 247207 and 247017 (Trick, history pages). Above ours.
- **Westphal (2010)**: GAL34 147835, GAL40 249230. Above ours.
- **Imahori and coauthors.**
  - Hosoe and Imahori: GAL34 147742 and 146792, GAL40 249002.
  - Abe and Imahori: GAL32 119749.
  - Hirano, Abe and Imahori: GAL32 119665, plus the GAL30/GAL36 literature values on non-claimed rows.
  - Fujiwara, Imahori, Matsui, Miyashiro (CON): lower bounds 1344, 1692, 1900 (the board's Best LBs) and upper bounds CON32 1359 and CON38 1918 (RobinX Bounds files). The survey's ratio formulas give their construction as CON32 1369, CON36 about 1704 and CON38 1930. These equal the posted CON32/36/38 "ModifiedCircle" schedules (1369, 1703, 1930).
  - All above ours.
- **Frohner, Neumann, Raidl, EvoCOP 2020 preprint** (frohner-19d.pdf, read): CIRC/NL up to 18 or 20 teams.
- **Frohner, Gmys, Melab, Raidl, Talbi, "Parallel beam search for combinatorial optimization", ICPP Workshops 2022** (repositum version of record, read): instances NL10-16, CIRC10-20, NFL16-20, SUP14, GAL14. Up to 20 teams, no LINE/INCR. Their board wins are GAL12-20 and CIRC12-20, not our rows.
- **nfrohner/ttpbeam (GitHub)**: code and instances only (circ/galaxy/nl up to 20 teams), no posted values for our rows.
- **Zhao, Xiao, Xu, "Improved approximation algorithms for the TTP", MFCS 2022** (read): theory only, no experiments. Their posted RobinX schedules for n ≡ 0 mod 6 are INCR12 3234, INCR18 15264, INCR24 45846, LINE12 538, CIRC24 3014, all above ours. Their GitHub code JingyangZhao/TTP-3 has instance files only, no values for our rows; the binary was not run.
- **Zhao, Xiao, Xu, cycle-packing paper (arXiv 2404.10955, TCS 2025; source read)**: theory, no experiments.
- **Zhao and Xiao, "A matching-based algorithm for the TTP", AAAI 2025**: per the abstract it is about TTP-4 (at most four consecutive games), a different problem. Its "6.65% improvement on 9 instances" is not about these classic rows.
- **Devriesere, Van Bulck, Goossens, "The incomplete TTP", arXiv 2603.19754 (source read)**: only incomplete-variant 40-team instances (LINE40-10, GAL40-20, ...). A different problem; not our rows.
- **Other arXiv TTP papers 2010-2026**, listed through the arXiv API (22 papers with "traveling tournament" in the abstract). The approximation-ratio papers (TTP-2, bipartite, APX-hardness, 5-approximation) report no values on our rows.
- **Vergados, PhD thesis, Brown 2007** (Wayback copy, read): TTSA tables cover CON up to 24 and circ up to 20. Not our rows.
- **Van Hentenryck and Vergados; Anagnostopoulos et al. (TTSA)**: their values on the Trick page cover only CON up to 24 and CIRC up to 20.
- **Urrutia and Ribeiro (CON)**: CON UBs up to 24 on the Trick page. Their mirrored-CON lower bounds sit on the board's mirrored rows (CON32_M 1344, CON36_M 1728, CON38_M 1900). The CON36 mirrored optimum, 1728, is above our 1699.
- **Brandão and Pedroso**: LINE4-8 and INCR4-8 values (board) and the relaxed-TTP LINE10 file (non-compact, 370; invalid as a classic schedule). Nothing on our rows.
- **Van Bulck and Gianni (2019, CTSP + SA)**: INCR10 1612, INCR12 3398, INCR14 6488, INCR18 17278, INCR20 25672, LINE10 346, LINE12 584, LINE14 918, LINE20 2548 (history pages and files). Above ours.
- **Van Bulck and Cheung (2022)**: lower bounds only.
- **Theses**: B. M. Kim, TU Wien diploma thesis (ILS for TTP; NL and Galaxy16 only); Vergados (above).
- **GitHub.** Code search for INCR38, CIRC38 and CIRC26 found only RobinX copies (Vincent-Virtual/TTP_solver, rawunder/STASP_HonoursProject; same files as the RobinX backup) and instance copies (thomasWeise/moptipyapps). moptipyapps' table of optimal-value bounds repeats the RobinX LB/UB values, e.g. "circ38": (10108, 11170), "con38": (1900, 1913). A repository search for "traveling tournament problem" (60 most recently updated) was scanned. The repositories with result files (JingyangZhao/TTP-3, jhelgert/pyTTP, cmmw/Traveling-Tournament-Problem, LukasHassel/*, kristianverduin/*, Vincent-Virtual results spreadsheet with NL/CIRC/CON up to 16 teams, and others) hold no values on our rows. The code search for GAL34, CON36 and LINE32 was cut off by the GitHub rate limit.

Full texts I could not read:
- Fujiwara et al. (PATAT 2006 / LNCS 3867); their values were taken from the RobinX Bounds files and the survey's formulas.
- Frohner, Neumann, Pace, Raidl, Evolutionary Computation 31(3) 2023 (paywalled).
- Frohner's TU Wien dissertation 2023: downloaded, but its subset-font text could not be extracted with the tools available.
- Zhao and Xiao AAAI 2023 (LD-TTP EPTAS) and AAAI 2025 (TTP-4): the AAAI site blocked automated access; I have the abstracts only.
- Van Bulck and Goossens, EJOR 2023 (Benders, CON).
- Goerigk and Westphal, Ann. Oper. Res. 2016.
- Uthus et al. CPAIOR/GECCO 2009 and J. Sched. 2012.
- Urrutia and Ribeiro, DAM 2006.
- Hosoe/Abe/Hirano and Imahori papers (Japanese venues).
- Westphal 2010.
- Rasmussen and Trick 2009.
- Brandão and Pedroso 2014.

For all of these, the values those authors reported to Trick or RobinX were checked (above). None of these papers is about LINE/INCR rows at 10 or more teams, or about CIRC/CON rows at 24 or more teams, except as noted.

## 3. Trivial-edit check (objects vs posted record schedules claim/data/rec/{instance}.xml)

Columns:
- **identical to record (as labelled)**: games (home, away, slot) the object shares with the record. **differ from record** is the rest.
- **distance automorphisms**: team permutations that preserve the distance matrix, found by exhaustive backtracking.
  - INCR and GAL: identity only (INCR's increasing gaps make the reflection change distances).
  - LINE: identity and reflection.
  - CIRC: the 2n rotations and reflections.
  - CON: every permutation.
- **best identical over automorphisms x slot reversal x H/A swap**: the maximum shared games after applying any of those to the record.
- **lower bound on differing games under any team relabelling**: half of (the n x 2(n-1) home/away-pattern cells minus the maximum pattern agreement over all team permutations, found by the Hungarian method and maximised over the four slot-reversal/H-A-swap variants). A relabelled copy would agree in 100% of pattern cells.
- **record rounds reproduced**: object rounds, as sets of pairs, that equal some record round under the best automorphism. This tests for reshuffled rounds.
- **most games shared with any other posted schedule**: the maximum over every posted classic-valid schedule file for the instance in the RobinX backup.

| instance | games | identical to record (as labelled) | differ from record | distance automorphisms | best identical over automorphisms x slot reversal x H/A swap | lower bound on differing games under any team relabelling | record rounds reproduced | most games shared with any other posted schedule |
|---|---:|---:|---:|---|---:|---:|---:|---|
| INCR10 | 90 | 2 (2.2%) | 88 | 1 | 11 (12.2%) | 17 (19%) | 1 of 18 | 7 (INCR10_RTTP.xml, 1612) |
| INCR12 | 132 | 5 (3.8%) | 127 | 1 | 8 (6.1%) | 31 (23%) | 0 of 22 | 8 (INCR12_3234.xml, 3234) |
| INCR14 | 182 | 12 (6.6%) | 170 | 1 | 12 (6.6%) | 49 (27%) | 0 of 26 | 12 (INCR14_5528.xml, 5528) |
| INCR18 | 306 | 21 (6.9%) | 285 | 1 | 21 (6.9%) | 74 (24%) | 0 of 34 | 21 (INCR18_14856.xml, 14856) |
| INCR20 | 380 | 11 (2.9%) | 369 | 1 | 17 (4.5%) | 113 (30%) | 0 of 38 | 13 (INCR20_Sol_CTSP_SA.xml, 25672) |
| INCR24 | 552 | 9 (1.6%) | 543 | 1 | 12 (2.2%) | 177 (32%) | 0 of 46 | 16 (INCR24Sol_ModifiedCircle.xml, 56602) |
| INCR26 | 650 | 6 (0.9%) | 644 | 1 | 20 (3.1%) | 195 (30%) | 0 of 50 | 13 (INCR26Sol_ModifiedCircle.xml, 81866) |
| INCR32 | 992 | 24 (2.4%) | 968 | 1 | 24 (2.4%) | 303 (31%) | 0 of 62 | 24 (INCR32_142592.xml, 142592) |
| INCR38 | 1406 | 6 (0.4%) | 1400 | 1 | 21 (1.5%) | 397 (28%) | 0 of 74 | 24 (INCR38Sol_ModifiedCircle.xml, 336008) |
| LINE10 | 90 | 8 (8.9%) | 82 | 2 | 9 (10.0%) | 18 (20%) | 0 of 18 | 8 (LINE10_302.xml, 302) |
| LINE12 | 132 | 9 (6.8%) | 123 | 2 | 10 (7.6%) | 23 (17%) | 0 of 22 | 13 (LINE12_Sol_CTSP_SA.xml, 584) |
| LINE14 | 182 | 9 (4.9%) | 173 | 2 | 14 (7.7%) | 49 (27%) | 0 of 26 | 9 (LINE14_794.xml, 794) |
| LINE20 | 380 | 10 (2.6%) | 370 | 2 | 16 (4.2%) | 103 (27%) | 0 of 38 | 13 (LINE20_Mirrored_SolALNS.xml, 2824) |
| LINE26 | 650 | 11 (1.7%) | 639 | 2 | 22 (3.4%) | 174 (27%) | 0 of 50 | 13 (LINE26Sol_ModifiedCircle.xml, 6382) |
| LINE32 | 992 | 22 (2.2%) | 970 | 2 | 22 (2.2%) | 279 (28%) | 0 of 62 | 53 (LINE32Sol_ModifiedCircle.xml, 11234) |
| LINE38 | 1406 | 20 (1.4%) | 1386 | 2 | 20 (1.4%) | 383 (27%) | 0 of 74 | 102 (LINE38Sol_ModifiedCircle.xml, 17862) |
| CIRC24 | 552 | 13 (2.4%) | 539 | 48 | 23 (4.2%) | 175 (32%) | 0 of 46 | 19 (CIRC24_2980.xml, 2980) |
| CIRC26 | 650 | 8 (1.2%) | 642 | 52 | 95 (14.6%) | 172 (26%) | 1 of 50 | 16 (CIRC26_Mirrored_SolALNS.xml, 5542) |
| CIRC32 | 992 | 8 (0.8%) | 984 | 64 | 276 (27.8%) | 226 (23%) | 0 of 62 | 15 (CIRC32_Mirrored_SolALNS.xml, 10584) |
| CIRC38 | 1406 | 16 (1.1%) | 1390 | 76 | 411 (29.2%) | 313 (22%) | 6 of 74 | 16 (CIRC38_11176.xml, 11176) |
| CON32 | 992 | 22 (2.2%) | 970 | all (constant) | 22 (2.2%) | 195 (20%) | 0 of 62 | 22 (CON32_Mirrored_SolALNS.xml, 1571) |
| CON36 | 1260 | 20 (1.6%) | 1240 | all (constant) | 20 (1.6%) | 176 (14%) | 0 of 70 | 20 (CON36_1701.xml, 1701) |
| CON38 | 1406 | 23 (1.6%) | 1383 | all (constant) | 23 (1.6%) | 264 (19%) | 0 of 74 | 23 (CON38_1913.xml, 1913) |
| GAL32 | 992 | 14 (1.4%) | 978 | 1 | 22 (2.2%) | 255 (26%) | 0 of 62 | 14 (GAL32_119098.xml, 119098) |
| GAL34 | 1122 | 15 (1.3%) | 1107 | 1 | 15 (1.3%) | 301 (27%) | 0 of 66 | 18 (GAL34_Mirrored_SolALNS.xml, 279059) |
| GAL40 | 1560 | 26 (1.7%) | 1534 | 1 | 33 (2.1%) | 444 (28%) | 0 of 78 | 26 (GAL40_240063.xml, 240063) |

(The CON rows' automorphism column is "identity" in the count because every permutation preserves distances. Their relabelling test is the Hungarian column. Under the pattern-optimal relabelling the CON objects share only 49, 73 and 58 games with the record.)

Reading:
- As labelled, every object differs from its record in at least 91% of games (82 of 90 on LINE10 is the smallest share).
- Under any distance-preserving relabelling combined with slot reversal and/or a global home/away swap, the largest overlap is 411 of 1406 games (29%, CIRC38 under a rotation of the circle) and 276 of 992 (28%, CIRC32). Every other row is at or below 15%.
- No object reproduces more than 6 of the record's rounds, so these are not reshuffled rounds.
- No object shares more than 102 games with any other posted schedule (LINE38 vs the 2019 ModifiedCircle schedule, 7%).
- **No object is a relabelling, reflection, rotation, slot reversal or near-copy of the record or of any posted schedule.** The partial CIRC32/CIRC38 overlap under rotation reflects shared circle-sweep structure, not a copy: 71-72% of games still differ, and only 0 and 6 rounds coincide.

## 4. V3R1T4S check (github.com/elder-plinius/V3R1T4S, read-only)

- `gh search prs` / `gh search issues` for "TTP", "traveling tournament", "travelling tournament", "robinx-ttp", "RobinX", "GAL40", "CIRC" and "INCR" found no TTP claim. The RobinX hits are ITC2021 claims #1257/#1258 (a different target), and the CIRC hits are unrelated (AES circuits, Ramsey, meteor showers).
- A full listing of 1,277 PRs (numbers up to #1334, 2026-12-02) and 57 issues, grepped for ttp, tournament, robinx and travel, found only unrelated items (#1122 TimPassLib; Schutte tournament-dice #940/#816/#694; #371 tsunami).
- The upstream target file known-unknowns/optimization-benchmarks/robinx-ttp-traveling-tournament-ub.md (last changed 2026-10-29) is text-identical to claim/target.md apart from the id line the claim adds.
- No one has filed or reported a TTP result on these rows in V3R1T4S.

## 5. Verdict per row

For each row: ours / board record / lowest other value found anywhere (source). Every row is strictly below every published or posted value I found.

| row | ours | board record | closest other value found | verdict |
|---|---:|---:|---|---|
| INCR10 | 1520 | 1570 | 1570 (record); 1612 (Van Bulck, Gianni 2019) | new |
| INCR12 | 2976 | 3008 | 3008 (record); 3234 (Zhao, Xiao, Xu) | new |
| INCR14 | 5504 | 5528 | 5528 (record) | new |
| INCR18 | 14848 | 14856 | 14856 (record); 15264 (Zhao, Xiao, Xu) | new |
| INCR20 | 22944 | 22994 | 22994 (record) | new |
| INCR24 | 44856 | 44884 | 44884 (record); 45846 (Zhao, Xiao, Xu) | new |
| INCR26 | 63128 | 63536 | 63536 (record) | new |
| INCR32 | 142364 | 142592 | 142592 (record) | new |
| INCR38 | 275438 | 278322 | 278322 (record) | new |
| LINE10 | 300 | 302 | 302 (record); 346 (CTSP SA) | new |
| LINE12 | 510 | 512 | 512 (record); 538 (Zhao, Xiao, Xu) | new |
| LINE14 | 792 | 794 | 794 (record) | new |
| LINE20 | 2294 | 2320 | 2320 (record) | new |
| LINE26 | 4952 | 5030 | 5030 (record) | new |
| LINE32 | 8928 | 8932 | 8932 (record) | new |
| LINE38 | 14616 | 14756 | 14756 (record) | new |
| CIRC24 | 2936 | 2958 | 2958 (record); 2960, 2980 (Van Bulck SA); 3014 (Zhao, Xiao, Xu) | new |
| CIRC26 | 3812 | 3882 | 3882 (record) | new |
| CIRC32 | 6832 | 6862 | 6862 (record) | new |
| CIRC38 | 11094 | 11170 | 11170 (record) | new |
| CON32 | 1344 | 1358 | **1348** (CON32_Mirrored schedule, Van Bulck and Goossens, valid as classic); 1359 (Fujiwara et al.) | new; ours equals the Best LB 1344 |
| CON36 | 1699 | 1701 | 1701 (record); 1703 (ModifiedCircle, about Fujiwara's construction) | new |
| CON38 | 1900 | 1913 | **1912** (CON38_Mirrored schedule, Van Bulck and Goossens, valid as classic); 1915 (SA); 1918 (Fujiwara et al.) | new; ours equals the Best LB 1900 |
| GAL32 | 117302 | 119098 | 119098 (record); 119665 (Hirano, Abe, Imahori 2018) | new |
| GAL34 | 142383 | 142468 | 142468 (record); 143298 (Goerigk, Hoshino, Kawarabayashi, Westphal 2013) | new |
| GAL40 | 239345 | 240063 | 240063 (record); 241829 (Van Bulck SA); 241908 (Goerigk, Hoshino, Kawarabayashi, Westphal 2013) | new |

Notes for the claim text, none of which sinks a row:
- For CON32 and CON38 the best posted classic-valid schedules are the mirrored-row schedules 1348 and 1912, not the classic-row records 1358 and 1913. The margins are therefore 4 and 12, not 14 and 13.
- The CON38 history page is unreadable on the live site and in the frozen copy (a server error on the missing Fujiwara file). That entry, 1918, was recovered from the RobinX GitHub backup.

No row has a published or posted value at or below ours, and no object is a trivial edit of a published schedule.

pass: true
