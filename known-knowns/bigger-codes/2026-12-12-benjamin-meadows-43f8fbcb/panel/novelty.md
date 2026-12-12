# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T21:57:37Z
note_2026-12-12: added by the packaging run, not by the reviewer. This verdict was written on the package text of 2026-12-12 before two changes made that day: (1) the table reading in README.md, RECORD.md and INDEX.csv was moved to the fetch of 2026-12-12T21:58:55Z (Last-Modified Sat, 12 Dec 2026 21:11:27 GMT; the A(26,6,11) cell unchanged at 12724, label Ali, to 42017, label Mo), with the 14:21:09Z reading kept in RECORD.md as an earlier reading, and the claims on the cell were re-read at 2026-12-12T21:59:23Z (unchanged); (2) how-we-built-it/logs/original-rr-seed4-run.log now holds the whole original stage-3 run (all 20000 rounds, ending `RESULT start 12717 best 12728 rounds 20000`) instead of its first 198 lines; its lines up to round 18662 are unchanged, and COMMANDS.md and HOW_WE_FOUND_IT.md were reworded to say so. The object, the programs, rebuild.sh and logs/rebuild-run.log did not change.

## Summary

The object object/A-26-6-11-12728words.txt holds 12728 valid words. That is more than every value I found or could derive for A(26,6,11) and its mirror cell A(26,6,15). The values I compared against: the live table (12724, label Ali), the three papers that touch the field, the public repositories and records named in the brief, every claim on this cell in the V3R1T4S repository (largest: 12727, pull request #1439), and every trivial derivation I tried (largest: 11466). It is also below the upper bound 42017. The package's credits for the other claims are accurate.

## Own checker (written before reading verify-it-yourself/)

I wrote my own checker from the definition before opening the claimant's checker; I never used the claimant's checker. It reads each line as an int with bit j = character j. It checks the length, the alphabet, the weight, distinctness, and the distance by two routes: (1) an exact test that no 9-subset of ones occurs in two words (for weight 11, distance < 6 if and only if the words share at least 9 ones); (2) a brute-force minimum over all 80994628 pairs. Mutation check: copies with a pair at distance 4, a word of wrong weight and a duplicated word were all rejected.

Output on the object:

```
words 12728 distinct 12728 line lengths [26]
min distance (brute) 6
errors none
canon sha256 e0743c667c585a51d208f4d7c9a85c505181badb378d94047ec10e60472b7704
```

File sha256 (shasum -a 256): 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161, which matches INDEX.csv. A separate C program on a Linux x86-64 machine also gave a brute-force minimum distance of 6 for the object.

## 1. The table

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-12T21:47:51Z: HTTP 200, Date: Sat, 12 Dec 2026 21:47:50 GMT, Last-Modified: Sat, 12 Dec 2026 21:11:27 GMT, Content-Length: 132946, sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2. This page is newer than the one in RECORD.md (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT), but the cell has not changed.

A(n,6,w) for n = 24 to 28 and w = 10 to 13 (lower-upper, label), as read from the page:

| n | w=10 | w=11 | w=12 | w=13 |
|---|---|---|---|---|
| 24 | 4301 Moe - 12186 | 5376 BHLÖ - 14682 | 5716 Mi - 15906 | (not listed, w > n/2) |
| 25 | 6600 BHLÖ - 19037 | 8761 Piv - 24630 | 9915 Piv - 30587 | (not listed) |
| 26 | 9025 Dz - 28893 | 12724 Ali - 42017 Mo | 15128 Sma - 50169 S | 16378 Piv - 61174 |
| 27 | 13338 Dz - 43529 | 19344 Ol - 66078 KKT | 24921 Hor - 84573 KKT | 28134 Hor - 91079 KKT |
| 28 | 19227 Hor - 63756 | 29484 Nu - 104230 KKT | 40237 JX - 142117 | 49510 JX - 164219 KKT |

In the page source, the cell is a table cell whose text is "12724" (a link to cwc/d6/a26.6.11.12724H), then the superscript "Ali", then "-42017", then the superscript "Mo". The table only has columns up to w = n/2, so A(26,6,15) has no cell of its own and equals this one by complement.

Notes in the d = 6 section that mention this cell: only the "polished group code" list, "A(26,6,11) ≥ 11660 g" (file i26.11). The Graham-Sloane note gives about C(26,11)/651 = 11868 for n = 26. Both are below 12728.

Reference entries for the labels: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes." and "Mo: B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195, show A(19,6,7) ≤ 519, A(22,6,11) ≤ 5033, A(26,6,11) ≤ 42017."

## 2. arXiv

- arXiv:2608.13906 (Echols): I read the abstract, the HTML and the PDF (HTTP 200). Table 1 has 124 entries. Its d = 6 entries are only for (n,w) = (20,8), (21,5), (22,8), (30,6), (34,6), (35,6), (43,5), (44,5), (54,5), (55,5), (56,5), (58,5), (59,5). It gives no value for A(26,6,11) or A(26,6,15).
- arXiv:2607.19550 (Lysenstoen): I read the abstract, the HTML and the PDF (HTTP 200). Its codes are for A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). The only mention of n = 26 is A(26,6,8). It gives no value for this cell.
- Newer papers: an arXiv full-text search for "constant weight codes", newest first, returned 93 results. I downloaded and searched the PDFs of the recent papers on lower bounds: arXiv:2611.24958 (thirteen improved codes with cyclic orbit certificates), arXiv:2610.24025 (prescribed-automorphism search; for n = 26 it mentions only A(26,6,9)) and arXiv:2612.10234 (codes with consecutive even distances). None of them gives a value for A(26,6,11) or A(26,6,15). From their titles, the other 2025-2026 results are not about lower bounds on binary constant-weight codes.

## 3. Other public sources

- github.com/DenysPiven/constant-weight-codes, codes/d6/ (contents API, HTTP 200): for this cell it holds a26.6.11.12723, a26.6.11.12724 (the masoud-al code) and a26.6.11.12727 (dated 2026-12-11; started from the table's 12724 code). The 12727 file, read in the table's hexadecimal convention, has the same word set as the object of #1439. Its 4 pull requests (all closed, by masoud-al) include #55, "Raise A(26,6,11) to 12724". Largest value: 12727.
- denyspiven.github.io/constant-weight-codes: data/table.json gives the cell as 12724 (Ali) - 42017 (Mo). data/records.json lists 12723, 12724 and 12727 for this cell. Largest: 12727.
- github.com/masoud-al: 27 public repositories. The relevant ones are forks of constant-weight-codes and V3R1T4S. In the constant-weight-codes fork, main has a26.6.11.12723 and branch record-a26-6-11-12724 has a26.6.11.12724. The V3R1T4S fork has four claim branches (the head of #1396 is one of them). Largest: 12724.
- github.com/AlexOnGidhup/improved-code-bounds: full tree (146 entries); no file for n = 26 with d = 6. Nothing for this cell.
- zenodo.org/records/24708014 (Carder, 2026-12-01): 16 files, fifteen codes. The only d = 6 cells are A(24,6,8), A(25,6,8), A(27,6,8), A(28,6,8), A(29,6,8), A(30,6,6) and A(49,6,6). Nothing for this cell.
- Zenodo search: my first two query URLs got HTTP 400 validation errors (my page-size parameter was above the limit). The third returned HTTP 200 but ranked unrelated records; none had a file or title for this cell. That search is therefore weak evidence. The other sources above cover the known places such codes are posted.
- GitHub repository search ("constant weight" codes, newest first, HTTP 200, 967 results): among the newest 100 results, no repository claims a value for A(26,6,11). The ones related to constant-weight codes cover other lengths or mirror the table.

## 4. V3R1T4S repository

- TROPHY_CASE.md on main: the only entry for this cell is row 12, A(26,6,11) ≥ 12222.
- known-knowns/constant-weight-codes/ and known-knowns/bigger-codes/ on main: I listed every object file in the recursive tree (14696 entries, not truncated). Only known-knowns/bigger-codes/codes/A26_6_11_12222.txt is for this cell.
- Searches "A(26,6,11)" and "A(26,6,15)" (search API, 7 results each, the same 7): #1276 (12335, closed), #1316 (12504, closed), #1364 (12544, closed), #1384 (12723, closed), #1396 (12724, open), #1425 (12726, open), #1439 (12727, open). Because the search index can lag, I also read the pulls API, newest first, three pages (300 pull requests, #1133 to #1444; #1444 was opened 2026-12-12T16:04:25Z). No claim on this cell is newer than #1439.

The claim files, each downloaded once from the head commit of its pull request and checked with my checker:

| PR | author | opened | state | file sha256 | my check | words shared with the object |
|---|---|---|---|---|---|---|
| #1396 | masoud-al | 2026-12-09T09:13:53Z | open | 641631525334a00fda7726254a1253bbf14630b6fd81e6c6b6585ee24edf18d7 | 12724 words, valid | 9097 in the table's hexadecimal convention (24 under the other bit order) |
| #1425 | Benjamin Meadows | 2026-12-11T00:09:24Z | open | 3156e8eddd55c515469a2bb3b9ad8d7121512b3ab5ad1abe43f1d3cc80bd1df7 | 12726 words, valid | 12510 as written (same convention) |
| #1439 | Denys Piven | 2026-12-12T11:11:56Z | open | 9bdf29dacdd50392b4c7f478d9b40cc7aee9fe6508443c263dd153700584f5a1 | 12727 words, valid | 25 as written; 9043 after reversing the coordinate order of one file |

Notes on the table:
- #1396 is a hexadecimal file. Its word set is identical to the table's a26.6.11.12724H (12724 of 12724 shared).
- #1439 is written with the opposite coordinate order to the object, which is why only 25 words are shared as written.
- #1364 (Denys Piven, opened 2026-12-07T20:39:27Z) and #1384 (Denys Piven, opened 2026-12-08T07:19:09Z) were both closed on 2026-12-10, at 08:53:46Z and 08:53:49Z, each with the comment "Superseded by #1396 (a larger code for the same cell)."

Credits check: the README and RECORD.md give the authors, open dates, sizes and states of #1364, #1384, #1396, #1425 and #1439 correctly. The package's credit to #1364 matches its description on two points: the first public observation that the hosted 12504 code is not maximal (word 001F003F), and the method (remove the code words that match a random coordinate pattern, then re-solve the region as a maximum independent set problem). In the README credits, #1364 and #1384 sit in the bullet that begins "Denys Piven", and RECORD.md names him as their author outright. I confirmed the non-maximality independently: my exhaustive count finds exactly one weight-11 word addable to the hosted 12504 code, and it is the word 001F003F in the table's convention.

The package says #1425's code is an earlier state of the same run. That is consistent with the files:
- the #1425 object's header reads `rr ... --seed 4 --rounds 9751`, and the object's header reads `--seed 4 --rounds 18662`;
- the git blob hashes, which I computed locally, of how-we-built-it/start-12717words.txt, rr.cpp, cwlib.hpp, cwbst.cpp, logs/original-rr-seed2-run.log and logs/original-tabu-runs.tsv match the same files in #1425's file list;
- rr.cpp uses --rounds only as the loop bound, and states that it uses no clock;
- both logs/original-rr-seed4-run.log and logs/rebuild-run.log show "IMPROVE round 9751 M 12726", then 16891 (12727) and 18662 (12728);
- the two codes share 12510 words.

## 5. Local lists

- refs-panel/known_bars.tsv, rows for 26-6-11 (none for 26-6-15): 12504, 12544, 12548, 12723, 12724 (#1396), 12724 (table, Ali), 12726 (#1425), 12727 (#1439). Largest: 12727.
- refs-panel/known_hashes.tsv, rows for 26-6-11/26-6-15: largest M = 12504 (the hosted a26.6.11.12504H itself). The object's canonical hash e0743c667c585a51d208f4d7c9a85c505181badb378d94047ec10e60472b7704 is not listed. Canonical hashes for the #1425, #1439 and table-12724 codes are not listed either. My canonical hash of the hosted 12504 code, read with the first hexadecimal digit as coordinate 0, does match the listed 040e3bc1... entry, which confirms that I computed hashes in the same convention as the list.

## 6. Derived codes

(a) Hosted neighbouring codes, each downloaded once (all HTTP 200) and each checked valid with my checker:

| hosted code | operation | best A(26,6,11) size |
|---|---|---|
| i25.10a (orbit file, 6600 words) | lengthen: append a 1 | 6600 |
| a25.6.11.8761H | lengthen: append a 0 | 8761 |
| a27.6.11.19344H | shorten on 0s, all 27 coordinates | 11466 (range 11440 to 11466) |
| a27.6.12.24921H | shorten on 1s, all 27 coordinates | 11076 (every coordinate) |

Two notes on the table: the orbit file's base words only give distance 6 when written character j is taken as point n-1-j (the same convention as the hexadecimal files), and every derived code passed my checker. Largest derived value: 11466.

(b) For each code, an exhaustive C program enumerated all 7726160 weight-11 words of length 26 on a Linux x86-64 machine and counted those at distance at least 6 from every code word.
- Positive controls: the object with one word removed gives exactly 1 addable word (the removed one), and the hosted 12504 code gives exactly 1 (001F003F).
- #1439 (12727 words): 0 addable words.
- #1425 (12726 words): 0 addable words.

Both codes are maximal, so neither gives 12728 or more by adding words. The table's 12724 code also has 0 addable words, and so does the object itself.

(c) Other trivial routes:
- the complement cell (same value by A(n,d,w) = A(n,d,n-w));
- the g-code 11660 and the Graham-Sloane average 11868;
- double shortening from n = 28, which is bounded above by the single shortenings from n = 27.

All are below 12724.

## Problems found

None in the claim. Process notes from my side:
- the Zenodo search needed three query URLs (two rejected with HTTP 400 because of my page-size parameter), and the result was unspecific;
- one stray request went to an unrelated arXiv URL before the arXiv search;
- the GitHub repository search was broad, not exact to this cell.

None of these affects the conclusion, because the named sources and the repository's full pull-request list were each read directly.

## Reasoning

The largest value I found anywhere for A(26,6,11) or A(26,6,15) is 12727 (pull request #1439, with the same code on its author's repository and site). The next values are 12726 (#1425, an earlier state of the claimant's own run) and 12724 (the table's lower bound, label Ali, the same code as #1396). Neither the papers nor the other public sources give any larger value. Lengthening and shortening the hosted neighbouring codes gives at most 11466. The 12727 and 12726 codes are maximal, so adding words to them gives nothing. M = 12728 is strictly greater than all of these and does not exceed the upper bound 42017.

pass: true
