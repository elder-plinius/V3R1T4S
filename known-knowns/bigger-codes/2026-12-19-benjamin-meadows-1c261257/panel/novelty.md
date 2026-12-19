# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-19T21:24:29Z

## Own check of the object (written before reading verify-it-yourself/)

My own Python checker (standard library, words as ints, bit j = character j) on object/A-26-6-11-12750words.txt: `M 12750 mindist 6` (weights all 11, all distinct, all 81274875 pairs compared). Mutation checks of that checker: a planted distance-4 pair in the last two words gave `4`; a word of weight 12 was rejected (`wrong weight`); a duplicated word was rejected (`duplicate`). Only afterwards I ran the claimant's verify-it-yourself/check_cw.py, which also printed `PASS` (margin 26). Canonical hash of the object (definition of the local hash list): `68ffaf86a557530ecb94a84f6356c3813fce789c9150532a9e45bf8f35f0e8b5`.

## 1. Brouwer's table

One curl request at 2026-12-19T20:43:56Z: HTTP 200, Date `Sat, 19 Dec 2026 20:43:56 GMT`, Last-Modified `Sat, 19 Dec 2026 14:10:04 GMT`, Content-Length 133775, sha256 `b8be30a89af2dc1690d91407935b800d234400475881efe62bf1b2f3a9dae07d` (the same page sha256 as in the-record-we-beat/RECORD.md).

A(n,6,w) lower bounds (label), n = 24 to 28, w = 10 to 13 (upper bounds after the dash):

| n | w=10 | w=11 | w=12 | w=13 |
|---|---|---|---|---|
| 24 | 4301 Moe -12186 | 5376 BHLÖ -14682 | 5716 Mi -15906 | (not listed, w > n/2) |
| 25 | 6600 BHLÖ -19037 | 8761 Piv -24630 | 9915 Piv -30587 | (w > n/2) |
| 26 | 9025 Dz -28893 | **12724 Ali -42017 Mo** | 15128 Sma -50169 S | 16378 Piv -61174 |
| 27 | 13338 Dz -43529 | 19344 Ol -66078 KKT | 24921 Hor -84573 KKT | 28134 Hor -91079 KKT |
| 28 | 19227 Hor -63756 | 29484 Nu -104230 KKT | 40237 JX -142117 | 49510 JX -164219 KKT |

Cell source: `<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`. The table lists only w <= n/2, so the mirror cell A(26,6,15) is this same cell. Label entries: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."; "Mo: B. Mounits, T. Etzion & S. Litsyn, ... Advances of Math. in Communications 1 (2007) 173-195, show ... A(26,6,11) <= 42017." The d = 6 notes mention this cell only as the group code A(26,6,11) >= 11660 (g, file i26.11); nothing larger.

## 2. Papers

- arXiv:2608.13906 (Echols, Table 1, 124 cells): no row for A(26,6,11) or A(26,6,15) (the only n = 26 row is A(26,8,11)).
- arXiv:2607.19550 (Lysenstoen): no value for A(26,6,11)/A(26,6,15); n = 26 appears only for A(26,6,8).
- One arXiv API search (title/abstract "constant weight"/"constant-weight", newest first), 2025 to 2026-12-17. Papers with binary constant-weight lower bounds, each read: 2611.24958 (Iskandar, thirteen cyclic-orbit codes), 2610.24025 (Dzoba, prescribed automorphisms: A(27,6,11) >= 19305, A(27,6,12) >= 24804, both below the hosted 19344 and 24921 codes used in step 6), 2603.00174 (Rosin), plus 2612.26472 and 2610.10973. None gives a value for A(26,6,11) or A(26,6,15).

## 3. Other public sources

- DenysPiven/constant-weight-codes, codes/d6/: for this cell a26.6.11.12723, .12724, .12726, .12727 and .12741 (nothing larger); latest commit 2026-12-19T10:51:27Z "Sync table from Brouwer's page"; the 2026-12-17 commit adds "V3R1T4S codes A(26,6,11) >= 12741". Its 4 pull requests (all by masoud-al, closed) include #55 "Raise A(26,6,11) to 12724". The site's data/records.json lists the same five sizes (largest 12741, author Benjamin Meadows, linked to V3R1T4S #1460); data/table.json gives 12724 Ali - 42017 Mo.
- The 12741-word file (sha256 `79194d09b6839ec5b75fdf23af7ce42f4f9fc83ff97fd9c718c81671d78e664b`): 12741 distinct words, min distance 6; reading each hex integer with bit j = coordinate j it is exactly the word set of #1460 (`True`); read the other way round, 29 words in common. The object shares 12220 words with it. This matches the package's statement.
- masoud-al: repositories constant-weight-codes (fork; codes/d6 holds only a26.6.11.12723 for this cell) and V3R1T4S (fork; branches claim/2026-12-14-masoud-al-* are A(26,6,12) >= 15131 and A(27,6,9) >= 8328). Nothing for this cell above 12724.
- verifyhash/coding-theory-records: 28 release folders; the only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879. Nothing for this cell.
- Zenodo (one search, 12 hits): nothing for this cell; the 2026-12-19 record "94 published improvements" (Porto) was opened: its zip lists 77 entries, none for A(26,6,11)/A(26,6,15).
- GitHub code search `"A(26,6,11)"` outside V3R1T4S: 18 results, all copies of Brouwer's page, source lists or templates; no code for this cell.

## 4. V3R1T4S repository

- Main branch: TROPHY_CASE.md row 12 is A(26,6,11) >= 12222. known-knowns/bigger-codes/codes/ holds A26_6_11_12222.txt. The INDEX.csv of every claim folder under known-knowns/bigger-codes/ and known-knowns/constant-weight-codes/ was read (40 folders): this cell appears only in 2026-12-10-benjamin-meadows-3156e8ed (12726) and 2026-12-13-benjamin-meadows-5c2342dc (12741).
- Search `"A(26,6,11)"` (11 PRs) and `"A(26,6,15)"` (10 PRs): the ten claims below, plus #1509 (an A(28,8,11) claim that only mentions #1364/#1460). No claim on this cell above 12741 and none opened after #1460.

| PR | author | state | opened | closed / merged | size |
|---|---|---|---|---|---|
| 1276 | Benjamin Meadows | closed, draft | 2026-11-28 | closed 2026-12-02 | 12335 |
| 1316 | Benjamin Meadows | closed, draft | 2026-12-01 | closed 2026-12-03 | 12504 |
| 1364 | Denys Piven | closed, draft | 2026-12-07 | closed 2026-12-10 | 12544 |
| 1384 | Denys Piven | closed, draft | 2026-12-08 | closed 2026-12-10 | 12723 |
| 1396 | masoud-al | open, draft | 2026-12-09 | - | 12724 |
| 1425 | Benjamin Meadows | merged | 2026-12-11 | merged 2026-12-14T13:41:56Z | 12726 |
| 1439 | Denys Piven | closed, draft | 2026-12-12 | closed 2026-12-17T23:33:44Z | 12727 |
| 1445 | Benjamin Meadows | closed, draft | 2026-12-12 | closed 2026-12-13 | 12728 |
| 1448 | Benjamin Meadows | closed, draft | 2026-12-13 | closed 2026-12-14 | 12729 |
| 1460 | Benjamin Meadows | merged | 2026-12-14 | merged 2026-12-16T13:06:03Z | 12741 |

Object files downloaded once each and checked with my own checker:

| claim | file sha256 | words | min distance | shared with object (same order / one reversed) |
|---|---|---|---|---|
| #1396 (head branch, hex) | 641631525334a00f... | 12724 | 6 | 9032 / 24 |
| #1439 (head branch) | 9bdf29dacdd50392... | 12727 | 6 | 26 / 8982 |
| #1460 (main) | 5c2342dce5c2c8fb... | 12741 | 6 | 12220 / 29 |

The #1396 code has the same 12724 words as the hosted a26.6.11.12724H (sha256 `b83cad4c...`, 12724 shared). Every share figure in the package (12220, 9032, 8982 after reordering, and 26 as written) matches mine.

Credits: the authors, dates, sizes and states the package gives for #1276 to #1460 match the API records. The #1364 body says the hosted 12504-word code "is not maximal: the word 001F003F ... which gives 12505", and describes ruin and recreate (remove the code words matching a random coordinate pattern, re-solve as a maximum independent set). The package credits both points correctly. The #1439 body says it started from the table's 12724-word code with an iterated local search, and its closing comment is "Closing: superseded by #1460 (A(26,6,11) >= 12741).". Both match the package.

Start code consistency: how-we-built-it/start-12741words.txt has sha256 `5c2342dc...`, the same file as the #1460 object on main (same word list, `True`). rebuild.sh pins that sha256. The four original logs start at `start M 12741`, `12742`, `12745`, `12746` and end with `RESULT ... best 12742`, `12745`, `12746`, `12750`, which agrees with HOW_WE_FOUND_IT.md and COMMANDS.md. logs/rebuild-run.log ends with `equals the object, byte for byte` and `PASS`.

## 5. Local lists

known_bars.tsv, cell 26-6-11: largest value 12729 (#1448); the list also holds 12504, 12544, 12548, 12723, 12724 (two rows), 12726, 12727 and 12728. known_hashes.tsv: 195 rows for the cell, largest M 12504. The object's hash `68ffaf86...` is not listed, and neither are the hashes of #1460, #1439 or the 12724 code (the list predates them).

## 6. Derived codes (own exhaustive C program over all 7726160 weight-11 words, run on a Linux x86-64 machine)

The program marks the distance-0/2/4 neighbourhood of each code word, counts the weight-11 words that could be added ("free"), then fills greedily. Mutation check: a copy of the object with its last word moved to distance 4 from another word gave `rejected_conflict 1`, and `free 1` (the removed word). The orbit files were expanded with each representative read most significant digit first (this gives 6600 and 11660 words at min distance 6; the other reading does not).

| derived A(26,6,11) code | size | free words | after greedy fill |
|---|---|---|---|
| A(25,6,10) i25.10a (6600) + appended 1 | 6600 | 528552 | 11768 |
| A(25,6,11) 8761H + appended 0 | 8761 | 244566 | 12284 |
| union of the two lengthenings (8761 kept first, conflicts dropped) | 9255 | 98175 | 12094 |
| A(27,6,11) 19344H shortened (value 0), all 27 coordinates | max 11466 | max 416 | max 11466 |
| A(27,6,12) 24921H shortened (value 1), all 27 coordinates | max 11076 | 0 | max 11076 |
| group code i26.11 (11660) | 11660 | 2500 | 12184 |
| hosted 12504H (fetched sha256 3a9312aa...) | 12504 | 1 | 12505 |
| hosted 12724H / #1396 | 12724 | 0 | 12724 |
| #1439 | 12727 | 0 | 12727 |
| (b) #1460 | 12741 | **0** | 12741 |
| object | 12750 | 0 | 12750 |

(b) No weight-11 word can be added to the 12741-word code of #1460 (free = 0, it is maximal), so it gives no code of 12750 or more trivially. The one free word of 12504H is the #1364 word (ones at coordinates 0-5 and 16-20 in that convention). The largest trivially derived value is 12741.

## Problems found

None that affect novelty. Minor wording: README.md says Echols and Lysenstoen "list no value for this cell above 12504". In fact neither paper lists any value for this cell; the statement is true but less exact than it could be. Side finding: the object is maximal (no weight-11 word can be added), which the package leaves unchecked.

## Reasoning

The largest value found for A(26,6,11)/A(26,6,15) in the table (12724), the papers (none), the other public sources (12741, a copy of #1460), the repository's claims (12741, #1460, merged) and all trivial derivations (at most 12741) is 12741. M = 12750 is strictly greater than every one of these and below the upper bound 42017. The package's account of the earlier claims and of its start code is accurate.

pass: true
