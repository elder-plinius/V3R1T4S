# NOVELTY verdict: constant-weight-codes, cell A(29,12,13)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:20:38Z

## Object

object/A-29-12-13-154words.txt has sha256 ce5f62f7a33f74946bb4689a439347a565f83c6c1e3e8babace6e2fb8d775091, which matches the brief. I wrote my own checker from the definition (in my scratch folder, standard-library Python, words as ints, popcount of every pair). I did not open verify-it-yourself/ at any point in this review. Output:

```
M 154 mindist 12 ok True
```

Every word has length 29 and weight 13, and all words are distinct.

## 1. Brouwer's table (live fetch)

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, run at 2026-11-28T17:55:17Z (date -u):

- HTTP status 200
- Date: Sat, 28 Nov 2026 17:55:18 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606 (the body has 130606 bytes)
- ETag "1fe2e-6614965db526b"
- sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189

These match the claimant's RECORD.md exactly: the page has not changed since the claimant fetched it.

The cell is in the section "Bounds on A(n,12,w)", row 29, and is the seventh column (w = 7..14 are printed for n = 29):

```
<td><a href="cwc/d12/a29.12.13.153">153</a><sup>E</sup>-441</td>
```

- Lower bound: 153. Label E is "William Echols, arXiv:2608.13906 (with 126 new codes) and email 2026-08-08 (with 6 new codes ...)".
- Upper bound: 441, with no label. The page says "For n > 28 unmarked upper bounds are from the Johnson bound."
- Mirror cell: A(29,12,16) is not printed separately, because the table lists w <= n/2. It is the same cell under complement.
- Notes: a grep for "A(29,12", "29,12,13", "29,12,16" and "a29.12.13" finds only the cell itself. The d = 12 section's notes do not mention this cell.

154 > 153 and 154 <= 441.

## 2. Literature

- **Echols, arXiv:2608.13906** (v1, 14 Aug 2026, the HTML version). Table 1 has the row `29 | 12 | 13 | 146 | 153 | +7` (prior 146, new 153). The paper says its codes are at github.com/williamechols/cwc-seeded-tabu-search. I listed that repository's tree with one GitHub API request (200, 140 entries, not truncated). Its only file for this cell is codes/29_12_13_153.txt. Highest value from this source: 153.
- **Lysenstøen, arXiv:2607.19550** (v1, 21 Jul 2026). It covers only d = 6 cells: A(23,6,10), A(23,6,11), A(24,6,8), A(24,6,10), plus a cycle-type analysis for A(23,6,10). It gives no value for any d = 12 cell, and no value for this cell.
- **arXiv search** for "constant weight codes", newest first, 50 results. The 2025-2026 papers about lower bounds on binary constant-weight codes are:
  - 2611.24958 (Iskandar, thirteen codes). All its cells have d = 4 or d = 6 (its table lists 16,4,7 ... 29,6,5 ... 62,4,5).
  - 2610.24025 (Dzoba). Only A(n,6,w) cells.
  - 2611.03682 (Lin, kissing numbers). Uses weight-8, distance-8 codes only.
  - 2611.00173 (Chang). An upper bound for A(19,6,8).
  - 2610.10973 (Chee). Asymptotic G-invariant packings, with no table values.

  The other 2025-2026 results are on other topics (subfield metric, insertion-deletion bounds, B2 codes, and so on). The query "constant-weight code" returned the same list.
- **Papers citing Echols** (Semantic Scholar citations API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, and 2609.35051. The last is the kissing-number paper labelled YZW on the page, and its abstract is about kissing configurations. None of these four lists a value for A(29,12,13).
- **Sources the page names as recent.** The newest are e-mail credits (Di, Du, Dz, Ha, Ra2, Riy, Sma, Mea, ...), the Race Zenodo record (A(n,4,w) only) and the arXiv papers above. The e-mail credits publish nothing beyond what the table shows, and the table still shows 153 E for this cell.

## 3. V3R1T4S repository (main branch, raw.githubusercontent.com)

- TROPHY_CASE.md (HTTP 200, 100 lines) has no entry for A(29,12,13) or A(29,12,16). Its only d = 12 entry is an upper bound for A(31,12,10).
- known-knowns/bigger-codes/INDEX.csv (HTTP 200, 31 lines) has no row for this cell.
- Pull requests: I fetched every page of the GitHub pulls API with state=all, 100 per page. Pages 1-13 returned 200 and page 14 was empty, for 1216 pull requests in total. No title matches 29,12,13, 29,12,16, 29-12-13 or a29.12.
- GitHub issue/PR search for "A(29,12,13)" in the repository returned total_count 0.

## 4. Codes derived from neighbouring cells

I downloaded each file once from the links in the table cells (all HTTP 200). I expanded and checked them with my own script:

| file | sha256 (first 16) | words | check |
|---|---|---|---|
| cwc/d12/i28.12 (cell 119g) | 09b915d3e263b227 | 119 | weight 12, min dist 12 |
| cwc/d12/i28.13 (cell 112g) | 3cf64b047eebf4d8 | 112 | weight 13, min dist 12 |
| cwc/d12/a30.12.13.239H (cell 239E) | 8da0916c555c75b1 | 239 | weight 13, min dist 12 |
| cwc/d12/a30.12.14.289H (cell 289) | f84a86cec59282a8 | 289 | weight 14, min dist 12 |

The two i28 files are orbit files: generators, then representatives. Reading the representative strings with position 0 at the right end gave the cell sizes, 119 and 112, and valid codes with distance 12. Reading them with position 0 at the left end gave invalid codes (693 words at distance 4, 336 words at distance 6), so that reading was discarded.

Script output:

```
lengthen (28,12,13)+0 -> 112
lengthen (28,12,12)+1 -> 119
shorten (30,12,13) best zero-slice -> 141
shorten (30,12,14) best one-slice -> 140
```

The two shortening figures take the best of all 30 coordinates. The complement cells add nothing new. The mirrors (28,12,15), (28,12,16), (30,12,16) and (30,12,17) are the same codes complemented, and they give the same counts for the mirror cell A(29,12,16). The largest derived value is 141, which is below 154.

## Problems found

None. One informational point: the page credits "Mea: Benjamin Meadows, A(30,12,9) >= 45 and more (emails, 2026-11-26,27)". The live cell still reads 153 E, so the table does not yet contain this code.

## Reasoning

M = 154 beats every published value I found for this cell:

- the live table's lower bound, 153 (E);
- Echols's table and repository, 153;
- Lysenstøen, no value;
- the newer arXiv papers, no value;
- V3R1T4S, no claim or pull request;
- codes derived from neighbouring cells, at most 141.

M is not above the table's upper bound of 441. The size is new.

pass: true
