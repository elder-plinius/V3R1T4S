# NOVELTY verdict: constant-weight-codes, cell A(28,8,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T17:44:43Z

## Own checker, written first

I wrote my own checker from the definition (cwlib.py in my scratch folder) before opening anything in verify-it-yourself/. I did not read the claimant's checker at all; this role did not need it. The checker reads 0/1 rows or the table's `$BASE=16` rows (hexadecimal number written in binary, padded on the left to n digits), stores each word as an int with bit j = character j, and checks the weight of every word, that all words are distinct, and the distance of every pair. Planted-bug copies of the object were all rejected: a word moved to distance 4 from another (min_distance 4, valid False), a duplicated word (distinct False) and a word with one bit flipped (bad_weight 1).

Object: `shasum -a 256 object/A-28-8-12-4965words.txt` gives `65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220`. My checker printed:

```
A-28-8-12-4965words.txt {'M': 4965, 'bad_weight': 0, 'distinct': True, 'min_distance': 8, 'valid': True} sethash aa9858f53eff6cd890e0172afd108fd63fc8f68fdba90f37e5173c2345670d4c
pairs 12323130, distance histogram [(8, 625887), (10, 664727), (12, 4379780), (14, 2007558), (16, 3815347), (18, 467764), (20, 359084), (22, 143), (24, 2840)]
```

## 1. Brouwer's table

The page was fetched once with curl at 2026-12-18T17:35:29Z (headers and body are in my scratch folder).

- HTTP 200; Date `Fri, 18 Dec 2026 17:35:30 GMT`; Last-Modified `Fri, 18 Dec 2026 15:22:49 GMT`; Content-Length 133747; ETag `"20a73-662ea14b47885"`.
- sha256 `e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2`. This is identical to the sha256 in the-record-we-beat/RECORD.md, so the page has not changed since the claimant read it.

Section "Bounds on A(n,8,w)", rows n = 26 to 28, columns w = 11 to 13, as the page gives them:

| n | w=11 | w=12 | w=13 |
|---|---|---|---|
| 26 | 2049 Mea - 5208 KT | 3108 Šim - 6741 S | 3588 sb - 7080 S |
| 27 | 2515 Fra - 7754 KT | 3399 Fra - 10460 KT | 4094 Nu - 11897 KKT |
| 28 | 3842 Fra - 11896 KT | **4962 Pl - 17008 KT** | 6848 g - 21148 KT |

The source for the cell reads `<td><a href="cwc/d8/a28.8.12.4962H">4962</a><sup>Pl</sup>-17008<sup>KT</sup></td>`. The table lists only w <= n/2, so the page gives no separate value for the mirror cell A(28,8,16): by complement it is the same cell. The d = 8 table stops at n = 28 for these weights. Rows for n = 29 exist only in the subtables for w = 5 to 8, so the page has no A(29,8,12) or A(29,8,13) cell.

Notes in the section that concern this cell:

- a comment in the page source: "BSSS has ... A(28,8,12) ≥ 4114";
- the text "The values A(28,8,12) ≥ 4927 and A(28,8,14) ≥ 6218 were obtained by polishing the group part of from the A(28,8,12) ≥ 4914+2 ... found by [Nu]" (link cwc/d8/i28.12).

Reference entries for the labels:

- Pl: "Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes."
- KT: "Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."

All values on the page for this cell (4114, 4914+2, 4927, 4962) are below 4965. The upper bound 17008 is not exceeded.

## 2. arXiv

- arXiv:2608.13906 (Echols, v1 only, 14 Aug 2026): its Table 1 has d = 8 rows for w = 6 to 12, but its only n = 28 rows are (28,8,6), (28,8,7), (28,8,9) and (28,8,10). The only w = 12 row is (27,8,12) 3337. There is no entry for (28,8,12) or (28,8,16).
- arXiv:2607.19550 (Lysenstøen, v1 only): only d = 6 cells. It has no entry for this cell.
- Newer papers, from two arXiv API queries: `all:"constant weight codes"`, newest 60, and `abs:"constant-weight" AND abs:"lower bound"`. I read the tables of the 2025 and 2026 papers that give lower-bound tables:
  - arXiv:2611.24958 (thirteen cyclic-orbit codes): d = 4 and 6 only;
  - arXiv:2610.24025 (prescribed-automorphism search): d = 6 cells only;
  - arXiv:2603.00174 (automated discovery, 24 cells): its n = 28, d = 8 rows are w = 6 and 10.
  
  None of them lists A(28,8,12) or A(28,8,16). The other 2025 and 2026 hits are on other subjects, such as upper bounds, Steiner systems, PIR and token graphs.

## 3. Other public sources

All were read on 2026-12-18 between 17:37 and 17:39 UTC with one unauthenticated request per URL. Every request returned HTTP 200.

- github.com/DenysPiven/constant-weight-codes: the tree has 217 entries (not truncated). Its d8 files for n = 28 cover w = 9, 10, 11 and 14 only. None of its 4 pull requests (#4, #17, #55, #64) is on this cell. On its site, data/records.json has n = 28, d = 8 records only for w = 9, 10, 11 and 14. data/table.json gives this cell as lo 4962, hi 17008, lsrc Pl, linking the table's 4962H code.
- github.com/thibaud360/constant-weight-codes: 94 entries. Its n = 28 files are A_28_8_9, A_28_8_10 and A_28_8_11 only.
- github.com/verifyhash/coding-theory-records: 742 entries in 25 release folders, numbered 166 to 360. The only constant-weight release is `185-record-constant-weight-code-a28-8-11-3879`, which is A(28,8,11). The folder list is in my scratch folder.
- github.com/masoud-al (27 public repositories):
  - constant-weight-codes (121 entries): n = 28 files for w = 9 to 11 and 14 only;
  - graph-codes: nothing;
  - the V3R1T4S fork: holds only known-knowns/bigger-codes/codes/A28_8_12_4962.txt for this cell.
- Zenodo: the first request failed with HTTP 400 because I set the page size above Zenodo's limit of 25. This was a validation error in my request, not a block. The corrected single search `"A(28,8,12)" OR "a28.8.12" OR "A28_8_12" OR "A(28,8,16)"` returned total 0.
- GitHub repository search (`constant-weight codes in:name,description,readme`, total 1012, first 100 read): I opened the trees of the constant-weight repositories that might hold this cell:
  - warrensmith-omega/mathematical-constructions: its README covers A(28,10,7) and A(28,10,10) only;
  - RafaTyro/Constant-weight-code-records;
  - shereiki/extremal-records-2026;
  - owhs/code-table-improvements;
  - jboisclair1/binary-constant-weight-codes: its n = 28 files are a28.6.6, a28.6.10 and a28.8.9;
  - Calera-Labs/bt011-constant-weight-codes;
  - HeywoodGeblomi/cw-lean.
  
  None of these holds a file for A(28,8,12) or A(28,8,16). I did not run a GitHub code search, because it needs authentication. The unauthenticated repository search above stands in for it.

None of these sources holds an A(28,8,12) code with more than 4962 words, so no further code needed checking.

## 4. V3R1T4S repository

- The main branch is at commit `f74d96a764569e8c1b6c59984784c593bca07cc4`, the same commit the package cites. The tree has 15527 entries (not truncated). The only path for this cell or its mirror is known-knowns/bigger-codes/codes/A28_8_12_4962.txt. None of the 11 claim folders under known-knowns/constant-weight-codes/ is on this cell: their objects cover A33_14_14, A29_6_11 to 14, A35_14_14, A35_12_12, A45_8_7, A27_8_10, A36_12_12 and A75_14_8.
- TROPHY_CASE.md (sha256 `83af764f...6113`) has row 19, "A(28,8,12) ≥ 4962 (explicit code) | exceeds table lower bound 4927 by +35". No other row names this cell or A(28,8,16).
- I downloaded the row-19 file once. Its sha256 is `02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341`, and my checker gives M 4962, all weights 12, distinct, min_distance 8, valid. It is the same word list in the same order as the table's 4962H code: my binary conversion of 4962H has the same sha256, and the word lists compare equal. The object shares 4131 words with it, and 224 when the file's coordinates are reversed. Both figures match the package.
- GitHub issue and pull-request search, restricted to the repository, one request each:
  - `"A(28,8,12)"`: total 0;
  - `"A(28,8,16)"`: total 0;
  - `"28,8,12"`: total 0;
  - `A28_8_12`: total 0.
  
  As a sanity check, the same search for `"A(75,14,8)"` returned the 2 known pull requests (#1400, #1368). The repository has 1449 pull requests (`is:pr`).
- All 140 pull requests with "constant-weight" in the title, read in 2 pages: none names A(28,8,12) or A(28,8,16). The neighbouring cells that appear are:
  - A(28,8,11): open #1509 (3888), closed #1369 and #440;
  - A(28,8,10): #1378 and #1346;
  - A(27,8,12): open #1501 (3425), closed #1449 (3401), #1347, #1281 and #1262;
  - A(27,8,11): #439 (2422).
  
  None of these gives 4965 or more in this cell. Lengthening an A(27,8,12) code keeps its size, so the best is 3425.

## 5. Local lists

- known_bars.tsv for 28-8-12 has one row: 4962, "derived: https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H (itself)". It has no 28-8-16 row.
- known_hashes.tsv for 28-8-12 has two rows: 4927 (`d16c5fcc...8aa6`, a28.8.12.4927H) and 4962 (`5b41292c...c334`, a28.8.12.4962H). My hash of the table's 4962H code is also `5b41292c...c334`, which confirms that my hash convention matches the list's.
- The object's hash `aa9858f53eff6cd890e0172afd108fd63fc8f68fdba90f37e5173c2345670d4c` is not in the list. The largest value either list gives for this cell is 4962.

## 6. Derived codes

(a) Lengthening. I downloaded each hosted code once and my checker passed both:

- a27.8.11.2515H: HTTP 200, sha256 `afc893ad...67dd`, M 2515, valid;
- a27.8.12.3399H: HTTP 200, sha256 `c2828464...86f9`, M 3399, valid.

Appending a 1 to the first and a 0 to the second gives valid (28,8,12) codes of 2515 and 3399 words. I also took the union of the two lengthened codes and computed the largest valid subset exactly (lengthen.py in my scratch folder). The two parts conflict only across each other, in 15902 pairs. A maximum matching has 2473 edges, so by König's theorem the largest valid subset has 2515 + 3399 - 2473 = 3441 words. All of these values are below 4965.

Shortening: the page has no A(29,8,12) or A(29,8,13) cell and links no code for either, so shortening cannot give a value from the page.

(b) The table's 4962-word code. I wrote a C program, extcount.c in my scratch folder, and ran it on a Linux x86-64 machine. It enumerated all 30421755 = C(28,12) weight-12 words of length 28 and counted those at distance at least 8 from every code word:

```
code words read: 4962
weight-12 words of length 28 enumerated: 30421755
addable words (distance >= 8 from every code word): 0
largest code obtained by adding words: 4962
```

The table's code is maximal, so adding words to it trivially gives nothing. As a check that the count works, I removed 3 words (lines 10, 2000 and 4000) and the program found 4 addable words, of which at most 3 are pairwise compatible, giving 4962 again. Each run took about 15 s.

(c) Other trivial derivations:

- The mirror cell A(28,8,16) is the same cell by complement.
- The page's other codes for this cell are smaller: the group code i28.12 (4914, +2), the 4927 code named in the note, and the BSSS 4114.
- The neighbouring open claims in the repository give at most 3425 by lengthening.

As a side check, the same exhaustive count on the object found 0 addable words, so the object is also maximal at 4965. The package says it did not check this.

## Crediting in the package

The package's statements about the table and the claims hold:

- the table cell is 4962 Pl - 17008 KT, and the page's sha256 and Last-Modified match RECORD.md;
- the Pl and KT reference texts are quoted correctly;
- the hosted 4962H code is the same word list, in the same order, as the repository's row-19 file;
- the object shares 4131 words with it, and 224 with coordinates reversed;
- no pull request names the cell or its mirror;
- the main commit is f74d96a7...;
- Echols and Lysenstøen give no value for this cell;
- the public repositories it names hold no code for this cell.

The package credits Pliny the Liberator as the author of the start code.

## Problems found

None for novelty.

## Reasoning

Every source I could find gives 4962 or less for A(28,8,12) and its mirror A(28,8,16): the table (4962), papers (none), public repositories (none), the V3R1T4S claims and pull requests (4962, and no pull request on this cell), and the local lists (4962). The same holds for every trivial derivation I checked: lengthening the n = 27 codes gives at most 3441, the page gives no n = 29 cells to shorten, and the table's code is maximal (0 addable words). The object has 4965 distinct weight-12 words with minimum distance 8 by my own checker, its hash is in no known list, and 4965 is at or below the upper bound 17008. So M = 4965 is strictly greater than every published, hosted, derived or claimed value I found, by 3 words.

pass: true
