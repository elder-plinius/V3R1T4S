# NOVELTY verdict: constant-weight-codes, cell A(28,8,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-21T22:35:45Z

## Own checker

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before looking at anything in verify-it-yourself/. I did not read or run the claimant's checker. It parses one 0/1 word per line (skipping `#` lines), asserts length and alphabet, counts words whose weight is not w, checks distinctness, and computes the minimum distance over all pairs. It also computes the hash used by the local known_hashes.tsv list (sorted words as little-endian uint64, bit j = character j, words of weight above n/2 complemented).

Mutation check: when I added a word at distance 2 from another word, the checker reported min_distance 2. When I appended a duplicate word, it reported distinct False.

Object object/A-28-8-12-4968words.txt (sha256 3c8a75a7bc5d8bd74b0a405b781f985df1452a22fbe01f6275a8df51a22e8448):

```
file A-28-8-12-4968words.txt M 4968 length 28
wrong_weight 0 distinct True min_distance 8
PASS
known_hash e9cabd9043a9091054aa26e21a10dd963d76de794b6774e9d53229afbae6673d
```

## 1. Brouwer's table

One curl request at 2026-12-21T22:25:08Z: HTTP 200, Date "Mon, 21 Dec 2026 22:25:08 GMT", Last-Modified "Mon, 21 Dec 2026 20:43:07 GMT", Content-Length 133813, ETag "20ab5-6632ae7bd20d4", sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf. This is the same page version that the-record-we-beat/RECORD.md records (same Last-Modified, length and sha256).

Section "Bounds on A(n,8,w)", around the cell:

| n \ w | 11 | 12 | 13 |
|---|---|---|---|
| 26 | 2049 Mea - 5208 KT | 3108 Šim - 6741 S | 3588 sb - 7080 S |
| 27 | 2515 Fra - 7754 KT | 3399 Fra - 10460 KT | 4094 Nu - 11897 KKT |
| 28 | 3842 Fra - 11896 KT | **4962 Pl - 17008 KT** | 6848 g - 21148 KT |

In the page source the cell is a table cell holding the link cwc/d8/a28.8.12.4962H with text 4962, superscript Pl, then -17008 with superscript KT. The table lists only w <= n/2, so the mirror cell A(28,8,16) is this same cell. The d=8 table ends at n = 28, so the page has no row for n = 29. The comments under the d=8 table say how the earlier value 4927 was obtained (by polishing the [Nu] 4914+2 code). One commented-out line gives an older BSSS value of 4114. Neither is above 4962.

Label references: "Pl: Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes." and "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."

4968 > 4962 and 4968 <= 17008.

## 2. arXiv

- Echols, arXiv:2608.13906 (PDF sha256 915cfa5e...): Table 1's d = 8 entries with n = 25 to 28 are (26,8,7), (28,8,6), (28,8,7), (27,8,8), (26..28,8,9), (27,8,10), (28,8,10), (25,8,11), (26,8,11) and (27,8,12) 3335 -> 3337. It has no entry for A(28,8,12) or A(28,8,16).
- Lysenstøen, arXiv:2607.19550 (PDF sha256 68db5926...): covers d = 6 cells only (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) and others). It has no value for this cell.
- Newer papers: one arXiv API query (title/abstract "constant weight code(s)", sorted by submission date, 60 results). The papers from 2025 and 2026 that give lower bounds for table cells are 2611.24958 (Iskandar, thirteen improved codes: cells A(23,6,10), A(24,6,10), A(29,6,5) and d = 4 cells) and 2610.24025 (Dzoba, prescribed-automorphism search: d = 6 cells plus A(28,8,6) and A(29,8,8)). I checked both PDFs, and neither names A(28,8,12) or A(28,8,16). The other recent results are about upper bounds, designs or other metrics.
- A web search for "A(28,8,12)" constant weight code returned only the table page.

## 3. Other public sources

- https://github.com/DenysPiven/constant-weight-codes (tree at 9c8c3570): its only file for this cell is codes/d8/a28.8.12.4965.txt (sha256 e7283027f5e8a762323f5d00c2d3027b8628e2e29ca7b0bc04fc4d10012de5e3, hexadecimal rows), with metadata crediting Benjamin Meadows and linking V3R1T4S pull request #1511. It was added in commit 9c8c3570 on 2026-12-21T12:02:52Z. Read as 28-digit binary rows, my checker gives M 4965, min distance 8, PASS. It is the same words in the same order as #1511's object. The repository has 4 pull requests (#4, #17, #55, #64, all closed), and none is for this cell. The site's data files (data/records.json, data/table.json) give the same 4965 record and the table cell 4962 Pl - 17008 KT.
- https://github.com/thibaud360/constant-weight-codes: no code for this cell. Its cwtable/records/ folder holds A(27,8,11) 2515, A(27,8,12) 3399, A(28,8,9), A(28,8,10), A(28,8,11) 3842 and A(31,10,14). cwtable/targets.csv lists 28,8,12 at 4962 (Pl) and 17008 (KT).
- https://github.com/RafaTyro/Constant-weight-code-records: 72 code files, none for n = 28 and d = 8.
- https://github.com/verifyhash/coding-theory-records: 54 release folders. The only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879, which is for A(28,8,11), a different cell. No folder for this cell.
- masoud-al (27 public repositories): constant-weight-codes (fork) has no file for this cell. In the V3R1T4S fork, main has only the same A28_8_12_4962.txt. Its seven claim branches are for A(27,6,9), A(24,4,5), A(25,4,6), A(26,6,11), A(26,6,12) (two) and A(27,6,9). None is for this cell.
- GitHub repository search for "A(28,8,12)" in readme/description/name: 1 result, an unrelated chess-engine repository whose README does not contain the cell.
- Zenodo: the API search answered HTTP 504 (Gateway Time-out) to my query. One simpler query, a different URL, also answered 504, and I stopped there. As a substitute, a web search restricted to zenodo.org found constant-weight records for other cells. One record (24890726, "Four New Lower Bounds...") covers A(27,8,12), A(28,8,14), A(30,10,15) and A(31,10,14), but not A(28,8,12). No Zenodo record for A(28,8,12) was found. Zenodo is not one of the sources the success criterion names.

No public code for this cell with more than 4962 words was found other than the 4965-word code of #1511 and its DenysPiven copy. My checker verified both.

## 4. Repository claims (V3R1T4S)

- main at commit f74d96a764569e8c1b6c59984784c593bca07cc4. TROPHY_CASE.md row 19 reads "A(28,8,12) ≥ 4962 (explicit code) ... Brouwer archive code a28.8.12.4927H". This is the only row for the cell.
- known-knowns/bigger-codes/codes/A28_8_12_4962.txt (sha256 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341): M 4962, min distance 8, PASS, known_hash 5b41292c.... It holds the same words in the same order as the table's 4962H code read as binary rows (my comparison returned same_order_and_words True). It shares 4083 words with the object (223 with its coordinates reversed).
- known-knowns/constant-weight-codes/ holds 11 packages: 10 for other cells and one for A(75,14,8). The full main tree (15527 entries, not truncated) has no other path for A(28,8,12) or A(28,8,16).
- GitHub issue/PR search: "A(28,8,12)" gives total 1 (#1511) and "A(28,8,16)" gives total 1 (#1511). #1511 is open and a draft, not merged, by the same contributor, titled "[claim] constant-weight-codes: A(28,8,12) >= 4965 (table 4962)".
- #1511 object (known-knowns/bigger-codes/2026-12-18-benjamin-meadows-65045bc3/object/A-28-8-12-4965words.txt at commit 6073786b), downloaded once: sha256 65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220, M 4965, min distance 8, PASS. It shares 4192 words with the object and 4131 with the table's 4962 code.

Shared-word counts against the object, from my own comparison:

| code | shared | shared, coordinates reversed |
|---|---|---|
| table 4962 code | 4083 | 223 |
| #1511 4965 code | 4192 | 228 |
| how-we-built-it/start-4967words.txt | 4205 | 216 |

The package's figures (4083/223, 4192, 4205) agree with these. The package says that #1511 is the only pull request on the cell, that it is superseded by this claim, and that the DenysPiven 4965 file is a copy of the #1511 code. All three statements are correct. The package credits the table code to Pliny the Liberator (label Pl) and the upper bound to Kim and Toan (KT); both credits agree with the page.

## 5. Local lists

- known_bars.tsv, 28-8-12: one row, 4962 (the table's code itself). The largest value listed is 4962.
- known_hashes.tsv (139131 lines), 28-8-12: 4927 (the table's older code) and 4962 (hash 5b41292c..., which my hash of the table code reproduces). The largest value listed is 4962.
- The object's hash e9cabd9043a9091054aa26e21a10dd963d76de794b6774e9d53229afbae6673d is not listed (grep count 0).

## 6. Derived codes

(a) Lengthening. I downloaded each hosted neighbour code once (both HTTP 200) and checked it with my checker:
- a27.8.11.2515H: M 2515, min distance 8, PASS. Appending a 1 gives an A(28,8,12) code of 2515 words.
- a27.8.12.3399H: M 3399, min distance 8, PASS. Appending a 0 gives 3399 words.
- I also tried the union of the two lengthened codes. A cross pair keeps distance >= 8 exactly when the length-27 distance is >= 7. The largest conflict-free subset of the union is a maximum independent set of a bipartite graph, computed exactly by maximum matching. There are 15902 cross-conflict pairs, the matching has 2473 edges, and the maximum independent set has 3441 words. I cross-checked the conflict count with a second method. With the repository's A(27,8,12) 3401-word code in place of 3399, the result is 3430.
- Shortening: the page's d=8 table has no row for n = 29, so it gives no A(29,8,12) or A(29,8,13) bound. Shortening cannot give anything from the page.

(b) Augmentation. I wrote a C program (addable.c, standard library). It marks every weight-12 word at distance 0, 2, 4 or 6 from a code word in a 2^28-bit map, then counts the unmarked words among all C(28,12) = 30421755 weight-12 words. I ran it on a Linux x86-64 machine with nice -n 10, one process at a time.
- Control: on the table code with its first word removed, the program reports addable_words 1, and that word is the removed word.
- Table 4962 code: `code_words 4962 weight12_words 30421755 addable_words 0`. The code is maximal and gives exactly 4962.
- #1511 4965 code: `code_words 4965 weight12_words 30421755 addable_words 0`. The code is maximal and gives exactly 4965.

(c) Other trivial routes:
- Complement: the mirror cell is the same table cell, and no source lists a separate A(28,8,16) value.
- The A(28,8,11) codes (table 3842; 3879 in verifyhash release 185) are for a different weight and give no weight-12 code trivially.
- Every other known A(27,8,w) code for w = 11 or 12 is far below 4968 after lengthening.

## Problems found

- None with the claim.
- Process notes on my own side. On the remote machine I removed one marker file of my own run (ALLDONE) and overwrote my own result files when I re-ran the same three counts. The first run's timing wrapper was missing there; its results and the re-run's results were the same (0, 1 and 0 addable words) as far as the files show. Nothing else was touched or deleted.
- The Zenodo API was unavailable (HTTP 504).

## Reasoning

- 4968 is strictly greater than every value I found or derived for A(28,8,12) and A(28,8,16):
  - table 4962 (Pl);
  - repository row 19: 4962;
  - open draft #1511 by the same contributor: 4965, which this package supersedes;
  - the DenysPiven copy of the #1511 code: 4965;
  - local lists: 4962;
  - lengthening: at most 3441;
  - augmentation of the 4962 and 4965 codes: 4962 and 4965.
- No paper, including the two named in the criterion and the newer arXiv papers, lists a value for this cell.
- 4968 does not exceed the upper bound 17008 (KT).
- The object's hash is new to the local lists, and the object shares at most 4205 words with any earlier code I found.
- The package's credits and its statements about #1511 and the DenysPiven copy are accurate.

pass: true
