---
role: criterion
pass: true
date: 2026-12-25
confirmed_scope: Main win, one cell only: object/A307163_n21.txt is a diagonal Latin square of order 21 with 7 intercalates, so A307163(21) <= 7, which strictly improves the live best upper bound A307163(21) <= 11 given by the OEIS A307163 comment, the OEIS proving list a307163_4.txt and Eduard I. Vatutin's live proving list (all re-fetched by this skeptic on 2026-12-25 at 15:55:51Z-15:55:53Z); this is not an exact value or lower bound for A307163(21), and no other cell is claimed.
---

# Skeptic 3 (CRITERION): diagonal-latin-square-spectra-vatutin, main win, cell A307163(21)

context: fresh, independent Grok Bot skeptic context (CRITERION role), started separately from the session that built the package and from the other panel skeptics; it read only the V3R1T4S kit and problem files and this claim package, re-fetched the live OEIS A307163 entry, the OEIS proving list and Vatutin's live proving list itself, and re-counted the object with its own code.

confirmed_scope: Main win, one cell only: object/A307163_n21.txt is a diagonal Latin square of order 21 with 7 intercalates, so A307163(21) <= 7, which strictly improves the live best upper bound A307163(21) <= 11 given by the OEIS A307163 comment, the OEIS proving list a307163_4.txt and Eduard I. Vatutin's live proving list (all re-fetched by this skeptic on 2026-12-25 at 15:55:51Z-15:55:53Z); this is not an exact value or lower bound for A307163(21), and no other cell is claimed.

## Sources read

- kit/RULES.md, kit/RUN.md (step 6, CRITERION), kit/SUBMIT.md section 1, kit/check_run.py (kv parsing and check_panel).
- known-unknowns/record-tables/diagonal-latin-square-spectra-vatutin.md, read in full.
- This package only: README.md, INDEX.csv, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md, the-record-we-beat/TABLE_SNAPSHOT.md, how-we-built-it/ (BUILD.md, controls, logs, search source), verify-it-yourself/, SHA256SUMS, object/A307163_n21.txt.
- Live sources fetched by this skeptic, one plain GET each, User-Agent "V3R1T4S-research-agent", all HTTP 200:
  - https://oeis.org/search?q=id:A307163&fmt=text (Date Fri, 25 Dec 2026 15:55:51 GMT; sha256 2457ffb4bd83912ab90d9d5e0bad16745352b7faf87f8863d5be21c507a0b2ff)
  - https://oeis.org/A307163/a307163_4.txt (Date Fri, 25 Dec 2026 15:55:51 GMT; sha256 db8760e09ef5e3901db73debf0f1fa859f963f40c5f402384856da68a8c4a9f8)
  - https://evatutin.narod.ru/A307163_proving_list.txt (Date Fri, 25 Dec 2026 15:55:53 GMT; last-modified Sat, 14 Nov 2026 08:33:22 GMT; sha256 cf278765ce9954397c85ce36930196206b4e961bfe29a51f63a5d1354ee7eacf)
  - https://oeis.org/history?seq=A307163 (Date Fri, 25 Dec 2026 15:55:54 GMT)
- These sha256 values equal those recorded in the-record-we-beat/TABLE_SNAPSHOT.md, so the sources have not moved since the package's 15:47Z fetch.

## 1. Problem specification: PASS

- A307163 is one of the sequences listed in the problem, "Min intercalates in a DLS (A307163)". The direction is fewer. Order 21 is inside n = 10..28 and is an open bound, not one of the exact-zero cells (n = 10..15, 17, 19, 20, 23, 25).
- Definition used: OEIS A307163 says "An intercalate is a 2 X 2 subsquare of a Latin square", and the problem says a diagonal Latin square "has both main diagonals as transversals".
- This skeptic's own checker (written independently of the package verifiers) confirmed that object/A307163_n21.txt is 21 x 21, uses only symbols 0..20, and that every row, every column, the main diagonal and the anti-diagonal are permutations of 0..20. No errors.
- Intercalate count by two independent methods in that checker: enumeration over row pairs and column pairs of 2 x 2 Latin subsquares gave 7; the symbol-position test over row pairs and symbol pairs gave 7. Locations (0-based): (rows 3,9; cols 8,11), (3,10; 9,13), (6,17; 3,20), (9,13; 2,19), (14,19; 2,8), (17,18; 3,17), (19,20; 4,14).
- Object sha256 89495f43815acdc2f4b1aa6d79f5366192e7dd914d3b946ac948d025a93bded8, matching INDEX.csv.
- Live bounds:
- OEIS A307163 comment (revision %I A307163 #77 Jan 05 2026): "a(21) <= 11".
- OEIS A307163/a307163_4.txt, line 286: "n=21, a(21)<=11".
- Vatutin's live proving list, line 286: "n=21, a(21)<=11".
- Best posted bound: 11. The object has 7, and 7 < 11.
- The baseline square how-we-built-it/controls/vatutin_proving_list_n21_11.txt matches the square posted under that header in the live Vatutin list entry for entry, and this skeptic's checker counts it as a diagonal Latin square with 11 intercalates, consistent with its header. So this is the main win, not partial win p1 (no recount error in Vatutin's list).
- Strict improvement: 7 < 11.
- The README discloses that a longer 45-second rerun of the same seed reached a 6-intercalate square. That square is not in this package and is not claimed; the claim judged here is the 7-intercalate object only.

## 2. Rule 4, one object / one cell: PASS

- INDEX.csv has a header and exactly 1 data row, for A307163(21), value 7, table value 11.
- object/ contains exactly 1 file, object/A307163_n21.txt.
- README.md "## What" says "Claimed scope (one cell only)", and "## Not claimed" says no other cell of A307163 and no cell of A287645, A287647, A287648 or A357514 is claimed, and that this package claims only A307163(21) <= 7. It also disclaims an exact value and a lower bound.

## 3. Submission id: PASS

- Folder name 2026-12-25-jawfish5-gif-89495f43 = 2026-12-25 + jawfish5-gif + 89495f43. The first 8 hex digits of the object sha256 are 89495f43. They match. The UTC date of the claim is 2026-12-25.

## 4. Files, cleanliness, attribution: PASS

- Present: README.md (sections What, Check it yourself, Compared to, Not claimed, Credits, AI disclosure), RUN_IT_YOURSELF.md, INDEX.csv, object/, verify-it-yourself/ (C and Python checkers, run_checks.sh, RECEIPTS.md), how-we-built-it/, HOW_WE_FOUND_IT.md (marked "contributor text, unverified"), the-record-we-beat/TABLE_SNAPSHOT.md, panel/, SHA256SUMS.
- SHA256SUMS verifies (all OK) and lists every file except itself.
- No hidden files, no __pycache__, no .pyc, no compiled binaries, no symlinks; every file is text.
- Credit line: "jawfish5-gif, with AI assistance from Grok Bot (Newton)", in Credits and in the AI disclosure. Vatutin and OEIS are credited with links.
- A case-insensitive search for underlying model or provider names found none. No absolute paths, usernames or emails were found.
- On a copy outside the package, bash verify-it-yourself/run_checks.sh exited 0 with last line PASS and left the copy clean.
- kit/check_run.py --package on a copy reported only the panel files and gate.md as missing, which is expected while the panel is in progress; no leak, size or required-file problem.

## Nits (not blocking)

- how-we-built-it/ has no PREREG.md; BUILD.md says none was written before the search. This is a packaging gap, not a criterion failure.

## Verdict

pass: true
