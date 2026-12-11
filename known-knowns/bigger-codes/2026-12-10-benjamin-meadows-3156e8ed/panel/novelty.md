# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T11:48:07Z
note_2026-12-11: added by the packaging run, not by the reviewer. This verdict read Brouwer's table on 2026-12-10, when the A(26,6,11) cell read 12504 (Mea) to 42017 (Mo). At the 2026-12-11T00:00:15Z reading the cell reads 12724 (label Ali: Masoud Alipour, email 2026-12-10) to 42017, the size of the open claim #1396 that this verdict already compares against; the object's 12726 words exceed it by 2. README.md, RECORD.md, INDEX.csv, RUN_IT_YOURSELF.md, verify-it-yourself/ and HOW_WE_FOUND_IT.md were updated on that date for the new reading; the object, the programs, the logs and the rebuild did not change.

## Object and my own check

I wrote my own checker from the definition (cwtool.py in my scratch folder) before reading verify-it-yourself/. It reads the 0/1 rows (character j = bit j), checks length, alphabet, weight, distinctness, and finds every pair at distance below 6 by recording all 9-subsets of the ones of each word: two weight-11 words are at distance 4 or less exactly when they share 9 ones. A planted copy (one word moved to distance 2 from another) was rejected (16 colliding subsets), so the check can fail.

- object/A-26-6-11-12726words.txt: sha256 3156e8eddd55c515469a2bb3b9ad8d7121512b3ab5ad1abe43f1d3cc80bd1df7
- my checker: `M=12726 valid=True hash=83945045004bfa07ae7527ee513fcf300ec5a5c3ea96012aef61274650181756` (the hash is the sorted-word-set hash in the convention of the panel's known_hashes list)
- second route, my own C program run on a Linux x86-64 machine, with all pairs compared by popcount: `M=12726 pairs=80969175 wrong_weight=0 duplicates=0 pairs_below_6=0 min_distance=6`. Planted copy: `pairs_below_6=7 min_distance=2`.
- 12726 is not above the upper bound 42017.

## 1. Brouwer's table

Fetched once with curl at 2026-12-10T11:39:38Z: HTTP 200, Date `Thu, 10 Dec 2026 11:39:39 GMT`, Last-Modified `Tue, 08 Dec 2026 21:24:43 GMT`, Content-Length 132066, sha256 de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973. This is the same sha256, Last-Modified and ETag as in the-record-we-beat/RECORD.md.

The A(n,6,w) table for n = 24 to 28 and w = 10 to 13, read from the page:

| n | w=10 | w=11 | w=12 | w=13 |
|---|---|---|---|---|
| 24 | 4301 Moe - 12186 | 5376 BHLÖ - 14682 | 5716 Mi - 15906 | (column absent) |
| 25 | 6600 BHLÖ - 19037 | 8733 Cha - 24630 | 9910 Cha - 30587 | (column absent) |
| 26 | 9025 Dz - 28893 | **12504 Mea - 42017 Mo** | 15128 Sma - 50169 S | 16254 Cha - 61174 |
| 27 | 13338 Dz - 43529 | 19344 Ol - 66078 KKT | 24921 Hor - 84573 KKT | 28134 Hor - 91079 KKT |
| 28 | 19227 Hor - 63756 | 29484 Nu - 104230 KKT | 40237 JX - 142117 | 49510 JX - 164219 KKT |

The page source for the cell: `<td><a href="cwc/d6/a26.6.11.12504H">12504</a><sup>Mea</sup>-42017<sup>Mo</sup></td>`. The table lists w up to 14 only, so A(26,6,15) has no cell of its own; by complement it equals A(26,6,11). The d = 6 notes mention this cell once: "A(26,6,11) ≥ 11660 (g)" (i26.11), one of the polished group codes. Reference entries: "Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01)." and "Mo: B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195, show ... A(26,6,11) ≤ 42017." The Honkala relation in the notes gives A(26,6,11) ≥ A(28,8,12) = 4962, far below.

## 2. arXiv

- arXiv:2608.13906 (Echols). I parsed the HTML Table 1: 124 cells. Its d = 6 cells are (21,6,5), (43..59,6,5), (30,6,6), (34,6,6), (35,6,6), (20,6,8), (22,6,8). Its n = 26 cells all have d = 8 or 10. There is no value for A(26,6,11) or A(26,6,15).
- arXiv:2607.19550 (Lysenstoen). Its abstract and HTML give A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8) only, with no n = 26 cell.
- I ran an arXiv search for "constant-weight codes" and one for "constant weight codes", newest first. Each returned 93 results. These 2025-2026 papers give lower bounds: 2611.24958 (thirteen codes: n = 16, 20, 25, 29, 36-62, with no (26,6,11)), 2610.24025 (Dzoba: d = 6 cells with n = 27-29 only), 2611.03682 (kissing numbers, weight-8 d = 8 codes), 2603.00174 (Rosin: its n = 26 rows are d = 8 only) and 2608.13906 (above). None lists a value for A(26,6,11) or A(26,6,15). The other 2025-2026 hits are about upper bounds, nonbinary codes or other topics. One stray request to an arXiv URL (a mistyped search path) was also made; I discarded its output.

## 3. Other public sources

- github.com/DenysPiven/constant-weight-codes, codes/d6/ (API listing, 28 files). For this cell it holds a26.6.11.12723.txt and a26.6.11.12724.txt. I downloaded both once. The 12723 file is valid (my checker: M=12723 valid=True). The 12724 file has the same sha256 (641631525334a00f...) as the object of #1396. Its pull requests (4 in total): #55 "Raise A(26,6,11) to 12724" by masoud-al, merged 2026-12-09, and #64 for A(27,6,9).
- github.com/AlexOnGidhup/improved-code-bounds: codes/covering, codes/packing (A3_15_5, N_2_12_7, N_3_11_7) and codes/unconfirmed (DNA and ternary). It has no binary A(26,6,11) code.
- Zenodo record 24708014 (Carder, 2026-12-01): 15 codes, with d = 6 cells (24,6,8), (25,6,8), (27,6,8), (28,6,8), (29,6,8), (30,6,6), (49,6,6). Nothing for this cell.
- The one Zenodo search (`q="A(26,6,11)"`) returned HTTP 504 Gateway Time-out. Per the rules I did not retry it, so this search is unverified. The repository's criterion names only the table and arXiv, so this does not decide the verdict.
- The one GitHub repository search ("constant-weight codes") returned 31 repositories. I listed the file trees of the two candidates pushed recently that might hold d = 6 codes (thibaud360/constant-weight-codes, jboisclair1/binary-constant-weight-codes). Neither has a 26.6.11 or 26.6.15 file.

## 4. Claims in V3R1T4S

- TROPHY_CASE.md (main): row 12, A(26,6,11) ≥ 12222.
- known-knowns/bigger-codes/INDEX.csv (main): A(26,6,11) 12222 (codes/A26_6_11_12222.txt). The six December package folders on main are for A(26,8,9), A(27,12,11), A(30,10,10), A(29,10,10), A(25,4,6) and A(23,6,11). The ten known-knowns/constant-weight-codes folders are for other cells (mostly upper bounds).
- GitHub search for "A(26,6,11)" and for "A(26,6,15)": 5 results each, the same five. #1396 (open, 12724), #1384 (closed, 12723), #1364 (closed, 12544), #1316 (closed, 12504) and #1276 (closed, 12335). I also scanned all 553 open pull requests (6 pages of the pulls API). Only #1396 concerns this cell.
- #1396: masoud-al, opened 2026-12-09T09:13:53Z, open, draft. I downloaded its object once from its head branch: sha256 641631525334a00fda7726254a1253bbf14630b6fd81e6c6b6585ee24edf18d7, 12724 hex lines. My checker gives `M=12724 valid=True`, and the C pair check gives `pairs=80943726 ... pairs_below_6=0 min_distance=6`. It shares 9112 words with the object when both are read in the same convention (the hex value written as 26 binary digits is the written word, the convention in which the hosted 12504H file reproduces its listed hash 040e3bc1...). It shares 24 words under the other bit order.
- #1384: DenysPiven, opened 2026-12-08T07:19:09Z, closed 2026-12-10T08:53:49Z, comment "Superseded by #1396 (a larger code for the same cell)." 12723 words, from his own 12548-word code by iterated local search.
- #1364: DenysPiven, opened 2026-12-07T20:39:27Z, closed 2026-12-10T08:53:46Z, same comment. 12544 words. Its description states that the hosted 12504-word code is not maximal (the word 001F003F can be added). It describes a ruin-and-recreate search that removes the code words matching a random coordinate pattern and re-solves the region as a maximum independent set problem.
- The package's README and RECORD.md credit all three accurately (authors, dates, sizes, states, the 001F003F observation and the method). The package also says the object shares 10157 words with the hosted 12504-word code, and I confirmed 10157.

## 5. Local lists

- known_bars.tsv, rows for 26-6-11: 12504, 12544, 12548, 12723, 12724. The largest is **12724** (#1396). There are no rows for 26-6-15.
- known_hashes.tsv: 195 rows for 26-6-11/26-6-15. The largest M is 12504 (hash 040e3bc1..., which matches my hash of the hosted file). The object's hash 83945045... is **not listed**. Neither hash of the #1396 code (4816eef0... or d02b7c4d...) is listed either.

## 6. Derived codes

(a) I downloaded each of the hosted codes once and checked each with my checker:
- i25.10a (orbit file; expanded to 6600 words, valid when its rows are read in reversed coordinate order). Appending a 1 gives a valid A(26,6,11) code of **6600**.
- a25.6.11.8733H (valid). Appending a 0 gives **8733**.
- a27.6.11.19344H (valid). Keeping the words with 0 at one coordinate and deleting it gives 11440 to 11466 over the 27 coordinates, so at most **11466**.
- a27.6.12.24921H (valid). Keeping the words with 1 at one coordinate gives **11076** at every coordinate.
- The complement cells give the same numbers by symmetry.

(b) The 12724-word code of #1396: the C program enumerated all 7726160 weight-11 words and found **0 addable words**, so the code is maximal and gives nothing more trivially. I tested the counter in both directions. With one word removed from the object, it finds exactly that word as addable. On the hosted 12504-word code it finds exactly 1 addable word, 001F003F, matching #1364.

(c) Other derivations:
- The DenysPiven 12723-word code has 0 addable words.
- The object itself has 0 addable words.
- The hosted 12504 code plus its one addable word gives 12505.
- The polished group code i26.11 gives 11660.
- The Honkala relation gives 4962.
- Putting an n = 25 weight-11 code beside an n = 25 weight-10 code needs cross distances of 5 between them, so it is not a trivial derivation.

The largest derived value is 12505.

## Problems found

None that affect novelty. The Zenodo search timed out (HTTP 504) and was not retried. This leaves one supplementary source unverified, but it is not part of the repository's criterion.

## Reasoning

The largest value I found for A(26,6,11) or A(26,6,15) in any source is 12724: the open claim #1396, hosted identically in the DenysPiven repository. That code is valid and maximal. The table gives 12504, and neither the named papers nor the newer arXiv papers list the cell. The hosted neighbour codes give at most 11466 by shortening or lengthening. The object has 12726 words, validated by two of my own methods. It is strictly greater than every value found or derived (by 2 over #1396), it is not a superset of any known code (it shares 9112 words with #1396 and 10157 with the hosted code), and it does not exceed the upper bound 42017.

pass: true
