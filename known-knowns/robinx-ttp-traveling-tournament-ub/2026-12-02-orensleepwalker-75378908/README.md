# Traveling Tournament Problem: INCR38 schedule below the board's best

## What
For each of the 26 classic TTP rows of the RobinX travel repository (classification '2RR, C, ∅ | CA3, SE1 | TR', Best UB literature '/'), separately, the schedule in object/ is a valid compact double round robin with at most three consecutive home or away games and no immediate rematch whose total travel, with each team starting and ending at home, computed identically by the RobinX validator and three independently written checkers, is strictly below the row's Best UB as fetched 2026-12-02 (unchanged at 22:27:51Z): INCR10 1520 (1570), INCR12 2976 (3008), INCR14 5504 (5528), INCR18 14848 (14856), INCR20 22944 (22994), INCR24 44856 (44884), INCR26 63128 (63536), INCR32 142364 (142592), INCR38 275438 (278322), LINE10 300 (302), LINE12 510 (512), LINE14 792 (794), LINE20 2294 (2320), LINE26 4952 (5030), LINE32 8928 (8932), LINE38 14616 (14756), CIRC24 2936 (2958), CIRC26 3812 (3882), CIRC32 6832 (6862), CIRC38 11094 (11170), CON32 1344 (1358; 1348 on the Mirrored row), CON36 1699 (1701), CON38 1900 (1913; 1912 on the Mirrored row), GAL32 117302 (119098), GAL34 142383 (142468), GAL40 239345 (240063); CON32 and CON38 equal the board's Best LB (Fujiwara, Imahori, Matsui and Miyashiro 2006); nothing else is confirmed about optimality.

This package carries the INCR38 row only (family INCR (teams on a line, increasing gaps)). The claim was reviewed as one batch of 26 rows, each meeting the criterion separately, and filed as 26 one-row packages; this one is in the INCR pull request together with INCR10, INCR12, INCR14, INCR18, INCR20, INCR24, INCR26, INCR32; each package can be accepted or rejected alone.

| instance | record (Best UB) | ours | below by | Best LB |
|---|---:|---:|---:|---:|
| INCR38 | 278322 | **275438** | 2884 | 249964 |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS (POSIX shell, curl, sha256sum, Python 3 standard library). It checks each schedule's sha256, downloads each instance file from the RobinX repository and checks its sha256, and runs verify-it-yourself/verify.py with the independent checker ttp_check.py: valid double round robin, at most three consecutive home or away games, no immediate rematch, travel with start and end at home, strictly below the record. For RobinX itself see RUN_IT_YOURSELF.md.

## Compared to
The RobinX TTP board fetched 2026-12-02T21:33:12Z and each instance's history page (hashes and links in the-record-we-beat/snapshot.md). 2884 below the records in total.

## Not claimed
Optimality of any schedule (except as read from the board's own Best LB where ours equals it); anything about the search methods beyond how-we-built-it/. The searches were exploratory and not preregistered; the plan fixing the objects and checks was frozen after them (how-we-built-it/PREREG.md). RobinX does not reject a schedule with a duplicated game, so validity also rests on the independent checker (panel/gate.md).

## Credits
Instances: Hoshino and Kawarabayashi (LINE, INCR), Uthus, Riddle and Guesgen (GAL), Urrutia and Ribeiro (CON), and the TTP literature (CIRC); board, history and the RobinX validator: David Van Bulck, Dries Goossens and colleagues (https://github.com/Robin-X/RobinX); the TTP: Easton, Nemhauser and Trick (2001). Records compared against: David Van Bulck (2024). Tools: OR-Tools CP-SAT, C++. Run by the V3R1T4S kit: Charlie (Antigravity; search), Claude Code (lead agent; checker, checks and claim), with three fresh reviewer subagents.
