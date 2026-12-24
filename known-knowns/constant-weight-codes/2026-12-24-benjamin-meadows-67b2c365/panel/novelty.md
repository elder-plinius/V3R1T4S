# NOVELTY verdict: constant-weight-codes, cell A(25,6,9)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-24T04:23:36Z

## Summary

M = 4308 is strictly greater than every value I found or derived for A(25,6,9) = A(25,6,16). The largest is 4260: the table, its hosted code, the largest shortenings of every hosted or claimed A(26,6,9) code once the addable words are added, and a public search attempt that stopped at 4260. The only other claim on the cell is pull request #1546 at 4303 words, from the same contributor, which this package supersedes. 4308 does not exceed the table's upper bound of 12620. My own checker, written from the definition before I read verify-it-yourself/, finds the object valid.

## 1. The table (fetched once)

- `curl https://aeb.win.tue.nl/codes/Andw.html`, run at `date -u` = Thu Dec 24 03:49:30 UTC 2026. Results: HTTP 200; Date: Thu, 24 Dec 2026 03:49:31 GMT; Last-Modified: Mon, 21 Dec 2026 20:43:07 GMT; Content-Length: 133813 (133813 bytes received); sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf.
- The A(n,6,w) table for n = 23 to 27 and w = 8 to 11 (lower-upper, with labels):
  - n=23: w8 1458 Mi-3162; w9 2331 Mi-5819; w10 3008 Mi-7521; w11 3650 Piv-7953
  - n=24: w8 1925 Mi-4554; w9 3080 BHLÖ-8432; w10 4301 Moe-12186; w11 5376 BHLÖ-14682
  - n=25: w8 2649 Car-5581; **w9 4260 sb-12620**; w10 6600 BHLÖ-19037; w11 8817 Smi-24630
  - n=26: w8 3604 Piv-7891; w9 5998 Piv-16122; w10 9025 Dz-28893; w11 13887 Smi-42017 Mo
  - n=27: w8 4831 Car-10027; w9 8326 Ali-23673; w10 13338 Dz-43529; w11 19344 Ol-66078 KKT
- The cell's HTML: a table cell holding a span of class "nw" that links "4260" to cwc/d6/a25.6.9.4260H with superscript "sb", followed by "-12620".
- Label sb, as the page explains it: "shortened code (from code of length n+1 and weight w), using explicit inspection." The span class "nw" gives a yellow background. The page explains this as "For n ≤ 28, the lower bounds first given here are shown with a yellow background."
- Mirror cell A(25,6,16): the table lists only w ≤ n/2 (up to w = 12 for n = 25), so the page has no separate entry. A(25,6,16) = A(25,6,9) by complement, so its value is the same 4260-12620. The page has no note on this cell.
- The older copies on the same site (codes/Andw.html-old4, -old5 and -old6, the last dated 2026-12-15 in the directory listing) show the same cell text, 4260 sb - 12620.

## 2. arXiv

- Echols, arXiv:2608.13906 (HTML v1): its Table 1 has these d = 6 rows: (21,6,5), (43,6,5), (44,6,5), (54,6,5), (55,6,5), (56,6,5), (58,6,5), (59,6,5), (30,6,6), (34,6,6), (35,6,6), (20,6,8), (22,6,8). The only n = 25 rows are (25,8,11) and (25,10,12). The paper gives no value for A(25,6,9) or A(25,6,16).
- Lysenstoen, arXiv:2607.19550 (abstract and HTML v1): it gives values for A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). A grep for "A(25", "25,6" and "(25" finds nothing, so it has no value for the cell.
- Newer papers: one arXiv API query (all:"constant weight", newest first, 60 results, back to 2026-07-21) returned these relevant papers. I read each one's abstract and the full text where one was available:
  - 2611.24958 (thirteen codes with cyclic orbit certificates): its only n = 25 row is (25,4,6).
  - 2610.24025 (Dzoba, prescribed automorphisms): cells A(27..29,6,9..13) only.
  - 2603.00174 (Rosin): its Table 1 has no (25,6,9) row.
  - 2611.00173: an upper bound for A(19,6,8).
  - 2611.03682 (kissing numbers): A(n,8,8) only.
  - 2612.26472: MDS-like codes, nonbinary.
  None gives a value for A(25,6,9) or A(25,6,16).

## 3. Other public sources

- The table's code directory, https://aeb.win.tue.nl/codes/cwc/d6/ (HTTP 200). Files for the cell and its neighbours, with the dates shown in the listing:
  - A(25,6,9): a25.6.9.4260H (2010-04-18). There is no other file for (25,6,9) or (25,6,16).
  - A(26,6,9): a26.6.9.5760H (2010-04-18), 5761H (2026-08-31), 5986H (2026-10-17), 5997H (2026-10-18), 5998H (2026-12-10), plus the orbit files i26.9 (2010) and i26.9_5700 (2026-03-07), which are byte-identical (same sha256).
  - A(26,6,10): a26.6.10.9025H.
  - A(24,6,8): a24.6.8.1925H.
  - A(24,6,9): a24.6.9.3013H (2010) and the orbit file i24.9a (the 3080 code).
- A. E. Brouwer's site: the listing of https://aeb.win.tue.nl/codes/ shows no other constant-weight page beyond the table and its old copies, and every old copy I read gives 4260 for this cell. Web searches ("A(25,6,9)" constant weight code; Brouwer site A(25,6,9)) found no newer value from him or anyone else.
- https://github.com/DenysPiven/constant-weight-codes:
  - codes/d6 holds files for A(26,6,9) (5997 and 5998 words) and none for A(25,6,9) or A(25,6,16).
  - The site's data/table.json gives 4260 sb - 12620 for the cell, and data/records.json has no A(25,6,9) record.
  - None of the latest commits names the cell (the newest is 2026-12-22, "Sync table from Brouwer's page"), and none of the 4 pull requests does either.
  - Its issue #41, "Claim A(25,6,9)" (closed 2026-12-08), is a search attempt from the GitHub account masoud-al. Its closing comment says: "The best verified size stayed 4,260. No submission."
- https://github.com/masoud-al: 27 public repositories. In its constant-weight-codes repository (121 paths) no path names (25,6,9) or (25,6,16).
- https://github.com/Musab-Banat/constant-weight-codes-records, folder codes/: 34 entries, none for the cell.
- https://github.com/verifyhash/coding-theory-records, releases/: 53 folders. The only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879, so none covers this cell.
- https://github.com/williamechols/cwc-seeded-tabu-search: 140 paths, none for the cell.
- Zenodo: one query ("constant weight code", newest first) returned 13 records. None names (25,6,9) or (25,6,16); the 2026 records are about other cells.
- GitHub repository search ("constant-weight codes", 39 repositories): none is about this cell.

## 4. The V3R1T4S repository

- GitHub issue and pull request searches, one request each: "A(25,6,9)", "A(25,6,16)", "25,6,9" and "25,6,16" each return exactly 1 result, pull request #1546. An extra search for "A-25-6-9" returned #1546 plus two unrelated pull requests (#348, about A(32,10,7); #739, about a qutrit code).
- TROPHY_CASE.md on main: no match for the cell.
- The main tree (sha f74d96a76456, not truncated, 15527 entries) has 398 INDEX.csv files under known-knowns/. I downloaded all 398 (all HTTP 200). The only A(25,6,w) cells named in them are A(25,6,11) and A(25,6,12), and no path names the cell.
- Pull request #1546, "[claim] constant-weight-codes: A(25,6,9) >= 4303 (table 4260)": open, draft, not merged, opened 2026-12-23. I downloaded its object file once from its head branch (sha256 45a040e18a067e4754b1f03aa3b617bd509ad47db673697936cb23898ac68c5d). My checker finds 4303 distinct words, all of weight 9, minimum distance 6: valid. It shares **4050 words** with the object.
- Pull request #1382, "[claim] constant-weight-codes: A(26,6,9) >= 5998 (table 5997)": open, draft, not merged. Its object (sha256 e9cf40f9...) is valid with 5998 words. Its largest shortening to A(25,6,9) is **4258** (coordinate 25).
- Pull request #352, "[claim] constant-weight-codes: A(26,6,9) >= 5997 (+11)": closed and merged. Its object (sha256 6be5a215...) is valid with 5997 words. Its largest shortening is **4260** (coordinate 0).

## 5. Local lists (last updated 2026-12-16)

- known_bars.tsv has one entry for 25-6-9: 4260, the hosted code itself. It has no entry for 25-6-16.
- known_hashes.tsv has 209 entries for 25-6-9 and 25-6-16. The largest M is 4260: the hosted code, and the shortenings of the 5760, 5761 and 5997 codes. I confirmed the list's bit convention by reproducing its hash for the hosted 4260 code: 15b7f1de...c506, with the hex values read as MSB-first strings.
- The object's canonical hash is 42baac75c372a8cad1be50ff742063428aa8221393092e7f30e38e8b5e23408a (4fbf423c... with the bit order reversed). Neither is in the list.

## 6. Derived codes

My own Python (my scratch folder cw.py and derive.py) validates each file and tries shortening at every coordinate. For the orbit files I expanded the orbit representatives under the listed generators. The rows have to be read right to left (last character = point 0), because that order gives distance 6 and the other order gives distance 2. Results (words, then the largest A(25,6,9) code obtained):

| source | words (valid, d=6) | derivation | largest A(25,6,9) |
|---|---|---|---|
| a26.6.9.5760H | 5760 | shorten (0 at coordinate) | 4260 (coord 25) |
| a26.6.9.5761H | 5761 | shorten | 4260 (coord 0) |
| a26.6.9.5986H | 5986 | shorten | 4256 (coord 0) |
| a26.6.9.5997H | 5997 | shorten | 4260 (coord 25) |
| a26.6.9.5998H | 5998 | shorten | 4258 (coord 25) |
| i26.9 (= i26.9_5700) | 5700 | shorten | 4200 (coord 25) |
| PR #352 object | 5997 | shorten | 4260 |
| PR #1382 object | 5998 | shorten | 4258 |
| a26.6.10.9025H | 9025 | shorten (1 at coordinate) | 3477 |
| a24.6.8.1925H | 1925 | append a 1 | 1925 |
| a24.6.9.3013H | 3013 | append a 0 | 3013 |
| i24.9a | 3080 | append a 0 | 3080 |

(b) Words addable to the hosted 4260-word code. My own C program (addable.cpp, single thread) ran on a Linux x86-64 machine and checked all 2042975 weight-9 words of length 25. **0** words are at distance at least 6 from every word of the code, so the code is maximal. To check the program, I removed one word from the code: it then found exactly 1 addable word, which brings the code back to 4260.

(c) A further trivial derivation: shortening and then filling. For all 234 shortenings (26 coordinates for each of the 9 length-26 codes above), the same program counted the addable words and found the largest set that can be added together. It used an exact search when there were at most 160 candidates. Results per source, as largest shortening, then largest after filling, then the largest shortening size plus all its addable words (an upper bound):
- 5760: 4260, 4260, 4260
- 5761: 4260, 4260, 4260
- 5986: 4256, 4260, 4264
- 5997: 4260, 4260, 4260
- 5998: 4258, 4260, 4263
- PR #1382: 4258, 4260, 4263
- PR #352: 4260, 4260, 4260
- 9025: 3477, 3501, 3501
- i26.9, coordinates 0-24: 3708 words plus 432 addable, at most 4140.
- i26.9, coordinate 25: 4200 words plus 600 addable. Greedy filling adds 60. A partition of the 600 candidates into 60 cliques of mutual conflicts (10 words each) shows that at most 60 can be added together, so 4260 is the exact maximum.

The largest code from any trivial derivation is therefore 4260. The object itself also has 0 addable words; the package does not claim this.

## Object check (my own, from the definition)

- object/A-25-6-9-4308words.txt has sha256 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f.
- 4308 words, all distinct, all of length 25 and weight 9.
- All 9277278 pairs checked. Distance histogram: 6: 272498, 8: 960598, 10: 2554055, 12: 3039050, 14: 1876135, 16: 522547, 18: 52395. The minimum distance is 6.
- 4260 < 4308 ≤ 12620.
- The object shares 3826 words with the hosted 4260 code (hex values read as MSB-first strings), which matches the package's statement.

I read verify-it-yourself/check_cw.py only after these checks.

## Problems found

None. One note: issue #41 of the DenysPiven/constant-weight-codes repository is a search attempt on this cell that the package's RECORD.md does not mention. It reached only 4260, so it does not affect novelty.

## Reasoning

The criterion requires M to be strictly greater than the table's lower bound (4260, mirror cell included), strictly greater than any value in the named arXiv papers and in newer ones, and not above the upper bound. In this role I also needed M to beat every trivial derivation and every claim. Every value I found or derived is at most 4260, apart from the 4303 of pull request #1546, a claim by the same contributor that this package supersedes and that 4308 still exceeds. 4308 is at most 12620. The object is valid, and its hash is not among the known codes.

pass: true
