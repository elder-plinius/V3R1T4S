# NOVELTY verdict: constant-weight-codes, cell A(28,8,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T11:08:23Z

## Summary

The object object/A-28-8-11-3888words.txt (sha256 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb) is a valid A(28,8,11) code of 3888 words by my own checker. The largest value I found or derived for this cell anywhere is 3879 (VerifyHash's public code, Zenodo DOI 10.5281/zenodo.25165278), then 3842 (the table, label Fra), then 3838 (pull request #1369). 3888 is strictly above all of them and below the upper bound 11896. No public source I checked holds a code of 3880 words or more for this cell or its mirror A(28,8,17).

## Own checker

I wrote my own checker from the definition (word length, 0/1 alphabet, weight of each word, distinctness, minimum distance over all pairs, and shared-word counts as written and with one file's coordinate order reversed) before reading anything in verify-it-yourself/. I did not use the claimant's checker at all. Output on the object:

```
file object/A-28-8-11-3888words.txt M 3888 distinct 3888 weights [11] mindist 8 valid True
```

## 1. Brouwer's table

One curl fetch of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-18T11:01:59Z: HTTP 200, Date `Fri, 18 Dec 2026 11:01:59 GMT`, Last-Modified `Thu, 17 Dec 2026 22:40:03 GMT`, Content-Length 133731, sha256 `f008e756501e139ec2053876a3982811dc96ed840f9e9e69646e90023fc2d325`. This is the same sha256 and Last-Modified that the-record-we-beat/RECORD.md gives.

The A(n,8,w) table, n = 26 to 28, w = 10 to 12 (lower bound, label, and upper bound with its label):

| n | w=10 | w=11 | w=12 |
|---|---|---|---|
| 26 | 1520 Ha - 3496 S | 2049 Mea - 5208 KT | 3108 Šim - 6741 S |
| 27 | 1765 Sma - 4986 | 2515 Fra - 7754 KT | 3399 Fra - 10460 KT |
| 28 | 2177 Piv - 7016 S | **3842 Fra - 11896 KT** (link cwc/d8/a28.8.11.3842H) | 4962 Pl - 17008 KT |

- Mirror cell: the d=8 table runs only to w = 14 for n = 28, so A(28,8,17) has no cell of its own. It equals A(28,8,11) by complement, and the page gives no other value for it.
- Note in the comments: "A(28,8,11) ≥ 2688 (g) yielded the entries for (n,w)=(28,11), (27,11)" (the group code i28.11). There is no other note on this cell.
- Labels: "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes." and "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."
- The page's d=8 table for w ≥ 9 stops at n = 28. It has no A(29,8,11) or A(29,8,12) cell; n = 29 appears only in the separate tables for w = 5 to 8.

I downloaded the hosted a28.8.11.3842H once (HTTP 200, sha256 039d5179...4d35). My checker: M 3842, valid, mindist 8. It shares 1 word with the object as written and 2 with one coordinate order reversed.

## 2. arXiv

I downloaded and searched the text of each paper below for n = 28, d = 8 rows and for (28,8,11) or (28,8,17):
- arXiv:2608.13906 (Echols): it has rows 28 8 6, 28 8 7, 28 8 9 and 28 8 10, and w = 11 rows only for n = 25 and 26. No value for (28,8,11) or (28,8,17).
- arXiv:2607.19550 (Lysenstoen): d = 6 only. The only n = 28 mention is A(28,6,8). No value for this cell.
- One arXiv API search (sorted by date, newest first) for constant-weight-code papers listed these 2025 and 2026 papers with binary constant-weight lower bounds, which I also searched: 2603.00174 (Rosin; d=8 rows go up to (26,8,11) and (28,8,10)), 2610.24025 (Dzoba; d=6 values, d=8 only for w ≤ 8 or as tested groups), 2611.24958 (Iskandar; d = 4 and 6 only), 2612.10234 and 2612.26472. None of them gives a value for (28,8,11) or (28,8,17).

## 3. Other public sources

- VerifyHash release 185 (https://github.com/verifyhash/coding-theory-records/tree/main/releases/185-record-constant-weight-code-a28-8-11-3879). The repository's releases/ folder lists 25 folders; only 185 is for this cell. codes/a28_8_11_3879.txt: HTTP 200, sha256 360fc647...943a. This matches the release's SHA256SUMS and how-we-built-it/start-3879words.txt byte for byte. My checker: M 3879, valid, mindist 8. The object shares 3702 words with it as written and 0 with it reversed. The Zenodo API lists 3 versions of concept record 25155890. The latest, 25165278 (v1.2.0, 2026-12-13), is this 3879 code; the two older versions are about other kinds of codes. The release's .zenodo.json also links a separate repository, verifyhash/record-constant-weight-code-a28-8-11-3879, which answered HTTP 404 through the contents API.
- https://github.com/DenysPiven/constant-weight-codes: codes/d8 holds a28.8.11.3838.txt (the code of pull request #1369; written with the coordinate order reversed relative to it, all 3838 words shared after reversal) and a28.8.11.3842.txt (Francony, the table's code). The site's data/table.json gives the cell as lo 3842, hi 11896 (fetched 2026-12-17), and data/records.json lists only 3838 and 3842 for it. The repository has 4 pull requests (all states), none for this cell.
- https://github.com/thibaud360/constant-weight-codes: cwtable/records/A_28_8_11_3842.txt, byte-identical to the table's 3842H (same sha256).
- Public repositories of masoud-al (27): constant-weight-codes holds codes/d8/a28.8.11.3838.txt, the same file as Piven's (same sha256). The V3R1T4S fork holds only the 3785 code below. No other repository has a file for this cell.
- One Zenodo search (records with "constant weight" and (28,8,11) spellings) returned 1 record: 25165278 (3879).
- One GitHub repository search for constant-weight codes, sorted by update. I opened the trees of the results relevant to this field: warrensmith-omega/mathematical-constructions (only A(28,10,7) and A(28,10,10)), RafaTyro/Constant-weight-code-records (no n = 28 code), verifyhash/records, shereiki/extremal-records-2026 and HeywoodGeblomi/cw-lean. None holds a code for this cell. ShrishPremkrishna/constant-weight-codes-36-43 covers n = 36 to 43.

No public code of 3880 words or more exists for this cell in any of these sources.

## 4. V3R1T4S repository

- TROPHY_CASE.md (main): row 18, "A(28,8,11) ≥ 3785 (explicit code)". known-knowns/bigger-codes/codes/A28_8_11_3785.txt: my checker gives M 3785, valid. It shares 1 word with the object as written and 2 reversed. The main tree (15505 entries, not truncated) has no other file under known-knowns/constant-weight-codes/ or known-knowns/bigger-codes/ for this cell.
- A pull-request search for "A(28,8,11)" returned total 2, and one for "A(28,8,17)" returned the same 2:
  - #1369: open, not merged, created 2026-12-08T03:54:48Z, "[claim] constant-weight-codes: A(28,8,11) >= 3838 (table 3832)". I downloaded its object (object/A-28-8-11-3838words.txt in its claim folder) once from the head commit: sha256 f3528973...49a7. My checker: M 3838, valid, mindist 8. It shares 2 words with the object as written and 2 reversed.
  - #440: closed 2026-11-15 without merging, created 2026-10-18, "A(28,8,11) >= 3802 (table 3791)". Its object: M 3802, valid. It shares 1 word with the object as written and 0 reversed.
- The package credits these correctly: #1369 as 3838, open, opened 2026-12-08, by the same author; #440 as 3802, opened 2026-10-18, closed 2026-11-15 without merging; TROPHY_CASE.md row 18 as 3785; VerifyHash as 3879 with v1.2.0 published 2026-12-13. Its statement that the 3879 code shares 1 word with the table's 3842 code (2 reversed) matches my count.

## 5. Local lists

- known_bars.tsv, cell 28-8-11: largest M 3838. There is no row for 28-8-17.
- known_hashes.tsv, cell 28-8-11: largest M 3842. I confirmed the hash convention by recomputing it: the table's 3842 code gives 78b09a4a...4dfa, which is listed, and the 3838 code gives ce4a72ee...7db6, which is listed.
- The object's set hash is `df892306d96c524880abfff68689cf6466025164d972bbf473fbcaf9b3fea55f`, which is not listed. The 3879 code's hash (3d43a7d0...2e63) is not listed either. As the brief warns, the lists predate that release, and step 3 covers it.

## 6. Derived codes

(a) Lengthening. I downloaded the hosted a27.8.10.1765H and a27.8.11.2515H once each (HTTP 200); my checker finds both valid. Appending a 0 to the A(27,8,11) code gives 2515, and appending a 1 to the A(27,8,10) code gives 1765. In the union of the two, conflicts occur only across the two parts, so the largest valid subset is the union size minus a maximum matching. That matching is 1759, so the best lengthened code is 2521. The page has no A(29,8,11) or A(29,8,12) cell, so no shortening is available from it.

(b) Adding words to the 3879-word code. My own C program enumerated all 21474180 weight-11 words of length 28 on a Linux x86-64 machine and counted those at distance at least 8 from every codeword: **0 addable** (the 3879 code is maximal). So it gives nothing trivially, let alone 3888. As a check that the program can find an addable word, I ran it on the 3879 code with its last word removed: it found exactly 1 addable word, the removed one. The same count gives 0 addable words for the 3842, 3838 and 3888 codes.

(c) Other derivations:
- Complement: A(28,8,17) is the same cell, and no source gives it a separate value.
- Unions of public codes: for every pair among the 3879, 3842, 3838, 3802 and 3785 codes, conflicts occur only across the pair, and the largest valid subset of the union (computed with König's theorem) is never more than the larger code of the pair. Best: 3879.

## Problems found

None. The object's size 3888 is strictly greater than every published, hosted, derived and claimed value I found for this cell. The largest is the public 3879-word code, which is the claim's own start code; the object keeps 3702 of its words, and the package says so openly. 3888 does not exceed the upper bound 11896. One unrelated item: the stage-1 code how-we-built-it/stage1-3887words.txt inside the package is the claimant's own intermediate code, not prior public work.

pass: true
