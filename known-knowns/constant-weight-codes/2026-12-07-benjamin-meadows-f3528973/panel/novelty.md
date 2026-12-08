# NOVELTY verdict: constant-weight-codes, cell A(28,8,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T03:26:14Z

## Claim under review

A(28,8,11) >= 3838 (and so A(28,8,17) >= 3838), object object/A-28-8-11-3838words.txt, sha256 f3528973d2e49c282f46d156845a0e1b320606410b26b8652f20790e8afe49a7 (recomputed with shasum).

All checks below were written by me from the definitions (Python standard library scripts and one C program, in my scratch folder) before I looked at anything in verify-it-yourself/; I did not use the claimant's checker or programs.

## 1. Brouwer's table

One curl request to https://aeb.win.tue.nl/codes/Andw.html, started 2026-12-08T03:21:13Z (date -u):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Tue, 08 Dec 2026 03:21:14 GMT |
| Last-Modified | Mon, 07 Dec 2026 21:39:50 GMT |
| Content-Length | 131793 |
| sha256 of body | 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596 |

This is the same page (same Last-Modified, same sha256) as the claimant's snapshot in the-record-we-beat/RECORD.md.

The A(n,8,w) table, rows n = 26 to 28, columns w = 9 to 13 (read from the page source; the d = 8 main table ends at row n = 28, so there are no rows for n = 29 or 30, and it lists only w <= n/2, so A(28,8,17) has no separate cell and equals A(28,8,11) by complement):

| n \ w | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|
| 26 | 890 E - 1901 Po | 1520 Ha - 3496 S | 2049 Mea - 5208 KT | 3108 Šim - 6741 S | 3588 sb - 7080 S |
| 27 | 1054 Ha - 2616 Po | 1765 Sma - 4986 | 2503 Sma - 7754 KT | 3396 Sta - 10460 KT | 4094 Nu - 11897 KKT |
| 28 | 1419 Di - 3855 | 2167 Sma - 7016 S | **3832 Cha - 11896 KT** | 4962 Pl - 17008 KT | 6848 g - 21148 KT |

The cell as written: `<td><a href="cwc/d8/a28.8.11.3832H">3832</a><sup>Cha</sup>-11896<sup>KT</sup></td>`.

Labels: Cha = Jiang Chang ("A new upper bound for A(19,6,8)", arXiv:2611.00173; "New upper bounds for A(18,6,7), A(19,6,7), A(19,6,8)", email 2026-11-05; "Several upper and lower bounds, including A(64,10,6) = 128, email 2026-11-10."). KT = Hyun Kwang Kim and Phan Thanh Toan, "Improved Semidefinite Programming Bound on Sizes of Codes", arXiv:1212.3467v1. g = "code with specified group of automorphisms".

The only note in the d = 8 section that mentions (28,11) or i28.11: "Some of the above ugly codes were obtained by polishing a nice group code. ... A(28,8,11) >= 2688 (g, link cwc/d8/i28.11) yielded the entries for (n,w)=(28,11), (27,11)." No other note gives a value for A(28,8,11) or A(28,8,17).

## 2. arXiv

- Echols, arXiv:2608.13906v1 (PDF fetched, HTTP 200, text extracted): its result table has d = 8 rows for (28,8,6), (28,8,7), (28,8,9), (28,8,10), (27,8,8), (27,8,9), (27,8,10), (27,8,12) and others, none for (28,8,11) or (28,8,17); the A(...) mentions in the text are A(29,8,6), A(47,8,6), A(32,8,8), A(32,2,2), A(32,32,32).
- Lysenstoen, arXiv:2607.19550v1 (PDF, HTTP 200): only d = 6 cells (A(18..28, 6, w)); no (28,8,11) or (28,8,17).
- Newer papers: two arXiv API searches ("constant weight codes", "constant-weight codes", newest first, 60 results each, HTTP 200). Lower-bound papers from 2025-2026 besides the two above: arXiv:2611.24958 (thirteen improved codes with cyclic orbit certificates), arXiv:2610.24025 (prescribed-automorphism search); also checked arXiv:2611.00173 (Chang, upper bound). Text search of all three PDFs: no value for (28,8,11) or (28,8,17) (2610.24025 lists d = 6 cells and A(28,8,6), A(29,8,8); 2611.24958 lists A(23,6,10), A(24,6,10), A(29,6,5), A(54,4,4), A(55,4,5), A(62,4,5)).

## 3. V3R1T4S repository (read-only API reads)

- TROPHY_CASE.md on main: entry 18, A(28,8,11) >= 3785 (an older win, below the current table value 3832).
- known-knowns/bigger-codes/codes/ has A28_8_11_3785.txt; known-knowns/bigger-codes/INDEX.csv lists A(28,8,11) 3785. No claim folder in known-knowns/constant-weight-codes/ or known-knowns/bigger-codes/ is for A(28,8,11) or A(28,8,17) (first README line of each of the 19 folders read).
- Pull-request search "A(28,8,11)": 1 result, #440 closed 2026-10-18, "[claim] constant-weight-codes: A(28,8,11) >= 3802 (table 3791)". Search "A(28,8,17)": the same single result. 3802 < 3838.

## 4. Local lists

- known_bars.tsv, cell 28-8-11: 3791 (Olivier, Zenodo record 23776838) and 3832 (the hosted a28.8.11.3832H). Largest: 3832. No 28-8-17 rows.
- known_hashes.tsv, cell 28-8-11: hashes for 2688 (i28.11), 3773, 3785, 3791, 3832. Largest: 3832. The object's hash in the list's convention, ce4a72ee0e8ce8a73ac111e6130c6523d2c1492cb13a7115808dc02df3837db6, is not listed (grep count 0); nor is it under the other coordinate order (4196a666d14bcd9cfc6df12ffdc48bd711df58c73c92f874966343c13f92ac1c). As a control, my hashes of i28.11 (38da98c4...) and of the 3832-word code (b032f276...) do match the list.

## 5. Derived codes

Hosted files downloaded once each (all HTTP 200, 2026-12-08T03:21:42Z): a27.8.10.1765H (sha256 5fbcf9c6...), a27.8.11.2503H (7a476bd6...), a28.8.11.3832H (fd0a1aa4...; same sha256 as RECORD.md), i28.11 (0cb72c84...; same as RECORD.md).

(a) Lengthening/shortening.
- A(27,8,10) code, 1765 words, my min-distance check 8: append a 1 gives an A(28,8,11) code of 1765.
- A(27,8,11) code, 2503 words, min distance 8: append a 0 gives 2503.
- A(29,8,11) and A(29,8,12): the page has no such cells and links no hosted codes for them (d = 8 table ends at n = 28; grep for a29.8.11 / a29.8.12 finds nothing), so nothing can be shortened from n = 29. The best values elsewhere at n = 27 (Echols: A(27,8,10) >= 1727, A(27,8,12) >= 3337) are also far below 3838 and lengthening keeps size.
Best derived: 2503.

(b) The hosted 3832-word code: my C program enumerated all 21474180 weight-11 words of length 28 (count equal to C(28,11), a check on the enumeration) and found 0 at distance >= 8 from all 3832 words (output: `input words 3832 min distance 8` / `weight-11 words enumerated 21474180 compatible 0`). So no one-word (or larger) addition to the table's code exists. Mutation check on this count: with one word removed (3831 words) the program finds exactly 1 compatible word and restores 3832, as it must. The same count on the object gives 0 as well (the object is maximal under single-word addition).

(c) i28.11. The orbit file expands to 2688 weight-11 words with minimum distance 8 only when the representative word is read with its last character as coordinate 0 (read the other way the orbit has 5376 words and distance 4). With that reading:
- the object, read with character i as coordinate 27 - i, contains all 2688 words plus 1150 others: confirmed;
- the 3832-word code, with each hexadecimal word's binary expansion read from the last digit to the first, contains all 2688 plus 1144 others: confirmed; it shares 2735 words with the object (2688 + 47).
- Words compatible with all 2688: 33348 (exact count over all 21474180 weight-11 words), matching the package.
- Greedy addition of compatible words: increasing numerical order +944 -> 3632; decreasing order +959 -> 3647; seeded shuffles 1, 2, 3: +814 -> 3502, +795 -> 3483, +802 -> 3490; over 1000 seeded shuffles min +777, max +834, mean +805.1 (best 3522).

Judgment on triviality: 3838 does not follow from the published codes by any simple step. The table's 3832-word code admits no further word at all, so a one-word addition or padding is impossible; lengthening gives at most 2503 and no n = 29 codes exist to shorten; greedy completion of the published group code stops at 3647 at best, 191 words short. Reaching 3838 required choosing 1150 of the 33348 compatible words, which the claimant did with an iterated maximum-independent-set local search; the record's own polish of the same group code reached 1144. The method (extend the published group code) is the one the page names, and the claimant says so; what is new is a larger compatible set, found by a search that the published record does not contain.

## Problems found

None for novelty. Notes: the table gives no separate A(28,8,17) cell (w <= n/2 only); its value is A(28,8,11) by complement. The orbit file's representative word must be read right-to-left to give the 2688-word code; the claimant's statements hold under that reading.

## Reasoning

Largest value found or derived for this cell: 3832 (table, hosted code; also the largest in both local lists). Other values: 3802 (closed PR #440), 3791, 3785, 3773, 2688, 2503, 1765, greedy 3647. No arXiv paper (the two named and three newer ones) lists this cell. 3838 > 3832 strictly and 3838 <= 11896. The object's hash is not among the known hashes, the table's code is maximal, and greedy completion falls far short, so 3838 is not a trivial consequence of published codes.

pass: true
