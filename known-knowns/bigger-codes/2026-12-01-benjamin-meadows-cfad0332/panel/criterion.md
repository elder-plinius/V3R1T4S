# CRITERION verdict: constant-weight-codes, cell A(27,8,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:11:13Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T05:08:59Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id constant-weight-codes. A Python comparison of its `success_criterion` and `verification_method` against the two quoted lines of my brief (program in my scratch folder, cmp_bank.py) printed:
  - `success_criterion equal: True 582 582`
  - `verification_method equal: True 413 413`
- The criterion text used below is therefore the live bank text, character for character.

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

My script (mycheck.py in my scratch folder, standard-library Python run with `-I`) reads each 0/1 line as a Python int and asserts length 27, alphabet {0,1}, popcount == 8 for every word, all words distinct, and popcount(x ^ y) for all pairs. Output on object/A-27-8-8-780words.txt:

```
sha256 cfad0332cf30e421753a4f94db1c322e0174440268568cf1762784619de0d5f5
M 780 pairs 303810 min_distance 8 all weight 8 distinct True
PASS
```

Distance distribution from my own count: 8:90059, 10:20018, 12:161765, 14:19191, 16:12777 (matches the figures in RUN_IT_YOURSELF.md).

Mutation check of my checker: a copy with one 1 in word 1 moved one position gave `min_distance 6` and `FAIL`, so the checker can go red.

Only after this did I run the claimant's verify-it-yourself/check_cw.py; it also ends with `PASS` and the same distribution.

## 3. Brouwer table, cell and mirror

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-01T05:09:02Z: HTTP 200, 130741 bytes, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. That hash is identical to the one recorded in the-record-we-beat/RECORD.md, so the page had not changed since the claimant's fetch.
- Section "Bounds on A(n,8,w)", columns w = 5..13, row 27, column w = 8:
  `<td><a href="cwc/d8/a27.8.8.778H">778</a><sup>Mea</sup>-1252</td>`
- Lower bound 778, upper bound 1252. 780 > 778 (strict, margin 2) and 780 <= 1252.
- d = 8 is even.
- Mirror: A(27,8,8) = A(27,8,19). The table covers w <= n/2 only (columns stop at 13 for n = 27), so w = 19 is not a separate cell; the mirror is the same cell, and no other value for it exists in the table.
- Johnson bound computed independently (iterated, base A(m,8,4) = floor(m/4)): A(27,8,8) <= 1252, the same as the printed upper bound.
- The page's "Sources" text says unmarked upper bounds for n <= 28 come from Agrell, Vardy & Zeger, IEEE Trans. Inform. Theory 46 (2000) 2373-2395, as the package states.

## 4. arXiv values for the cell

- arXiv:2608.13906 (Echols), HTML v1, Table 1 row `| 27 | 8 | 8 | 769 | 775 | +6 |`: Echols' value for this cell is 775. 780 > 775.
- arXiv:2607.19550 (Lysenstøen): abstract and HTML text concern d = 6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)); no A(27,8,8) value found.
- Newer papers: one arXiv search for "constant weight codes" sorted newest first. Candidates after August 2026 that construct binary constant-weight codes: arXiv:2611.24958 (Iskandar; its Table 1 lists d = 4 and d = 6 cells only), arXiv:2611.03682 (Lin; A(n,8,8) for n in 32-39 only), arXiv:2610.24025 (Dzoba; d = 6 cells). None gives a value for A(27,8,8). This is a search-based check; a paper not indexed under that phrase could be missed, but the table, updated 30 Nov 2026 per the claimant's header record and containing entries from November 2026, still shows 778.

## 5. Package statements

- Scope sentence (first paragraph under "## What"): 780 distinct words, length 27, weight 8, minimum distance 8, mirror cell by complement, exceeds 778, does not exceed 1252, as recorded from the fetch at 2026-12-01T03:19:18Z. Each part was confirmed above. It claims nothing beyond the cell.
- "shares 714 of its 780 words with the start code": I fetched https://aeb.win.tue.nl/codes/cwc/d8/a27.8.8.778H once (HTTP 200, sha256 694f8a31fd4212b9d1f5243df089fefaab03b54c0b633790882f1a45e2fc6c37, matching RECORD.md and RUN_IT_YOURSELF.md). It holds 778 weight-8 words with minimum distance 8, and the intersection with the object is 714 words.
- CPU time: how-we-built-it/logs/original-runs.tsv lists 560.5 s and 248.2 s, total 808.7 s, consistent with "808.7" / "809 CPU seconds". Seeds 5021 and 5019 in chain.tsv match the log. I did not rerun the rebuild (outside the CRITERION role).
- Credits: the start code and the table's 778 entry both carry label Mea, which the page's reference list resolves to the same contributor who files this claim; the package says so plainly in "## Compared to" and "## Credits". The method's authors (Rosin, arXiv:2603.00174, confirmed as "Automated Discovery of Improved Constant Weight Binary Codes" by Christopher D. Rosin; Echols, arXiv:2608.13906) and the table maintainer (A. E. Brouwer) are credited; Lysenstøen is named as compared against.
- "## Not claimed" disclaims optimality, other cells, a new method, maximality, and table inclusion. Accurate.
- A grep of the package's .md/.txt/.csv/.sh/.py files for solved, first ever, breakthrough, world record, unprecedented, new record, best known, optimal found only the two negations ("Not an optimal code", "Not optimal").

## Problems found

- None material.
- Minor: HOW_WE_FOUND_IT.md ends with "The novelty review in panel/ reports its own check.", but the package has no panel/ folder at review time. This points to a file that is not there yet; it does not change any claim.

## Reasoning

The bank text matches the brief exactly. My independent all-pairs check confirms M = 780, weight 8, all distinct, minimum distance 8 for the object with the stated sha256. The live table at my fetch shows 778-1252 for the cell (mirror is the same cell); 780 is strictly above 778 and below the upper bound, which agrees with my Johnson bound. Echols lists 775, Lysenstøen nothing, and no newer arXiv paper I found lists a value for the cell. The package's checkable statements are true and its scope sentence claims only this.

pass: true
