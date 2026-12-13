# NOVELTY verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T05:35:01Z
note_2026-12-13: added by the packaging run, not by the reviewer. This verdict was written on the package text of 2026-12-13 before two changes made that day: README.md now names the Zenodo record of M. Drake Stapleton (3396) and the copy of the 3400-word code in DenysPiven/constant-weight-codes, both reported in this verdict; and a credit to Kerem Dilker's 3374-word code was added to README.md, HOW_WE_FOUND_IT.md, how-we-built-it/COMMANDS.md and the-record-we-beat/RECORD.md; the object, how-we-built-it/start-3400words.txt, cwbst.cpp, rebuild.sh and the logs did not change.
note_2026-12-13: added by the packaging run, not by the reviewer. After this verdict, pull request #1347 (3400 words) was merged on 2026-12-13T13:32:50Z, and the table was read again at 2026-12-13T17:27:27Z (Last-Modified Sun, 13 Dec 2026 14:23:30 GMT): the cell still reads 3399 (Fra) to 10460 (KT). README.md, RUN_IT_YOURSELF.md, INDEX.csv, how-we-built-it/COMMANDS.md and the-record-we-beat/RECORD.md were updated to that reading and to the merged 3400 as the best value known, which 3401 exceeds by 1; the object, how-we-built-it/start-3400words.txt, cwbst.cpp, rebuild.sh and the logs did not change.

## Summary

The object object/A-27-8-12-3401words.txt holds 3401 words. The largest value I found or derived for A(27,8,12) / A(27,8,15) anywhere is 3400: the open pull request #1347 by the same contributor, which is also mirrored with the same word set in two public GitHub repositories. The table's lower bound is 3399. None of the neighbouring hosted codes gives more than 3196 by one lengthening or shortening step. The 3399-word table code and the 3400-word code of #1347 are both maximal: no weight-12 word can be added to either. 3401 is strictly greater than all of these and below the upper bound 10460.

## My own checker (written before reading anything in verify-it-yourself/, which I did not open at all)

My standard-library script (in my scratch folder) parses each word as an integer, with bit j taken from character j. It checks weight, distinctness and every pairwise distance over all pairs, and also reads hexadecimal files and group-orbit files. It also computes the hash in the known_hashes.tsv convention. Results (count, words of the wrong weight, all distinct, minimum distance):

- object/A-27-8-12-3401words.txt (sha256 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35): `(3401, 0, True, 8)`
- #1347 object (downloaded, see below): `(3400, 0, True, 8)`
- hosted a27.8.12.3399H: `(3399, 0, True, 8)`

My hash function reproduces the known_hashes.tsv entries for the 3399H code (411bcc16...) and for the #1347 code (1d2b32ac...), so it follows the same convention. The object's hash is f55a1b112325de3a8f9c31994134c620137ff966e673baeabb17ee382f51e489, and `grep -c` in known_hashes.tsv returns 0: it is not listed.

## 1. Brouwer's table

One curl request, at 2026-12-13T05:26:49Z: HTTP 200, Date `Sun, 13 Dec 2026 05:26:50 GMT`, Last-Modified `Sat, 12 Dec 2026 21:11:27 GMT`, Content-Length 132946, sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2. This is the same page version (same Last-Modified, ETag and sha256) as the one in the-record-we-beat/RECORD.md.

A(n,8,w) rows, read from the page source (lower-upper bound, label):

| n \ w | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|
| 25 | 1248-2333 S | 1722 E-3422 S | 2610 R-4087 S | | |
| 26 | 1520 Ha-3496 S | 2049 Mea-5208 KT | 3108 Šim-6741 S | 3588 sb-7080 S | |
| 27 | 1765 Sma-4986 | 2515 Fra-7754 KT | **3399 Fra-10460 KT** | 4094 Nu-11897 KKT | |
| 28 | 2177 Piv-7016 S | 3842 Fra-11896 KT | 4962 Pl-17008 KT | 6848 g-21148 KT | 6398 Sta-22710 S |

(The table lists columns only up to w = 14, that is w ≤ n/2, so cells empty above are not on the page. Row 29 does not exist in this table.)

The cell source is `<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>`. The mirror cell A(27,8,15) is not listed separately; it equals A(27,8,12) by complement. The d = 8 Comments section has no note on this cell. Reference entries: "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."; "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."

## 2. Papers

- arXiv:2608.13906 (Echols; abstract page HTTP 200, v1 14 Aug 2026; PDF sha256 915cfa5e...): its table line reads `27   8   12   3335    3337    +2`. That is 3337 for this cell, and A(27,8,15) is not listed.
- arXiv:2607.19550 (Lysenstøen; HTTP 200, v1; PDF sha256 68db5926...): no entry for (27,8,12) or (27,8,15).
- An arXiv API search for "constant weight codes" OR "constant-weight codes", newest first, returned papers from 2025-2026. I checked the relevant ones: 2611.24958 (thirteen cyclic-orbit codes), 2610.24025 (prescribed-automorphism search, d = 6 cells for n = 27), 2603.00174 (Rosin; its only n = 27 d = 8 entry is w = 10) and 2612.10234. None gives a value for A(27,8,12) or A(27,8,15).

## 3. Other public sources

- DenysPiven/constant-weight-codes (API HTTP 200, last push 2026-12-12T22:26:45Z). codes/d8/ holds a27.8.12.3399.txt (Francony, the table code) and a27.8.12.3400.txt, with metadata "author: Benjamin Meadows … link …/pull/1347". I downloaded a27.8.12.3400.txt once (sha256 142e1809...). It is hexadecimal with the coordinates reversed relative to the 0/1 files; read in that order its hash is 1d2b32ac..., and it shares 3400 of 3400 words with the #1347 code. So it is the #1347 code, not a new one. The site's data files (records.json, table.json) give 3399 (table) and 3400 (the same #1347 record) for the cell. The README does not name the cell. The repository's 4 pull requests (all states) do not touch it.
- masoud-al: 27 public repositories. constant-weight-codes is a fork of the Piven repository, and its codes/d8/a27.8.12.3400.txt is the same git blob (bab4d203b0) as Piven's. V3R1T4S is a fork whose 4 claim branches cover A(27,6,9), A(24,4,5), A(25,4,6) and A(26,6,11), not this cell.
- Francony's repository (named in the Piven metadata), thibaud360/constant-weight-codes: it has only cwtable/records/A_27_8_12_3399.txt for this cell.
- Zenodo API (my first request for each query was rejected with HTTP 400 "Page size cannot be greater than 25"; I repeated it once with size 25, both HTTP 200). Query "constant weight codes": 47 records. Query "A(27,8,12)": 2 records. The first is record 24890726 (M. Drake Stapleton, v1.0.1), which claims A(27,8,12) ≥ 3396. The second is record 24636029 (Benjamin Meadows, packing-records v1.7.0), which lists A(27,8,12) ≥ 3387. Neither is ≥ 3401.
- GitHub repository search "constant weight codes": 48 repositories. None names this cell in its description. The ones that concern this cell are the repositories already covered above.

## 4. Claims in the target repository (elder-plinius/V3R1T4S)

- Main branch commit a28a319302b28b1c828d4eda20c6e20ded08e294 (2026-12-12T16:39:29Z), the same commit as RECORD.md. The full recursive tree (14696 entries, not truncated) has no path naming the cell. TROPHY_CASE.md (31306 bytes) does not name it. None of the 70 INDEX.csv / README.md files under known-knowns/constant-weight-codes/ and known-knowns/bigger-codes/ names it.
- Pulls API, state=all, 100 per page: 14 pages, 1386 unique pull requests. Pull requests whose titles name the cell: only #1262, #1281 and #1347. No other title or body names the cell. GitHub issue search (type:pr) for "A(27,8,12)" and for "A(27,8,15)": total_count 3 for each, the same three.
  - #1262 "A(27,8,12) >= 3387 (table 3374)": opened 2026-11-27T19:01:02Z, closed 2026-11-28T13:36:23Z, not merged.
  - #1281 "A(27,8,12) >= 3393 (table 3387)": opened 2026-11-28T19:38:36Z, closed 2026-12-03T19:43:38Z, not merged.
  - #1347 "A(27,8,12) >= 3400 (table 3393)": opened 2026-12-04T15:06:09Z, open, draft, not merged. Head commit 0aa00e81fea143ffd1335996a4e8de046eda16ff.
  - All three are by the contributor's account (Benjamin Meadows). The package's descriptions of author, dates, sizes and states match.
- The #1347 object was downloaded once from its head commit (known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d/object/A-27-8-12-3400words.txt): HTTP 200, sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53. This is identical to how-we-built-it/start-3400words.txt. It is valid (3400 words, minimum distance 8) and shares 3361 words with the object. The object shares 6 words with the hosted 3399H code. Both counts match the package.

## 5. Local lists

known_bars.tsv, rows for 27-8-12: 3337 (Echols), 3393 (hosted 3393H), 3399 (table, Fra), 3400 (#1347, open); the largest is 3400. known_hashes.tsv, rows for 27-8-12: the largest M is 3400 (the #1347 object), and the object's hash is not listed.

## 6. Derived codes

(a) Hosted neighbouring codes, each downloaded once (all HTTP 200), checked and transformed by my script:

| code | form | size checked | best A(27,8,12) by one step |
|---|---|---|---|
| a26.8.11.2049H | hexadecimal | 2049, weight 11 | 2049 (append a 1) |
| a26.8.12.3108H | hexadecimal | 3108, weight 12 | 3108 (append a 0) |
| a28.8.12.4962H | hexadecimal | 4962, weight 12 | 2847 (keep zeros at coordinate 18 and delete it; best of all 28 coordinates) |
| i28.13 | group description (two generators on 24 points, 70 base words) | expanded to 6848, weight 13, minimum distance 8 | 3196 (keep ones at one coordinate; best of all 28) |

The i28.13 file numbers coordinate 0 at the rightmost character. With that reading the orbit expansion gives exactly the table's 6848 words at minimum distance 8. The other reading gives 11640 words and is not a code. The complements give the same values.

(b) Words that can be added. A C program (standard library) ran on a Linux x86-64 machine. It enumerated all 17383860 weight-12 words of length 27 and counted those at distance ≥ 8 from every word of each code, i.e. sharing at most 8 ones with every word:
- hosted 3399H: `enumerated 17383860 weight-12 words, addable 0`
- #1347 3400-word code: `enumerated 17383860 weight-12 words, addable 0`
- the object (for information): `addable 0`

Planted-fault test of the program: with the last word removed, the #1347 code gave `addable 4`, and the removed word was among the four. So both comparison codes are maximal, and neither gives 3401 or 3400 by adding words.

(c) Other one-step derivations I tried: complementing the A(27,8,12) codes (same size), and lengthening or shortening the neighbouring cells as in (a). None reaches 3401. The 3387H, 3393H and 3337 (Echols) codes are smaller than 3399 and need no separate derivation.

## Problems found

None that affect novelty. Two remarks:
1. The object improves on the contributor's own open claim (#1347) by 1 word and on the table by 2. The 3400-word predecessor is public in three places (the pull request and the two GitHub mirrors), and the package states this.
2. The Zenodo record claiming 3396 is not mentioned in the package. It is below 3401 and does not change the outcome.

## Reasoning

The largest value found or derived for this cell across the table, the papers, Zenodo, the GitHub sources, the repository's pull requests and the local lists is 3400. The object's 3401 is strictly greater than that and does not exceed the upper bound 10460. No trivial step from any hosted code gives 3401.

pass: true
