# NOVELTY verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-15T01:35:11Z

## Summary

The object object/A-27-8-12-3425words.txt is a valid code of 3425 words (length 27, weight 12, minimum distance 8), as my own checker shows. Every value I found or derived for A(27,8,12) and its mirror A(27,8,15) is at most 3401. That covers the table, the papers, other public sources, hosted codes and the codes trivially derived from them, and every claim in the repository. 3425 is strictly greater than all of them and below the upper bound 10460. The object's word-set hash is not in the local list of known codes.

## Own checker (written before reading the claimant's checker)

I wrote my own checker from the definition: cw.py in my scratch folder, sha256 625fea7af0b3e48304730ddfb482c6efae7f6e8ccd36652af71e0d178055fb22. Each word is stored as a Python int with bit j = character j. The checker asserts that every word has weight w and that all words are distinct, then computes the popcount of x XOR y for every pair. I did not read or run verify-it-yourself/ during this review. Mutation check on my checker: a planted pair at distance 6 was reported (minimum distance 6), a duplicated word raised "dup", and a weight-13 word raised "weight".

Output on the object (sha256 34f0be972e731d5a86b4d0f3a13e1961b3854b558fe5f50ce61d8405aac81422):

```
M 3425 mindist 8 ok True hash 41311254d2e75d9ded8033060ef1c84123cb1f1f938483a8e414bb6d37e420bc
5863600 [(8, 616188), (10, 344578), (12, 2362808), (14, 1090408), (16, 1130237), (18, 263128), (20, 53913), (22, 1054), (24, 1286)]
```

(The second line is the number of pairs and the histogram of pairwise distances.)

## 1. Brouwer's table

I fetched it with one curl request at 2026-12-15T01:26:13Z (my clock):

- HTTP status 200
- Date: Tue, 15 Dec 2026 01:26:14 GMT
- Last-Modified: Sun, 13 Dec 2026 21:22:48 GMT
- Content-Length: 133358
- ETag: "208ee-6628a86df06be"
- sha256 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d

This is byte for byte the page recorded in the-record-we-beat/RECORD.md (same sha256, Last-Modified and ETag).

The A(n,8,w) table for n = 25 to 29 and w = 10 to 14, extracted by my own parser. The table has no row for n = 29.

```
25 10 1248-2333 S            25 11 1722 E-3422 S          25 12 2610 R-4087 S
26 10 1520 Ha-3496 S         26 11 2049 Mea-5208 KT       26 12 3108 (Å im)-6741 S      26 13 3588 sb (link i26.13)-7080 S
27 10 1765 Sma-4986          27 11 2515 Fra-7754 KT       27 12 3399 Fra-10460 KT       27 13 4094 Nu (link i27.13)-11897 KKT
28 10 2177 Piv-7016 S        28 11 3842 Fra-11896 KT      28 12 4962 Pl-17008 KT        28 13 6848 g (link i28.13)-21148 KT   28 14 6398 Sta-22710 S
```

The cell itself, as written in the page source: `<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>`.

The mirror cell A(27,8,15) is not listed separately, because the table runs only to w = n/2. By complement it equals the A(27,8,12) cell, so 3399 to 10460.

Label entries:
- "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."
- "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."

The Comments section of the d = 8 part has no note on A(27,8,12). Its notes cover other cells: polished group codes for A(28,8,8), A(28,8,9), A(28,8,11), A(26,8,11), A(27,8,10), A(28,8,10), A(28,8,12) and A(28,8,14), plus HTML comments on older BSSS values for other cells. The only place the page names a27.8.12 is the cell itself.

## 2. arXiv papers

- **arXiv:2608.13906 (Echols)**, HTML v1, Table 1: row `| 27 | 8 | 12 | 3335 | 3337 | +2 |`, so 3337. It has no (27,8,15) row.
- **arXiv:2607.19550 (Lysenstøen)**, HTML v1: no value for A(27,8,12) or A(27,8,15). Its new bounds are A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8).
- **Newer papers.** I ran two arXiv searches, newest first: all fields "constant-weight codes lower bounds", and title "constant weight" codes. I read the 2025 and 2026 results about binary constant-weight code bounds:
  - arXiv:2611.24958 (thirteen improved codes with cyclic orbit certificates; PDF Table 1) has only d = 4 and d = 6 cells.
  - arXiv:2610.24025 (prescribed-automorphism search) has only d = 6 cells, including A(27,6,11), A(27,6,12) and A(27,6,13).
  - arXiv:2603.00174 (automated discovery of improved constant-weight codes; HTML tables) has A(27,8,10) but no A(27,8,12).
  - The other hits (kissing numbers, upper-bound envelopes, unrelated topics) list no value for this cell.

No arXiv paper I found gives any value for A(27,8,12) above 3337.

## 3. Other public sources

- **GitHub repository DenysPiven/constant-weight-codes**:
  - The codes/d8 folder (contents API, 200, 38 entries) holds, for this cell, a27.8.12.3399.txt and a27.8.12.3400.txt (with .json). The 3400 entry's json credits Benjamin Meadows and links pull request #1347 of V3R1T4S.
  - The README does not name the cell.
  - Its pull requests (state=all, 4 in total: #64, #55, #17, #4) raise A(27,6,9), A(26,6,11), A(24,4,5) and A(25,4,6). None touches this cell.
- **Its site** denyspiven.github.io/constant-weight-codes/ (200) loads data/records.json and data/table.json (both 200). For this cell, records.json has 3399 (Thibaud Francony) and 3400 (Benjamin Meadows, pull request #1347), and table.json has lo 3399, hi 10460, labels Fra and KT.
- **Zenodo record 24890726** (API, 200): M. Drake Stapleton, version 1.0.1, 2026-12-06, "... A(27,8,12)>=3396 ...", with file a27.8.12.3396H. The versions API (200) lists two versions: 1.0.1 (3396) and 1.0.0 (3395).
- **Zenodo searches** through the records API, 25 per page, newest first:
  - "constant weight codes": 57 hits, first page of 25 read (records from 2026-12-08 to 2026-12-14 plus older ones). None names A(27,8,12) or A(27,8,15).
  - "A(27,8,12)": 2 hits. Record 24890726 above (3396), and record 24636029 (Benjamin Meadows, "packing-records", version 1.7.0), which says A(27,8,12) >= 3387.
  - One limitation: anonymous requests are capped at 25 per page, so I read only the first page of the 57 hits for the broad query. My first requests, with size=100, got a 400 validation error naming that cap; I then sent each corrected URL once.
- **GitHub repository search** for "A(27,8,12)": 200, total_count 0.

## 4. Claims in the V3R1T4S repository

- **Search API**, PRs in the repo matching "A(27,8,12)" and "A(27,8,15)": both return exactly 4 hits, #1262, #1281, #1347 and #1449.
- **Pulls API**, state=all, 15 pages of 100 (1440 pull requests, numbers 1 to 1500): I scanned every title and body for 27,8,12 / 27,8,15 / 27-8-12 / 27.8.12 / 27_8_12 and their w = 15 forms. Only those 4 pull requests match.

| PR | author | opened (UTC) | closed (UTC) | merged | size |
|---|---|---|---|---|---|
| #1262 | Benjamin Meadows | 2026-11-27T19:01:02Z | 2026-11-28T13:36:23Z | no | 3387 |
| #1281 | Benjamin Meadows | 2026-11-28T19:38:36Z | 2026-12-03T19:43:38Z | no | 3393 |
| #1347 | Benjamin Meadows | 2026-12-04T15:06:09Z | 2026-12-13T13:32:50Z | yes, merge commit 3885b25744c5a72f69606f1dd6b3ec8cdf2a2e94 | 3400 |
| #1449 | Benjamin Meadows | 2026-12-13T19:36:01Z | 2026-12-14T16:46:16Z | yes, merge commit 03b515a25ab2c837a465f6388ff1ed19ca7b5ba3 | 3401 |

The sizes come from the PR descriptions: "is a list of 3387 / 3393 / 3400 / 3401 distinct binary words ...".

- **Main branch**, commit 80cd7939aef9d1c6dea8e2b8b13c0db9b485ee60 (committed 2026-12-14T16:47:54Z), full recursive tree, not truncated, 15395 entries. The only paths naming the cell are:
  - known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d/object/A-27-8-12-3400words.txt
  - known-knowns/bigger-codes/2026-12-13-benjamin-meadows-f487ad89/object/A-27-8-12-3401words.txt

  Nothing under known-knowns/constant-weight-codes/ names the cell. TROPHY_CASE.md (31306 bytes) has no row naming A(27,8,12) or A(27,8,15).
- **#1449 object**, downloaded once from the merge commit (200, 95722 bytes):
  - sha256 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35
  - my checker: `M 3401 mindist 8 ok True`
  - it shares 2810 words with the object.
- **The package's description of these pull requests** (README.md, RECORD.md) matches what I read: author, open, close and merge dates, merge commits, sizes, states and the main-branch commit. The shared-word counts agree too: 2810 with the 3401 code; 6 with the 3399 code as written, 3 with its coordinates reversed.

## 5. Local lists

- known_bars.tsv: 4 rows for 27-8-12 (3337 Echols, 3393 hosted, 3400 #1347, 3401 #1449) and none for 27-8-15. The largest is **3401**.
- known_hashes.tsv: 95 rows for 27-8-12 (hosted codes, the Echols code, codes shortened from a28.8.12.4927H, a28.8.12.4962H and i28.13, and the contributor's 3400 and 3401 codes). The largest is **3401**.
- The object's hash 41311254d2e75d9ded8033060ef1c84123cb1f1f938483a8e414bb6d37e420bc is **not listed** (grep count 0).
- My hashes of the 3399 and 3401 codes (411bcc16..., f55a1b11...) match the hashes listed for them, which confirms that my hash convention matches the list's.

## 6. Derived codes

### (a) Codes from the neighbouring cells

I downloaded each hosted code once; all returned 200. My checker validated each one:

- a26.8.11.2049H: hexadecimal rows, 2049 words, distance 8
- a26.8.12.3108H: hexadecimal, 3108 words, distance 8
- a28.8.12.4962H: hexadecimal, 4962 words, distance 8
- i28.13: a group description, not a word list. It gives two generators on coordinates 0 to 23 and 70 orbit representatives of weight 13.

I expanded i28.13 myself. Reading the representatives with the rightmost character as coordinate 0, the group has order 192 and the expansion gives 6848 words with minimum distance 8, matching the table. Read the other way round, it gives 11640 words at distance 2, so that reading is wrong.

Largest A(27,8,12) codes these give (derive.py, every coordinate tried, each result rechecked at distance 8):

```
DERIVED A(26,8,11) lengthen by 1 2049 8
DERIVED A(26,8,12) lengthen by 0 3108 8
DERIVED A(28,8,12) shorten at 0 (best coordinate 18, string index) 2847 8
DERIVED A(28,8,13) shorten at 1 (best coordinate 0, string index) 3196 8
```

Lengthening and shortening the complement codes give the same sizes. The local hash list agrees on the maxima, 2847 and 3196.

### (b) Exact counts of words that can be added

I wrote addable.c, which enumerates all C(27,12) words of weight 12 and counts those at distance 8 or more from every word of a code. It ran on a Linux x86-64 machine at nice 10, one process at a time:

```
dl/a27.8.12.3399H   loaded 3399 words  total_weight12_words 17383860  addable 0   2.34s
dl/pr1449-3401.txt  loaded 3401 words  total_weight12_words 17383860  addable 0   2.48s
```

Mutation check: the 3401 code with its first word removed gives `addable 1`, and that one word is the removed word 010101011100110010011001000. The program does find addable words when they exist.

So neither the 3399-word code nor the 3401-word code can take even one more word. Neither gives 3425 trivially; that would need 26 or 24 pairwise compatible added words.

My first run on the 3401 file stopped with "bad". The cause was a line buffer of 256 characters in my program, which split that file's long first comment line. I raised the buffer to 8192 and reran; the line above is from that rerun. As a side result, the object itself also has `addable 0` (6.37s).

### (c) Other trivial derivations

- Every other code I found for this cell is smaller than 3401:
  - hosted or listed codes of 3335, 3337, 3374, 3387 and 3393 words
  - Zenodo, 3396
  - the 3400 code of #1347
  - the 3399 and 3400 codes in the Piven repository
- Two-step lengthening or shortening only gives smaller codes.
- The table does not list the mirror cell separately, and its complement gives the same sizes.

The largest A(27,8,12) code I know of from published values, hosted codes and trivial derivations is 3399 (table). The largest from all claims is 3401 (#1449).

## Problems found

None that affect novelty. Two remarks:

- The Zenodo broad search was read only to its first page of 25 of 57 hits, because of the anonymous page-size cap. The targeted search "A(27,8,12)" returned all of its 2 hits.
- The table hosts i28.13 as a group description. I expanded it myself, as described in section 6(a).

## Reasoning

The largest value I found for A(27,8,12) or A(27,8,15) in any source is 3401. That source is pull request #1449, by the same contributor, merged 2026-12-14. Other sources:

| source | value |
|---|---|
| Brouwer's table | 3399 |
| Echols | 3337 |
| Lysenstøen, newer arXiv papers | no value |
| Zenodo | 3396 |
| Piven repository and site | 3400 |
| local lists | max 3401 |
| derived from neighbouring cells | at most 3196 |
| 3399 and 3401 codes plus added words | 3399 and 3401 (no word can be added) |

The object has 3425 words, valid by my own check: 26 more than the table and 24 more than the best claim. 3425 does not exceed the upper bound 10460. The object's hash is not among the known codes. The size is new under the criterion.

pass: true
